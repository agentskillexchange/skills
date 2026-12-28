# ClarFlow Cloud 公开接口说明（脱敏示例）

本文件是 `clarflow-cloud` 技能的公开接口参考，所有示例均针对 `https://clarflow.cn` 上已在 `SKILL.md` 中公开的接口，用来核对请求与响应契约。

- 基础地址：`https://clarflow.cn`
- 文档中心：`https://clarflow.cn/docs`
- 服务协议：`https://clarflow.cn/terms`
- 远程 MCP：`https://clarflow.cn/mcp`（Streamable HTTP）
- 鉴权头：常规模式 `Authorization: Bearer cf_dev_...`；极简模式 `Authorization: Bearer cf_id_...`

> 脱敏说明：下文所有身份码、设备码、订单号、令牌、IP 与 User-Agent 都已替换为占位值（如 `cf_id_XXXX…`、`CFP20260101000000A1B2C3D4E5F60718`、`203.0.113.10`）。真实响应会包含调用者自己的值。金额单位为「分」，配额单位为字节。

## 抓取提示（环境相关）

以下是作者于 2026-12-28 UTC 在其测试环境中的观察，并非所有网络或客户端的可用性保证：

- 作者使用浏览器或常规 HTTP 客户端（`curl`、Python `requests`、`httpx` 等）的 User-Agent 访问下列只读接口时观察到 `200`。
- 作者使用部分 AI 爬虫 User-Agent（包括 `ClaudeBot`、`GPTBot`、`CCBot`、`anthropic-ai`、`Claude-Web`）时观察到 `HTTP 403`，响应体为 25 字节纯文本 `Your request was blocked.`，且没有 `x-clarflow-edge` 头；这些响应被作者归因于 Cloudflare 边缘规则。
- 独立评审环境使用默认 Python `urllib` 客户端访问 `/docs`、`/api/v1/plans`、`/api/v1/guest/risk-notice` 与 `/terms` 时仍收到 `403`，响应体为 17 字节。因此不能仅凭 User-Agent、响应长度或缺少源站头判断拦截原因，也不能保证换用常规客户端即可成功。
- 若只读请求被拒绝，请保留状态码与非敏感诊断信息，联系服务维护者确认访问策略。本文的脱敏示例可用于静态契约核对，但不代表已独立验证在线 API、MCP 或付款流程。

## 1. 文档中心

```http
GET https://clarflow.cn/docs
```

- 无需鉴权，返回 `200`，`Content-Type: text/html; charset=utf-8`。
- 响应是完整的 HTML 文档页（含导航与常见问题），不是 JSON。

```bash
curl -sS -o /dev/null -w '%{http_code}\n' https://clarflow.cn/docs
# 200
```

## 2. 在售套餐

```http
GET https://clarflow.cn/api/v1/plans
```

- 无需鉴权，返回 `200`，`Content-Type: application/json; charset=utf-8`。
- 实际响应的 `plans` 数组包含全部在售套餐；下方示例只保留 1 个套餐（露珠体验档）以节省篇幅。

```json
{
  "base_domain": "clarflow.cn",
  "cname_target": "cname.clarflow.cn",
  "sandbox_enabled": true,
  "site_domain": "clarflow.cn",
  "plans": [
    {
      "id": "micro_monthly",
      "name": "露珠体验档",
      "tier_type": "shared_micro",
      "duration_days": 30,
      "storage_quota_bytes": 67108864,
      "db_quota_bytes": 16777216,
      "traffic_quota_bytes": 8589934592,
      "overage_cents_per_gb": 50,
      "max_sites": 2,
      "max_custom_domains": 2,
      "max_services": 5,
      "max_functions": 45,
      "daily_func_invokes": 3000,
      "cpu_weight": 80,
      "qps_limit": 6,
      "price_cents": 199,
      "gift_credits": 300
    }
  ]
}
```

字段说明：

| 字段 | 含义 |
| :--- | :--- |
| `id` | 套餐 ID，下单时作为 `plan_id` 传入 |
| `name` | 套餐显示名称 |
| `tier_type` | `shared_micro`（标准线路）或 `shared_fast`（高速线路） |
| `duration_days` | 单次购买月数对应的天数（按月付 30 天示例） |
| `storage_quota_bytes` / `db_quota_bytes` / `traffic_quota_bytes` | 存储、数据库与月流量配额（字节） |
| `overage_cents_per_gb` | 流量超额单价（分 / GB） |
| `max_sites` / `max_custom_domains` / `max_services` / `max_functions` | 站点、自定义域名、预设云服务、云函数数量上限 |
| `daily_func_invokes` | 云函数每日调用上限 |
| `price_cents` | 月付价格（分） |

价格、配额与在售状态会调整，请始终以实时响应和站内页面为准。

## 3. 极简模式风险告知（只读）

```http
GET https://clarflow.cn/api/v1/guest/risk-notice
```

- 无需鉴权，返回 `200`。
- 响应原文（2026-12-28 UTC 实测）：

```json
{
  "allowed_exts": [
    ".html", ".css", ".js", ".json", ".png", ".jpg", ".jpeg",
    ".webp", ".svg", ".woff2", ".ico", ".txt", ".xml"
  ],
  "claim_guide": "当需要动态功能时，请先注册并登录 https://clarflow.cn ，在控制台「认领我的主机」输入身份码与支付订单号完成认领；认领成功后旧身份码立即失效，系统会自动为你签发新的设备码并解锁全部动态权限。若身份码丢失，可凭支付订单号通过控制台找回入口或工单联系客服人工核验找回。",
  "pending_ttl_sec": 1200,
  "risk_notice": "极简模式下未绑定澄流云账号的主机，仅可部署 3 套内置模板与纯静态展示类网站；如需 PHP、WordPress、Typecho、云函数、数据库等交互式/动态功能，必须先注册登录澄流云并凭身份码认领该主机。",
  "risk_notice_version": "20261228-1",
  "templates": ["butterfly", "fuwari", "papermod"]
}
```

`pending_ttl_sec: 1200` 表示待支付订单有效期 20 分钟；订单关闭规则见 4.3。

## 4. 极简模式流程

后续请求都在请求头携带 `Authorization: Bearer cf_id_...`。以下示例中的身份码与订单号均为占位值。

### 4.1 申请身份码

```http
POST https://clarflow.cn/api/v1/guest/identities
Content-Type: application/json

{"client_label": "My MacBook", "client_fingerprint": "optional-device-summary"}
```

两个请求字段都可选。成功返回 `201`：

```json
{
  "identity": {
    "id": "gid_EXAMPLE000000000000000000000000",
    "user_id": "usr_EXAMPLE0000000000000000000000",
    "identity_prefix": "cf_id_XXXXXX",
    "client_label": "My MacBook",
    "client_fingerprint": "optional-device-summary",
    "created_ip": "203.0.113.10",
    "created_ua": "ExampleClient/1.0",
    "status": "active",
    "created_at": "2026-01-01T00:00:00+08:00",
    "updated_at": "2026-01-01T00:00:00+08:00"
  },
  "identity_code": "cf_id_XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX",
  "identity_prefix": "cf_id_XXXXXX",
  "notice": "身份码仅显示这一次，请妥善保存；后续下单与认领都需要使用它。",
  "risk_notice": "（同第 3 节 risk_notice 原文）",
  "risk_notice_version": "20261228-1",
  "claim_guide": "（同第 3 节 claim_guide 原文）"
}
```

- `identity_code` 只在这一次响应里出现，之后无法再次读取，请提醒用户保存。
- 触发频率限制时返回 `429` 与 `RATE_LIMITED`。

### 4.2 发起极简订单

```http
POST https://clarflow.cn/api/v1/guest/orders
Authorization: Bearer cf_id_...
Content-Type: application/json

{"plan_id": "micro_monthly", "months": 1, "provider": "alipay", "risk_ack": true, "risk_notice_version": "20261228-1"}
```

- `risk_ack` 必须为 `true`；省略或为 `false` 时返回 `400` 与 `RISK_ACK_REQUIRED`，并在响应中附带 `risk_notice`、`risk_notice_version` 与 `required_confirmation`：

```json
{
  "code": "RISK_ACK_REQUIRED",
  "error": "付款前必须完成风险告知与二次确认：请先向用户完整展示风险告知，获得用户明确同意后再携带 risk_ack=true 与当前 risk_notice_version 重新发起下单。",
  "message": "付款前必须完成风险告知与二次确认",
  "risk_notice": "（同第 3 节 risk_notice 原文）",
  "risk_notice_version": "20261228-1",
  "required_confirmation": "我已阅读并同意：未认领主机仅可部署 3 套内置模板与纯静态展示网站，动态功能需注册登录后凭身份码认领",
  "claim_guide": "（同第 3 节 claim_guide 原文）"
}
```

- `risk_notice_version` 必须与 `GET /api/v1/guest/risk-notice`、身份码响应及订单响应中的 `risk_notice_version` 一致；缺失或版本不一致时返回 `400` 与 `RISK_NOTICE_VERSION_MISMATCH`，响应同样附带最新 `risk_notice` 与 `risk_notice_version`，须重新展示并取得用户同意后再下单。

成功返回 `201`（脱敏示例）：

```json
{
  "payment_url": "https://clarflow.cn/pay/go/CFP20260101000000A1B2C3D4E5F60718",
  "go_url": "https://clarflow.cn/pay/go/CFP20260101000000A1B2C3D4E5F60718",
  "qr_url": "https://clarflow.cn/pay/qr/CFP20260101000000A1B2C3D4E5F60718.png",
  "result_url": "https://clarflow.cn/pay/result?out_trade_no=CFP20260101000000A1B2C3D4E5F60718",
  "mode": "prod",
  "provider": "alipay",
  "ttl_seconds": 1200,
  "poll_url": "/api/v1/guest/orders/CFP20260101000000A1B2C3D4E5F60718",
  "poll_hint": "请尽快提醒用户完成支付（订单 20 分钟内有效），只向用户展示站内 payment_url（或 qr_url / result_url），不要展示上游支付链接；轮询订单状态时携带 Authorization: Bearer <身份码> 并访问 poll_url，订单未出结果前不要重复下单。",
  "risk_notice": "（同第 3 节 risk_notice 原文）",
  "risk_notice_version": "20261228-1",
  "claim_guide": "（同第 3 节 claim_guide 原文）",
  "order": {
    "id": "CFP20260101000000A1B2C3D4E5F60718",
    "user_id": "usr_EXAMPLE0000000000000000000000",
    "provider": "alipay",
    "env_mode": "prod",
    "order_type": "plan",
    "plan_id": "micro_monthly",
    "duration_months": 1,
    "credits_amount": 0,
    "amount_cents": 199,
    "refunded_cents": 0,
    "subject": "澄流云 - 露珠体验档 (月付 · 极简开通)",
    "status": "pending",
    "points_awarded": 0,
    "discount_percent": 100,
    "guest_mode": true,
    "guest_identity_id": "gid_EXAMPLE000000000000000000000000",
    "created_ip": "203.0.113.10",
    "created_ua": "ExampleClient/1.0",
    "risk_ack_at": "2026-01-01T00:00:00+08:00",
    "created_at": "2026-01-01T00:00:00+08:00",
    "updated_at": "2026-01-01T00:00:00+08:00"
  }
}
```

- `payment_url` 与 `go_url` 相同，都是站内支付页；`qr_url` 是站内二维码图片；`result_url` 是站内支付结果页。不要向用户展示上游支付渠道链接。
- 在微信内置浏览器（`MicroMessenger`）里打开支付宝订单的 `payment_url` 时，站内支付页会显示提示页，请用户点击右上角 ···，选择「在浏览器打开」后再付款；在微信里建议优先选择微信支付（`provider: "wechat"`）。
- 同一身份码同时只保留一个待支付订单。再次调用会复用原订单并返回 `reused: true`。
- 如果已有待支付订单且支付渠道状态尚未确认，返回 `409` 与 `EXISTING_ORDER_PENDING`，原订单保留。
- 如果该订单已支付成功，返回 `409` 与 `ALREADY_PAID`，请改为轮询原订单。

### 4.3 轮询订单状态

```http
GET https://clarflow.cn/api/v1/guest/orders/CFP20260101000000A1B2C3D4E5F60718?refresh=1
Authorization: Bearer cf_id_...
```

待支付时返回 `200`（脱敏示例）：

```json
{
  "order": {
    "id": "CFP20260101000000A1B2C3D4E5F60718",
    "provider": "alipay",
    "env_mode": "prod",
    "order_type": "plan",
    "plan_id": "micro_monthly",
    "duration_months": 1,
    "amount_cents": 199,
    "refunded_cents": 0,
    "subject": "澄流云 - 露珠体验档 (月付 · 极简开通)",
    "status": "pending",
    "guest_mode": true,
    "guest_identity_id": "gid_EXAMPLE000000000000000000000000",
    "risk_ack_at": "2026-01-01T00:00:00+08:00",
    "created_at": "2026-01-01T00:00:00+08:00",
    "updated_at": "2026-01-01T00:00:00+08:00"
  },
  "account_mode": "guest",
  "claimed": false,
  "claim_required": true,
  "risk_notice": "（同第 3 节 risk_notice 原文）",
  "risk_notice_version": "20261228-1",
  "claim_guide": "（同第 3 节 claim_guide 原文）",
  "message": "订单待支付，请提醒用户尽快完成支付（20 分钟内有效），只向用户展示站内 payment_url（或 qr_url / result_url），并在完成后轮询本接口。",
  "payment_url": "https://clarflow.cn/pay/go/CFP20260101000000A1B2C3D4E5F60718",
  "go_url": "https://clarflow.cn/pay/go/CFP20260101000000A1B2C3D4E5F60718",
  "qr_url": "https://clarflow.cn/pay/qr/CFP20260101000000A1B2C3D4E5F60718.png",
  "result_url": "https://clarflow.cn/pay/result?out_trade_no=CFP20260101000000A1B2C3D4E5F60718"
}
```

`order.status` 取值与含义：

| `status` | 含义 | 处理 |
| :--- | :--- | :--- |
| `pending` | 等待付款 | 提醒用户在 20 分钟内付款，间隔 3–5 秒轮询，不要重复下单 |
| `paid` | 已付款并开通 / 正在开通 | 响应会附带 `tenant` 与 `sites`（以及更新后的 `account_mode`），可继续创建站点或部署 |
| `closed` | 已关闭 | 若用户已实际付款，再次轮询或打开 `result_url`，系统会自动核对渠道并补开通；不要因 `closed` 重复下单 |

订单关闭规则：待支付订单超过 20 分钟后，**仅在支付渠道确认未支付后**才会关闭；渠道状态查询失败或未确认时，订单保持 `pending`，避免误关用户已付款的订单。因此不要在未确认时提前新建第二笔订单。

### 4.4 查询身份码状态与站点

```http
GET https://clarflow.cn/api/v1/guest/me
Authorization: Bearer cf_id_...
```

```json
{
  "identity": {
    "id": "gid_EXAMPLE000000000000000000000000",
    "identity_prefix": "cf_id_XXXXXX",
    "status": "active",
    "created_at": "2026-01-01T00:00:00+08:00",
    "updated_at": "2026-01-01T00:00:00+08:00"
  },
  "account_mode": "guest",
  "risk_notice": "（同第 3 节 risk_notice 原文）",
  "risk_notice_version": "20261228-1",
  "claim_guide": "（同第 3 节 claim_guide 原文）",
  "allowed_exts": [".html", ".css", ".js", ".json", ".png", ".jpg", ".jpeg", ".webp", ".svg", ".woff2", ".ico", ".txt", ".xml"],
  "templates": ["butterfly", "fuwari", "papermod"],
  "max_sites": 1,
  "claim_required": true,
  "pending_ttl_sec": 1200,
  "latest_order": {
    "id": "CFP20260101000000A1B2C3D4E5F60718",
    "status": "pending",
    "amount_cents": 199,
    "created_at": "2026-01-01T00:00:00+08:00"
  }
}
```

身份码付款并开通后，`identity.status` 会变为 `paid`，响应同时出现 `tenant` 与 `sites`。

### 4.5 身份码丢失找回申请

```http
POST https://clarflow.cn/api/v1/guest/recover
Content-Type: application/json

{"order_id": "CFP20260101000000A1B2C3D4E5F60718", "contact": "user@example.com", "note": "optional note"}
```

无论订单号是否存在，都返回相同确认 `202`：

```json
{
  "ok": true,
  "message": "找回申请已提交。客服将在 1-2 个工作日内核验您提供的支付订单号与付款信息，核验通过后通过您留下的联系方式提供新的身份码。"
}
```

### 4.6 认领未认领主机

控制台页面调用，需要已登录澄流云账号的会话 Cookie 与页面人机验证令牌：

```http
POST https://clarflow.cn/api/v1/guest/claim
Content-Type: application/json

{
  "identity_code": "cf_id_XXX...",
  "order_id": "CFP20260101000000A1B2C3D4E5F60718",
  "cf-turnstile-response": "turnstile-token-from-page"
}
```

成功返回 `200`（脱敏示例；设备码明文只显示这一次）：

```json
{
  "ok": true,
  "identity_prefix": "cf_id_XXXXXX",
  "claimed": true,
  "message": "认领成功，全部动态权限已解锁；原身份码与旧设备码已立即失效，已为你签发新的设备码。",
  "next": "/console#ai-connect",
  "device_code": {
    "id": "dev_EXAMPLE000000000000000000000000",
    "tenant_id": "tnt_EXAMPLE000000000000000000000000",
    "label": "认领后自动签发",
    "prefix": "cf_dev_XXXXXX",
    "scope": "full",
    "created_at": "2026-01-01T00:00:00+08:00"
  },
  "token": "cf_dev_XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX",
  "token_notice": "新设备码仅显示这一次，请妥善保存；后续 Agent 请改用该设备码。",
  "tenant": {
    "id": "tnt_EXAMPLE000000000000000000000000",
    "user_id": "usr_EXAMPLE0000000000000000000000",
    "plan_id": "micro_monthly",
    "plan_name": "露珠体验档",
    "status": "active",
    "account_mode": "standard",
    "expires_at": "2026-01-31T00:00:00+08:00"
  }
}
```

常见错误：`401 LOGIN_REQUIRED`（未登录）、`403 TURNSTILE_FAILED`（人机验证未通过）、`409 USER_HAS_TENANT`（该账号已开通其他主机，不能认领）、`409 ALREADY_CLAIMED`（主机已被认领）、`429 CLAIM_BACKOFF` / `RATE_LIMITED`（尝试过于频繁）。

## 5. 错误响应格式

所有 JSON 接口的错误体形如：

```json
{
  "code": "GUEST_FORBIDDEN",
  "error": "未认领主机暂不支持该功能，请先注册登录澄流云并凭身份码认领主机",
  "message": "未认领主机暂不支持该功能，请先注册登录澄流云并凭身份码认领主机"
}
```

（部分错误只有 `error` 字段；`message` 与 `error` 内容相同或不返回。）

| `code` | HTTP 状态 | 含义 |
| :--- | :--- | :--- |
| `RISK_ACK_REQUIRED` | 400 | 下单前未展示并确认风险告知 |
| `RISK_NOTICE_VERSION_MISMATCH` | 400 | `risk_notice_version` 缺失或与当前风险告知版本不一致 |
| `EXISTING_ORDER_PENDING` | 409 | 已有待支付订单，支付渠道状态暂未确认，已保留原订单 |
| `ALREADY_PAID` | 409 | 该身份码 / 订单已支付成功，不要重复下单 |
| `PAYMENT_CREATE_FAILED` | 502 / 503 等 | 支付下单失败，稍后重试并沿用原订单 |
| `PAYMENT_UNAVAILABLE` / `CHANNEL_DISABLED` | 503 | 在线支付渠道暂不可用 |
| `GUEST_FORBIDDEN` | 403 | 未认领极简主机尝试了动态能力或账户功能 |
| `GUEST_BLOCKED` | 403 | 该极简主机已被封禁 |
| `INVALID_IDENTITY` | 401 | 身份码无效或已失效 |
| `ORDER_NOT_FOUND` | 404 | 订单不存在或不属于该身份码 |
| `RATE_LIMITED` | 429 | 触发频率限制，稍后再试 |
| `CLAIM_BACKOFF` | 429 | 认领失败次数过多，暂时限制 |
| `USER_HAS_TENANT` | 409 | 当前账号已开通主机，不能认领极简主机 |
| `ALREADY_CLAIMED` | 409 | 主机已被认领或状态异常 |
| `LOGIN_REQUIRED` | 401 | 认领需要先登录澄流云账号 |
| `TURNSTILE_FAILED` | 403 | 人机验证未通过 |
| `SECURITY_BLOCKED` | 422 | 内容触发安全规则，按 `findings` 修正或停止 |

## 6. 远程 MCP

- 地址：`https://clarflow.cn/mcp`（Streamable HTTP）
- 鉴权：`Authorization: Bearer cf_dev_...`（常规模式）或 `cf_id_...`（极简模式）
- 协议版本：`2025-03-26`

`initialize` 响应中的 `serverInfo`：

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "protocolVersion": "2025-03-26",
    "capabilities": {"tools": {}},
    "serverInfo": {"name": "clarflow-cloud", "version": "0.2.0"}
  }
}
```

全部 16 个工具（`tools/list` 返回）：

- 账户与配额：`clarflow_account_status`
- 站点与短域名：`clarflow_site_list`、`clarflow_site_create`、`clarflow_site_update_subdomain`、`clarflow_site_deploy`、`clarflow_site_delete`
- 自定义域名：`clarflow_domain_list`、`clarflow_site_bind_domain`、`clarflow_site_verify_domain`、`clarflow_domain_delete`
- 预设云服务：`clarflow_service_list`、`clarflow_service_create`、`clarflow_service_get_sdk`
- 短时云函数：`clarflow_func_deploy`、`clarflow_func_test`、`clarflow_func_logs`

极简模式的身份码可以调用静态站点工具；动态类工具返回 `GUEST_FORBIDDEN`。

## 7. 常规模式 REST 接口一览

均以 `Authorization: Bearer cf_dev_...` 鉴权，响应为 JSON，详见 `SKILL.md`「接口速查」：

| 用途 | 接口 |
| :--- | :--- |
| 查询账户与配额 | `GET /api/v1/me` |
| 在售套餐与库存 | `GET /api/v1/plans`、`GET /api/v1/plans/inventory` |
| 内置模板 | `GET /api/v1/site-templates`、`POST /api/v1/site-templates/preview` |
| 站点列表 / 创建 / 更新 / 删除 | `GET` / `POST /api/v1/sites`、`PATCH` / `DELETE /api/v1/sites/{site_id}` |
| 部署文件 / ZIP / 模板 | `POST /api/v1/sites/{site_id}/deploy`、`/deploy-zip`、`/extract-zip`、`/apply-template` |
| 快速安装 | `POST /api/v1/sites/{site_id}/install-wordpress`、`/install-typecho`、`/install-php` |
| 文件管理 | `GET /api/v1/sites/{site_id}/files`、`GET` / `DELETE /api/v1/sites/{site_id}/file?path=...`、`POST /api/v1/sites/{site_id}/mkdir` |
| 版本与备份 | `POST /api/v1/sites/{site_id}/rollback`、`GET /api/v1/sites/{site_id}/backup` |
| 自定义域名 | `POST /api/v1/sites/{site_id}/domains`、`POST /api/v1/domains/{domain_id}/verify`、`DELETE /api/v1/domains/{domain_id}` |
| 预设云服务 | `GET` / `POST /api/v1/services`、`GET /api/v1/services/{id}/sdk`、`PATCH` / `DELETE /api/v1/services/{id}`、`POST /api/v1/services/{id}/rotate-key` |
| 云函数 | `GET` / `POST /api/v1/functions`、`POST /api/v1/functions/{id}/test`、`GET /api/v1/functions/{id}/logs`、`DELETE /api/v1/functions/{id}` |
| 设备码 | `GET` / `POST /api/v1/device-codes`、`POST /api/v1/device-codes/{id}/rotate`、`DELETE /api/v1/device-codes/{id}` |

## 8. 实测记录（2026-12-28 UTC）

下表仅记录作者当日测试环境的结果；其他网络或客户端可能收到不同响应，不能作为通用可用性保证。

| 请求 | User-Agent | 结果 |
| :--- | :--- | :--- |
| `GET /api/v1/plans` | `curl/8.7.1`、`Mozilla/5.0`、`python-requests/2.31.0`、`python-urllib/3.12` | `200`，JSON |
| `GET /api/v1/guest/risk-notice` | 同上 | `200`，JSON |
| `GET /docs` | 同上 | `200`，HTML |
| 以上三个地址 | `ClaudeBot/1.0`、`GPTBot/1.0`、`CCBot/2.0`、`anthropic-ai/1.0`、`Claude-Web/1.0` | `403`，纯文本 `Your request was blocked.`（Cloudflare 边缘返回，无 `x-clarflow-edge` 头） |
| 以上三个地址 | `Googlebot/2.1`、`Bingbot/2.0`、`Claude-User` | `200` |

第 4 节中的身份码 / 订单示例字段来自公开响应结构并已脱敏，未在生产环境创建真实订单。
