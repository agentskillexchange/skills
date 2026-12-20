"""Regressions for request preservation, payment IDs and middleware retries.

Uses loopback HTTP and synthetic signers; never makes a real payment.
"""
import base64
import http.server
import json
import os
import pathlib
import tempfile
import threading
import types
import unittest
import test_nano_fetch as t
from unittest.mock import patch
nf, mw = t.nf, t.mw

class PaymentRegressionChecks(unittest.TestCase):

    def test_post_retries_preserve_body_headers_and_proof(self):
        seen = []
        h, b = t.v2_quote()

        class Handler(http.server.BaseHTTPRequestHandler):

            def log_message(self, *a):
                pass

            def do_POST(self):
                body = self.rfile.read(int(self.headers['Content-Length']))
                proof = self.headers.get('Payment-Signature')
                seen.append((self.path, body, self.headers.get('X-Review'), proof))
                if not proof:
                    status, headers, data = (402, h, b)
                elif len(seen) < 4:
                    status, headers, data = (402, h, {'error': 'The Nano block is not confirmed yet. Present it again once it is.'})
                else:
                    status, headers, data = (200, {}, {'ok': True})
                raw = json.dumps(data).encode()
                self.send_response(status)
                for k, v in headers.items():
                    self.send_header(k, v)
                self.send_header('Content-Length', str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)
        server = http.server.HTTPServer(('127.0.0.1', 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as d, patch.dict(os.environ, {'no_proxy': '*', 'NO_PROXY': '*'}):
                signer = t.Signer()
                sleep = []
                url = f'http://127.0.0.1:{server.server_port}/paid?x=1'
                data = b'{"preserve":"exact bytes"}'
                r = nf.fetch(url, signer=signer, journal_path=d + '/journal', cap_raw=t.CAP, method='POST', data=data, headers={'X-Review': 'kept'}, sleep=sleep.append)
                self.assertEqual(r.status, 200)
                self.assertEqual(len(signer.calls), 1)
                self.assertEqual(sleep, [0.5, 1])
                self.assertEqual(len(seen), 4)
                self.assertTrue(all((x[:3] == ('/paid?x=1', data, 'kept') for x in seen)))
                self.assertEqual(len({x[3] for x in seen[1:]}), 1)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)

    def test_payment_id_boundaries_and_no_sign_before_refusal(self):
        for size in [15, 16, 128, 129]:
            with self.subTest(size=size), tempfile.TemporaryDirectory() as d:
                h, b = t.v2_quote_with({'info': {'required': True, 'id': 'a' * size}})
                signer = t.Signer()
                r = mw.settle_402(h, json.dumps(b).encode(), 'http://127.0.0.1/paid', signer, mw.Journal(d + '/j'), t.CAP, t.CAP)
                self.assertEqual(r['ok'], size in [16, 128])
                self.assertEqual(len(signer.calls), int(size in [16, 128]))
                if size in [15, 129]:
                    self.assertEqual(r['error'], 'bad_payment_id')
                    self.assertFalse(pathlib.Path(d + '/j').exists())

    def test_middleware_echo_and_paid_402_remains_terminal(self):
        with tempfile.TemporaryDirectory() as d:
            signer = t.Signer()
            middleware = mw.NanoPaymentMiddleware(signer, d + '/journal', cap_raw=t.CAP)
            h, b = t.v2_quote_with({'info': {'required': True}})
            req = types.SimpleNamespace(url='http://127.0.0.1/paid', headers={b'Idempotency-Key': [b'order-1234567890abcdef']}, meta={})
            req.replace = lambda **kw: types.SimpleNamespace(url=req.url, **kw)
            response = types.SimpleNamespace(status=402, headers=h, body=json.dumps(b).encode())
            paid = middleware.process_response(req, response)
            doc = json.loads(base64.b64decode(paid.headers['PAYMENT-SIGNATURE']))
            self.assertEqual(doc['extensions']['payment-identifier']['info']['id'], 'order-1234567890abcdef')
            self.assertTrue(paid.meta['dont_redirect'])
            self.assertTrue(paid.dont_filter)
            self.assertIs(middleware.process_response(paid, response), response)
            self.assertEqual(len(signer.calls), 1)

    def test_malformed_header_falls_back_to_transient_body(self):
        self.assertTrue(nf._unconfirmed({'PAYMENT-REQUIRED': 'not-json'}, json.dumps({'error': 'The Nano block is not confirmed yet.'}).encode()))

    def test_nonstring_header_error_falls_back_to_body(self):
        h = {'PAYMENT-REQUIRED': base64.b64encode(json.dumps({'error': 7}).encode()).decode()}
        self.assertTrue(nf._unconfirmed(h, b'{"error":"Nano RPC error: Block not found"}'))

    def test_primary_quote_wins_when_secondary_header_is_inserted_first(self):
        primary, b = t.v2_quote_with()
        secondary, _ = t.v2_quote(amount='1')
        h = {'X-PAYMENT-REQUIRED': secondary['PAYMENT-REQUIRED'], **primary}
        body = json.dumps(b).encode()
        self.assertEqual(mw.plan_402(h, body, cap_raw=t.CAP)['amount_raw'], t.PRICE)
        with tempfile.TemporaryDirectory() as d:
            signer = t.Signer()
            r = mw.settle_402(h, body, 'http://127.0.0.1/paid', signer, mw.Journal(d + '/j'), t.CAP, t.CAP)
            self.assertTrue(r['ok'], r)
            self.assertEqual(len(signer.calls), 1)
            self.assertEqual(signer.calls[0]['amount_raw'], t.PRICE)
            doc = json.loads(base64.b64decode(r['header'][1]))
            self.assertEqual(doc['accepted'], t.bound_accept())
            self.assertEqual(doc['resource']['description'], 'one page')

    def test_x_payment_required_transient_errors_and_body_fallback(self):
        for error in ('The Nano block is not confirmed yet.', 'Nano RPC error: Block not found'):
            with self.subTest(error=error):
                value = base64.b64encode(json.dumps({'error': error}).encode()).decode()
                self.assertTrue(nf._unconfirmed({'x-payment-required': value}, b'{}'))
        for value in ('not-json', base64.b64encode(b'{"error":7}').decode()):
            with self.subTest(value=value):
                self.assertTrue(nf._unconfirmed({'X-PAYMENT-REQUIRED': value},
                                               b'{"error":"Nano RPC error: Block not found"}'))
        value = base64.b64encode(b'{"error":"payment required"}').decode()
        self.assertFalse(nf._unconfirmed({'X-PAYMENT-REQUIRED': value}, b'{}'))

    def test_quote_in_x_payment_required_header_is_settled(self):
        # xno_buyer_plan reads the quote from PAYMENT-REQUIRED or X-PAYMENT-REQUIRED; the settle step must
        # find the accepts entry in the same header, not refuse the order it just planned with no_accepted.
        h, b = t.v2_quote_with()
        h = {'X-PAYMENT-REQUIRED': h['PAYMENT-REQUIRED']}
        body = json.dumps(b).encode()
        self.assertTrue(mw.plan_402(h, body, cap_raw=t.CAP)['ok'])
        with tempfile.TemporaryDirectory() as d:
            signer = t.Signer()
            r = mw.settle_402(h, body, 'http://127.0.0.1/paid', signer, mw.Journal(d + '/j'), t.CAP, t.CAP)
            self.assertTrue(r['ok'], r)
            self.assertEqual(len(signer.calls), 1)
            name, value = r['header']
            doc = json.loads(base64.b64decode(value))
            self.assertEqual(name, 'PAYMENT-SIGNATURE')
            self.assertEqual(doc['accepted'], t.bound_accept())
            self.assertEqual(doc['resource']['description'], 'one page')
            self.assertEqual(doc['payload'], {'orderId': t.ORDER, 'blockHash': t.HASH.upper()})

    def test_plain_exact_listed_before_bound_order_pays_the_bound_order(self):
        # plan_402 plans the first accept that passes; a quote that offers the same price as a plain exact
        # entry first and as a bound order second must pay the bound order, not refuse the quote as unbound.
        plain = t.bound_accept()
        plain['extra'] = {'decimals': 30}
        v1_plain = t.bound_accept(v1=True)
        v1_plain['extra'] = {'decimals': 30}
        v2 = {'x402Version': 2, 'resource': {'url': 'http://127.0.0.1/paid'},
              'accepts': [plain, t.bound_accept()]}
        v2_h = base64.b64encode(json.dumps(v2).encode()).decode()
        v1 = {'x402Version': 1, 'error': 'X-PAYMENT header is required',
              'accepts': [v1_plain, t.bound_accept(v1=True)]}
        cases = (('v2 PAYMENT-REQUIRED', {'PAYMENT-REQUIRED': v2_h}, b'{}', 'PAYMENT-SIGNATURE', t.bound_accept()),
                 ('v2 X-PAYMENT-REQUIRED', {'X-PAYMENT-REQUIRED': v2_h}, b'{}', 'PAYMENT-SIGNATURE', t.bound_accept()),
                 ('v1 body', {}, json.dumps(v1).encode(), 'X-PAYMENT', None))
        for label, h, body, header, accepted in cases:
            with self.subTest(label), tempfile.TemporaryDirectory() as d:
                signer = t.Signer()
                r = mw.settle_402(h, body, 'http://127.0.0.1/paid', signer, mw.Journal(d + '/j'), t.CAP, t.CAP)
                self.assertTrue(r['ok'], r)
                self.assertEqual(r['plan']['dialect'], 'rep-binding')
                self.assertEqual(len(signer.calls), 1)
                self.assertEqual(signer.calls[0]['orderId'], t.ORDER)
                self.assertEqual(signer.calls[0]['representative'], r['plan']['representative'])
                name, value = r['header']
                doc = json.loads(base64.b64decode(value))
                self.assertEqual(name, header)
                self.assertEqual(doc['payload'], {'orderId': t.ORDER, 'blockHash': t.HASH.upper()})
                if accepted is not None:
                    self.assertEqual(doc['accepted'], accepted)

    def test_plain_exact_with_same_order_id_first_proof_carries_the_bound_accept(self):
        # the plain exact entry repeats the bound order's orderId, payTo and amount: the proof's accepted must
        # still be the bound entry that was planned and paid, not the plain one listed first.
        plain = t.bound_accept()
        plain['extra'] = {'decimals': 30, 'orderId': t.ORDER}
        q = {'x402Version': 2, 'resource': {'url': 'http://127.0.0.1/paid'},
             'accepts': [plain, t.bound_accept()]}
        enc = base64.b64encode(json.dumps(q).encode()).decode()
        for name in ('PAYMENT-REQUIRED', 'X-PAYMENT-REQUIRED'):
            with self.subTest(name), tempfile.TemporaryDirectory() as d:
                signer = t.Signer()
                r = mw.settle_402({name: enc}, b'{}', 'http://127.0.0.1/paid', signer, mw.Journal(d + '/j'),
                                  t.CAP, t.CAP)
                self.assertTrue(r['ok'], r)
                self.assertEqual(r['plan']['dialect'], 'rep-binding')
                self.assertEqual(len(signer.calls), 1)
                self.assertEqual(signer.calls[0]['representative'], r['plan']['representative'])
                header, value = r['header']
                doc = json.loads(base64.b64decode(value))
                self.assertEqual(header, 'PAYMENT-SIGNATURE')
                self.assertEqual(doc['accepted'], t.bound_accept())
                self.assertEqual(doc['accepted']['extra']['binding'], 'xno-binding/v1/rep')
                self.assertEqual(doc['payload'], {'orderId': t.ORDER, 'blockHash': t.HASH.upper()})
                self.assertEqual(doc['resource'], {'url': 'http://127.0.0.1/paid'})

    def test_skipped_bound_offers_before_the_valid_one_never_reach_the_proof(self):
        # bound offers the planner skips (another network, another scheme) repeat the valid offer's payTo,
        # amount, orderId and binding and are listed first: the proof's accepted must be the one planned.
        other_net = t.bound_accept()
        other_net['network'] = 'eip155:8453'
        other_scheme = t.bound_accept()
        other_scheme['scheme'] = 'upto'
        plain = t.bound_accept()
        plain['extra'] = {'decimals': 30, 'orderId': t.ORDER}
        for skipped in ([other_net], [other_scheme], [other_scheme, other_net], [plain, other_net, other_scheme]):
            q = {'x402Version': 2, 'resource': {'url': 'http://127.0.0.1/paid'},
                 'accepts': skipped + [t.bound_accept()]}
            enc = base64.b64encode(json.dumps(q).encode()).decode()
            for name in ('PAYMENT-REQUIRED', 'X-PAYMENT-REQUIRED'):
                with self.subTest(name=name, first=[(a['scheme'], a['network']) for a in skipped]), \
                        tempfile.TemporaryDirectory() as d:
                    signer = t.Signer()
                    r = mw.settle_402({name: enc}, b'{}', 'http://127.0.0.1/paid', signer,
                                      mw.Journal(d + '/j'), t.CAP, t.CAP)
                    self.assertTrue(r['ok'], r)
                    self.assertEqual(len(signer.calls), 1)
                    doc = json.loads(base64.b64decode(r['header'][1]))
                    self.assertEqual(doc['accepted'], t.bound_accept())

    def test_plain_exact_alone_is_still_refused_as_unbound(self):
        plain = t.bound_accept()
        plain['extra'] = {'decimals': 30}
        q = {'x402Version': 2, 'resource': {'url': 'http://127.0.0.1/paid'}, 'accepts': [plain]}
        h = {'PAYMENT-REQUIRED': base64.b64encode(json.dumps(q).encode()).decode()}
        with tempfile.TemporaryDirectory() as d:
            signer = t.Signer()
            r = mw.settle_402(h, b'{}', 'http://127.0.0.1/paid', signer, mw.Journal(d + '/j'), t.CAP, t.CAP)
            self.assertEqual(r['error'], 'unbound', r)
            self.assertEqual(signer.calls, [])

    def test_wallet_calls_read_a_quote_served_in_x_payment_required(self):
        # plan_quote plans a quote from PAYMENT-REQUIRED or X-PAYMENT-REQUIRED; wallet_calls must read the
        # same header, or nano-pay's offer_order check is skipped and kilkelly's call is refused as no quote.
        from xno_buyer_plan.client_fit import account_from_key
        from xno_buyer_plan.plan import plan_quote
        price = str(t.RAW_PER_XNO // 100)  # 0.01 XNO, under kilkelly's default 1e28 raw send cap
        other = t.bound_accept(amount='1', pay_to=account_from_key(bytes([7]) * 32))
        other['network'] = 'nano'  # skipped by the planner for a plain exact entry; nano-pay picks it first
        other['extra'] = {'decimals': 30}
        planned = t.bound_accept(amount=price)
        planned['extra'] = {'decimals': 30}
        q = {'x402Version': 2, 'resource': {'url': 'http://127.0.0.1/paid'}, 'accepts': [other, planned]}
        enc = base64.b64encode(json.dumps(q).encode()).decode()
        for name in ('PAYMENT-REQUIRED', 'X-PAYMENT-REQUIRED'):
            with self.subTest(name):
                r = plan_quote({'headers': {name: enc}, 'body': ''}, t.CAP, 'http://127.0.0.1/paid')
                self.assertTrue(r['ok'], r)
                self.assertEqual((r['payTo'], r['amount_raw']), (t.PAY_TO, price))
                w = r['wallet_calls']
                self.assertEqual(w['nano-pay'].get('error'), 'offer_order', w['nano-pay'])
                k = w['kilkelly-mcp']
                self.assertEqual(k.get('tool'), 'x402_payment_signature_exact_scheme_create', k)
                self.assertEqual(k['arguments'], {'x402_payment_required_header': enc})

if __name__ == '__main__':
    unittest.main()
