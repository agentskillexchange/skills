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
if __name__ == '__main__':
    unittest.main()
