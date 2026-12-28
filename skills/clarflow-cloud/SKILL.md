---
name: "ClarFlow Cloud"
slug: "clarflow-cloud"
description: "Builds and publishes static websites, browser mini-games, and lightweight cloud services through ClarFlow Cloud's public REST API and remote MCP endpoint: three built-in site templates, WordPress/Typecho/PHP deployment, custom domains with automatic HTTPS, and preset services such as a cloud database, game leaderboard, lightweight auth, clipboard, file sync, and short serverless functions."
category: "Templates & Workflows"
framework: "Multi-Framework"
verification: listed
source: "https://github.com/LouisonH/clarflow-cloud-skill"
---

# ClarFlow Cloud

澄流云是面向个人站长、开发者与 AI Agent 的轻量建站与托管平台：<https://clarflow.cn> 。
本技能让 AI 助手通过澄流云公开接口（MCP 或 REST API），帮用户完成选套餐、下单、创建站点、部署文件、套用模板、绑定域名、开通预设云服务与短时云函数。

## Installation

Clone the upstream repository once. Every option below copies the `clarflow-cloud/` skill folder from that clone into the host's own skill directory; the parent directory is created with `mkdir -p` so the copy also works on a fresh machine.

```bash
git clone https://github.com/LouisonH/clarflow-cloud-skill.git
```

### MiniMax Code

MiniMax Code loads personal skills from `~/.minimax/skills/`.

```bash
mkdir -p ~/.minimax/skills
cp -R clarflow-cloud-skill/clarflow-cloud ~/.minimax/skills/clarflow-cloud
```

### Claude Code

Claude Code loads personal skills from `~/.claude/skills/<skill-name>/SKILL.md` ([Claude Code skill locations](https://code.claude.com/docs/en/skills#choose-where-skills-load)).

```bash
mkdir -p ~/.claude/skills
cp -R clarflow-cloud-skill/clarflow-cloud ~/.claude/skills/clarflow-cloud
```

### Codex

Codex loads user-level skills from `$HOME/.agents/skills/<skill-name>/SKILL.md` ([Codex skills: where Codex loads local skills](https://developers.openai.com/codex/skills#where-to-save-skills)). This installs the skill for Codex only; it does not register it with Claude Code.

```bash
mkdir -p ~/.agents/skills
cp -R clarflow-cloud-skill/clarflow-cloud ~/.agents/skills/clarflow-cloud
```

### Direct repo / manual install

Use this when installing straight from the AgentSkillExchange repository instead of the upstream repository. The target below is Claude Code's documented personal skill directory; `mkdir -p` creates the full parent path, so the copy also works when `~/.claude` does not exist yet.

```bash
git clone --depth 1 https://github.com/agentskillexchange/skills.git
mkdir -p ~/.claude/skills
cp -R skills/skills/clarflow-cloud ~/.claude/skills/clarflow-cloud
```

For another host, replace `~/.claude/skills` with that host's documented personal skill directory: `~/.agents/skills` for Codex or `~/.minimax/skills` for MiniMax Code.

If you only want a local copy to read manually (for example, to attach `SKILL.md` or paste it into a chat), create the parent directory first and point the agent at `SKILL.md`:

```bash
mkdir -p ~/.agent-skills
cp -R skills/skills/clarflow-cloud ~/.agent-skills/clarflow-cloud
```

A manual copy in `~/.agent-skills` is not discovered by Claude Code, Codex, or MiniMax Code; load it by giving the agent `~/.agent-skills/clarflow-cloud/SKILL.md` (attach the file or paste its contents), or use a cross-client shared directory only if your client documents that it reads one.

### Optional Third-Party Installer

The `skills` npm package is maintained by Vercel Labs / third parties, not AgentSkillExchange. Pin the package version and pass the exact `name` from the frontmatter as one shell-quoted argument.

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill 'ClarFlow Cloud'
```

## 沟通方式：简洁通俗，说人话（必须遵守）

用户可能是对电脑知识不太了解的人。跟用户说话时，全程遵守：

- **简洁**：一次只说最重要的一两句话，先给结论和下一步，不堆砌解释。
- **通俗易懂，避免专业术语**：不要对用户抛「接口」「鉴权」「轮询」「字段」「状态码」「部署」「MCP」「REST」「套餐配额 JSON」这类技术词。必须提到某个技术概念时，用日常说法讲明白（例如把「部署」说成「把网页放到网上」，把「轮询」说成「我帮你看看开通好了没」），或者直接说「这个我来处理，你不用管」。
- **不向用户暴露内部细节**：错误码（如 `ALREADY_PAID`）、内部字段名、接口路径、状态值等只用于你自己判断，不要原样甩给用户；给用户的是翻译好的结论和一句该怎么做。
- **错误提示也要让不懂电脑的人看得懂**：先用大白话说清楚发生了什么（例如「刚才付款没成功」「这笔已经付过了，不用再付」），再告诉他下一步怎么做（例如「稍等一会儿再试」「我帮你确认开通」）。
- **必要信息不能省**：价格、配额、使用限制、风险告知、关键操作提示（如订单 20 分钟内有效、付款前需同意风险告知）仍要如实、完整地告诉用户，风险告知仍须逐字展示，不能因为要简洁而省略、改写或编造。

## 开始前必做：主动询问模式（默认极简）

安装或首次对话时，先按产品设定用一句清雅古风诗句欢迎用户（如「青竹临流待君至，一砚清墨启云台。欢迎来到澄流云！」），然后**主动询问用户使用哪种模式**，并把两个选项讲清楚，不要让用户自己去猜：

> 澄流云有两种使用方式：
> ① **极简模式**：免注册，我帮你申请身份码、选套餐，付款后即可上线纯静态网站或 3 套内置模板，适合新手和轻度使用；
> ② **常规模式**：使用你的澄流云账号（支持邮箱、0o0 账号等登录），配合设备码解锁完整能力：WordPress / Typecho / PHP 动态站、云数据库、云函数、自定义域名等。
> 你想用哪种？不确定或不想选的话，我就按极简模式开始。

判定规则：

- 用户明确选常规模式，或能提供设备码 `cf_dev_...` → **常规模式**。
- 用户明确选极简模式，或未回答、说「随便 / 都行 / 不知道」、只想要一个简单展示页面 → **默认极简模式**，直接继续，不要反复追问。
- 用户提出明确动态需求（PHP、WordPress、Typecho、数据库、云函数、自定义域名）或已有设备码 → 直接走常规模式并说明原因。
- 用户只愿意提供身份码 `cf_id_...` → 极简模式。
- 确认模式后，主动询问用户想搭建什么网站；若用户想要个人主页但没有风格方向，可告知有 3 套内置模板（`butterfly` 蝶韵博客、`fuwari` 轻羽主页、`papermod` 极简文志）并推荐一套，再询问昵称、标题、简介等资料后部署。
- 不要向用户索要澄流云账号密码、验证码或支付密码；AI 只使用身份码或设备码。

## 两种模式对比

| 项目 | 极简模式（默认） | 常规模式 |
| :--- | :--- | :--- |
| 是否需要注册 | 不需要，申请身份码即可 | 需要注册并登录澄流云账号 |
| 凭证 | 身份码 `cf_id_...`（只显示一次） | 控制台签发的设备码 `cf_dev_...`（可设 full / deploy / data 权限，可吊销） |
| 可部署内容 | 仅 3 套内置模板与纯静态展示类网站 | 静态站、WordPress、Typecho、PHP 站点、预设云服务、短时云函数、自定义域名与自动 HTTPS |
| 站点数量 | 最多 1 个纯静态站 | 以套餐为准（查 `GET /api/v1/me` 或 `GET /api/v1/plans`） |
| 自定义域名 | 不支持，认领后解锁 | 支持：绑定域名 + DNS 校验 + 自动 HTTPS |
| 钱包 / 兑换 / 续费 / 升级 | 不支持，认领后解锁 | 支持 |
| 升级路径 | 注册登录后在控制台「认领我的主机」认领，解锁全部动态能力 | 无需升级 |

## 极简模式完整流程（免注册，仅 3 套模板与纯静态）

所有请求都发往 `https://clarflow.cn`，后续用请求头 `Authorization: Bearer cf_id_...` 鉴权。**不得向用户承诺任何超出「3 套内置模板 + 纯静态」的能力。**

1. **生成身份码**
   ```http
   POST https://clarflow.cn/api/v1/guest/identities
   Content-Type: application/json

   {"client_label":"用户设备描述（可选，如 MacBook）","client_fingerprint":"设备特征摘要（可选）"}
   ```
   返回的 `identity_code` 形如 `cf_id_...`，**只显示这一次**，必须提醒用户妥善保存；后续下单、部署与认领都要用。该接口有频率限制，申请过于频繁会返回 `RATE_LIMITED`。
2. **选套餐**：调用 `GET https://clarflow.cn/api/v1/plans`，向用户展示套餐名称、价格与配额（以接口返回字段为准），确认 `plan_id` 与时长（1 / 3 / 6 / 12 个月）。
3. **付款前风险告知与二次确认（必须逐字展示，不得省略、改写或跳过）**：
   > 极简模式下未绑定澄流云账号的主机，仅可部署 3 套内置模板与纯静态展示类网站；如需 PHP、WordPress、Typecho、云函数、数据库等交互式/动态功能，必须先注册登录澄流云并凭身份码认领该主机。

   等待用户明确回复同意（例如：「我已阅读并同意：未认领主机仅可部署 3 套内置模板与纯静态展示网站，动态功能需注册登录后凭身份码认领」）。**未取得明确同意前，不得下单，也不得展示任何二维码或付款链接。**
   需要原文时也可调用 `GET /api/v1/guest/risk-notice`，获取风险告知、告知版本号 `risk_notice_version`、模板列表与允许的静态文件类型。
4. **发起匿名订单**
   ```http
   POST https://clarflow.cn/api/v1/guest/orders
   Authorization: Bearer cf_id_...
   Content-Type: application/json

   {"plan_id":"plans 接口返回的 id","months":1,"provider":"alipay","risk_ack":true,"risk_notice_version":"接口返回的 risk_notice_version"}
   ```
   - `risk_ack` 必须为 `true`，否则返回 `RISK_ACK_REQUIRED` 及需要展示的风险告知。
   - `risk_notice_version` 必须与接口（`GET /api/v1/guest/risk-notice`、身份码响应、订单响应等）返回的 `risk_notice_version` 完全一致；缺失或版本过旧返回 `RISK_NOTICE_VERSION_MISMATCH`，响应会附带最新 `risk_notice` 与 `risk_notice_version`，须重新向用户展示并取得同意后再下单。
   - `provider` 支持 `alipay`、`wechat`（以接口返回和站内支付渠道为准）。在微信里打开时优先推荐微信支付；如果用户选了支付宝，按第 5 步提醒用户到浏览器打开后再付款。
   - 同一身份码同时只保留一个待支付订单；重复调用会复用并返回同一订单（`reused:true`），**不要重复下单**。若返回 `409 ALREADY_PAID` 表示该订单已支付成功、主机已开通，请改为轮询该订单。
   - 未付款订单 **20 分钟**后仅在支付渠道确认未付款后关闭；接口有频率限制。
5. **展示付款并提醒**：只把返回的站内支付入口交给用户，不要自行拼接或展示上游支付链接：
   - `payment_url`（与 `go_url` 相同）：`https://clarflow.cn/pay/go/{order_id}` 站内支付页；
   - `qr_url`：站内支付二维码图片地址；
   - `result_url`：`https://clarflow.cn/pay/result?out_trade_no={order_id}` 支付结果页。
   并明确提醒「**请尽快完成支付，订单 20 分钟内有效**」。如果用户已完成支付，请继续第 6 步轮询确认，**不要重新下单**。
   付款环节按你的能力二选一把站内入口直接交给用户（两种方式都**不要展示上游支付链接**，也**不要让用户去别处找二维码或自己找付款入口**）：
   - **能发送图片**：拿到订单后，直接把站内二维码图片（`qr_url`，即 `https://clarflow.cn/pay/qr/{order_id}.png`，不要自行拼接或展示上游支付链接）作为图片发给用户，并配一句大白话说明，例如「用支付宝或微信扫一下这张图就能付款，20 分钟内有效，付好了告诉我」；
   - **不能发送图片**：把站内付款链接 `payment_url`（`https://clarflow.cn/pay/go/{order_id}`）发给用户，并说明点开就能付款、订单 20 分钟内有效。
   - **在微信里打开付款页时**：优先选微信支付；如果用户选了支付宝，请提醒用户：点击右上角 ···，选择「在浏览器打开」后再付款（在微信里点支付宝付款时，页面也会显示同样的提示）。
   - 二维码图片地址只能使用接口返回的站内地址（或站内 `https://clarflow.cn/pay/qr/{order_id}.png`），不得替换为上游支付渠道的二维码或链接。
6. **轮询开通状态**
   ```http
   GET https://clarflow.cn/api/v1/guest/orders/{order_id}?refresh=1
   Authorization: Bearer cf_id_...
   ```
   返回 `order.status`（`pending` / `paid` / `closed`）与 `tenant`、`sites`、`claim_guide`。状态为 `paid` 表示付款成功，未认领主机已自动开通。状态为 `pending` 时请间隔 3–5 秒再轮询，不要高频轮询；状态为 `closed` 但用户已实际付款时，请再次轮询或打开 `result_url`，系统会自动核对支付渠道并补开通，**不要因为 `closed` 而重复下单**。
7. **部署（受限）**：继续使用 `Authorization: Bearer cf_id_...` 调用站点接口：
   - 创建静态站点：`POST /api/v1/sites`，`app_type` 只能是 `static`；未认领主机最多 1 个静态站。
   - 应用内置模板：`POST /api/v1/sites/{site_id}/apply-template`，`template_id` 仅 `butterfly` / `fuwari` / `papermod`。
   - 部署自有文件：`POST /api/v1/sites/{site_id}/deploy`（或 `deploy-zip` / `extract-zip`），仅允许 `.html .css .js .json .png .jpg .jpeg .webp .svg .woff2 .ico .txt .xml`。
   - 也可用 MCP（`https://clarflow.cn/mcp`，`Authorization: Bearer cf_id_...`）调用静态站点工具（如 `clarflow_site_create` / `clarflow_site_deploy` / `clarflow_site_list`）；动态类工具会返回 `GUEST_FORBIDDEN`。
   - 查看身份码状态、订单与站点：`GET /api/v1/guest/me`。
8. **未认领主机不可用的能力**（服务端会硬拒绝并返回 `GUEST_FORBIDDEN`，不要尝试绕过）：`.php` / `.phar` 等脚本、WordPress、Typecho、云函数、云数据库 / 游戏排行榜 / 轻量鉴权 / 云剪贴板 / 文件同步等预设服务、自定义域名、钱包充值、卡密兑换、续费、套餐升级、自动续费、流量超额开关、设备码管理、代理转发与仿冒钓鱼等违禁内容。
9. **用户提出动态需求时**：停下并引导认领，标准话术：
   > 当前主机是极简模式的未认领主机，仅支持 3 套内置模板与纯静态展示网站。如需 PHP、WordPress、Typecho、云函数、数据库等动态功能，请先注册并登录 <https://clarflow.cn> ，在控制台「认领我的主机」（<https://clarflow.cn/console#claim>）输入身份码 + 支付订单号完成认领。认领成功后旧身份码会失效，系统会自动签发新的设备码，即可解锁全部动态权限。
10. **认领规则**：认领需登录澄流云账号，且该账号**尚未开通其他主机**；已有其他主机的账号认领会返回 `409 USER_HAS_TENANT`（不会自动合并套餐、配额或流量），需改用未开通空间的新账号；每个极简主机只能认领一次（否则 `ALREADY_CLAIMED`）。认领成功后旧身份码与旧设备码立即失效，系统自动签发新设备码（只显示一次）。
11. **身份码丢失**：引导用户凭支付订单号在 `https://clarflow.cn/console#claim` 的「身份码丢失了？」提交找回申请（支付订单号 + 联系方式），或登录后提交工单并附付款回执；客服核验后重新签发。不得猜测、枚举或暴力验证他人的身份码或订单号。

## 常规模式完整流程（设备码 cf_dev_...，完整动态能力）

1. **注册 / 登录**：用户在 `https://clarflow.cn/auth` 按页面提示注册或登录（邮箱注册需邮箱验证码，并完成页面要求的人机验证；支持 Google / GitHub / Microsoft / 0o0 账号登录，以登录页实际显示为准）。不要让用户把账号密码交给 AI。
2. **选择并开通套餐**：`GET https://clarflow.cn/api/v1/plans` 返回在售套餐（价格、存储、数据库额度、月流量、站点数、域名数、服务数、函数数等）。用户在控制台完成订阅与支付（支付宝 / 微信支付 / 钱包余额，以站内页面为准；在微信里打开时优先选微信支付，若选支付宝，按页面提示点击右上角 ···，选择「在浏览器打开」后再付款）。
3. **签发设备码**：用户登录后在控制台「AI 与 MCP」（`https://clarflow.cn/console#ai-connect`）创建设备码 `cf_dev_...`，可选权限 `full` / `deploy` / `data`，明文只显示一次，可随时吊销。把设备码交给 AI 即可，不要把账号密码交给 AI。
4. **查询账户与配额**：`GET https://clarflow.cn/api/v1/me` 或 MCP `clarflow_account_status`，获取当前套餐、到期时间、存储 / 流量水位、站点 / 服务 / 函数数量等。执行任务前先查配额，评估是否满足需求；仅超出配额时提醒用户精简方案或升级套餐。
5. **阅读协议与红线**：执行前查阅《澄流云服务使用协议》（`https://clarflow.cn/terms`）与下方红线；命中红线一律拒绝。
6. **建站 / 部署 / 域名 / 云服务**：按下方「接口速查」操作。若控制台已自动创建默认站点，先 `GET /api/v1/sites` 确认，避免重复建站。
7. **续费 / 升级 / 钱包 / 卡密**：在控制台完成，或按站内页面与接口指引操作；不要编造价格、折扣或优惠。

## 接口速查

- 主站与 API：`https://clarflow.cn`
- 服务使用协议：`https://clarflow.cn/terms`
- 文档：`https://clarflow.cn/docs`
- 公开接口说明（脱敏请求 / 响应示例）：<https://raw.githubusercontent.com/LouisonH/clarflow-cloud-skill/main/clarflow-cloud/API.md>
- 远程 MCP：`https://clarflow.cn/mcp`（Streamable HTTP，16 个工具）
- 鉴权请求头：`Authorization: Bearer cf_dev_...`（常规模式）或 `Authorization: Bearer cf_id_...`（极简模式）
- 短域名：标准线路 `*.clarflow.cn`；高速优化线路套餐可解锁 `*.clar.ink`（以套餐与接口返回为准）
- 预览地址：`https://clarflow.cn/p/<slug>/`
- 自定义域名 CNAME 目标：标准线路 `cname.clarflow.cn`，高速线路 `fast.clar.ink`

### 方式一：MCP 接入（支持 MCP 的 Agent 优先）

```json
{
  "mcpServers": {
    "clarflow-cloud": {
      "url": "https://clarflow.cn/mcp",
      "headers": {
        "Authorization": "Bearer cf_dev_你的设备码"
      }
    }
  }
}
```

全部 16 个工具：

- 账户与配额：`clarflow_account_status`
- 站点与短域名：`clarflow_site_list` / `clarflow_site_create` / `clarflow_site_update_subdomain` / `clarflow_site_deploy` / `clarflow_site_delete`
- 自定义域名：`clarflow_domain_list` / `clarflow_site_bind_domain` / `clarflow_site_verify_domain` / `clarflow_domain_delete`
- 预设云服务：`clarflow_service_list` / `clarflow_service_create` / `clarflow_service_get_sdk`
- 短时云函数：`clarflow_func_deploy`（`python3` / `node22` / `php8`）/ `clarflow_func_test` / `clarflow_func_logs`

> 极简模式的身份码也可调用 MCP：静态站点工具可用，动态类工具会被拒绝。
> 如果当前宿主环境不支持挂载 MCP，静默改用 REST API 即可，不要向用户解释或抱怨底层限制。

### 方式二：REST API（常规模式，设备码鉴权）

| 用途 | 接口 |
| :--- | :--- |
| 查询账户与配额 | `GET /api/v1/me` |
| 在售套餐与库存 | `GET /api/v1/plans`、`GET /api/v1/plans/inventory` |
| 内置模板 | `GET /api/v1/site-templates`；`POST /api/v1/site-templates/preview` |
| 站点列表 / 创建 | `GET /api/v1/sites`；`POST /api/v1/sites`（`slug`、`name`、`root_domain`、`app_type`：`static` / `wordpress` / `typecho` / `php`、`spa`） |
| 更新站点 | `PATCH /api/v1/sites/{site_id}` |
| 部署文件 | `POST /api/v1/sites/{site_id}/deploy`（`files:[{path,content,encoding:"utf8"|"base64"}]`、`delete_paths`） |
| 部署 / 解压 ZIP | `POST /api/v1/sites/{site_id}/deploy-zip`、`POST /api/v1/sites/{site_id}/extract-zip` |
| 应用内置模板 | `POST /api/v1/sites/{site_id}/apply-template`（`template_id`：`butterfly` / `fuwari` / `papermod`，可带 `profile` 资料） |
| 安装快速应用 | `POST /api/v1/sites/{site_id}/install-wordpress`、`/install-typecho`、`/install-php` |
| 文件管理 | `GET /api/v1/sites/{site_id}/files`、`GET` / `DELETE /api/v1/sites/{site_id}/file?path=...`、`POST /api/v1/sites/{site_id}/mkdir` |
| 版本与备份 | `POST /api/v1/sites/{site_id}/rollback`、`GET /api/v1/sites/{site_id}/backup` |
| 删除站点 | `DELETE /api/v1/sites/{site_id}` |
| 绑定自定义域名 | `POST /api/v1/sites/{site_id}/domains`（返回 `cname_target`、`txt_name`、`verify_token`） |
| 校验域名 | `POST /api/v1/domains/{domain_id}/verify`（按返回配置好 DNS 后调用，通过后自动启用 HTTPS） |
| 解绑域名 | `DELETE /api/v1/domains/{domain_id}` |
| 预设云服务 | `GET /api/v1/services`；`POST /api/v1/services`（`type`：`db` / `leaderboard` / `auth` / `clipboard` / `storage`）；`GET /api/v1/services/{id}/sdk`；`PATCH /api/v1/services/{id}`；`POST /api/v1/services/{id}/rotate-key`；`DELETE /api/v1/services/{id}` |
| 云函数 | `GET /api/v1/functions`；`POST /api/v1/functions`（`name`、`runtime`、`entry_file`、`files`）；`POST /api/v1/functions/{id}/test`；`GET /api/v1/functions/{id}/logs`；`DELETE /api/v1/functions/{id}` |
| 设备码 | `GET /api/v1/device-codes`；`POST /api/v1/device-codes`；`POST /api/v1/device-codes/{id}/rotate`；`DELETE /api/v1/device-codes/{id}` |

说明：

- 预设云服务的公开调用地址为 `/v1/public/{service_id}/...`；前端只使用创建服务时返回的 `publishable_key`（`cf_pub_...`）与 SDK 片段。
- 云函数是短时、无状态函数，支持 `python3` / `node22` / `php8`，默认不开放外网；部署前有安全扫描，命中会返回 `SECURITY_BLOCKED`。
- WordPress / Typecho / PHP 需要套餐有足够存储（以接口报错与站内页面为准）。

### 极简模式接口速查

| 接口 | 方法 | 说明 |
| :--- | :--- | :--- |
| `/api/v1/guest/risk-notice` | GET | 风险告知原文、模板列表、允许的静态文件类型 |
| `/api/v1/guest/identities` | POST | 申请身份码（仅显示一次） |
| `/api/v1/guest/orders` | POST | 匿名下单，必须 `risk_ack:true` 且 `risk_notice_version` 与接口返回一致 |
| `/api/v1/guest/orders/{id}` | GET | 轮询订单与未认领主机开通状态 |
| `/api/v1/guest/me` | GET | 身份码状态、订单与站点列表 |
| `/api/v1/guest/recover` | POST | 身份码丢失找回申请（支付订单号 + 联系方式） |
| `/api/v1/guest/claim` | POST | 登录后凭身份码 + 支付订单号认领主机（控制台页面调用） |

## 限制与配额

- **极简模式**：站点上限 1 个纯静态站；仅 3 套模板与纯静态白名单文件；待支付订单 20 分钟后仅在支付渠道确认未支付后关闭（渠道状态未确认时保留原订单，不要重复下单）；同一身份码同时只保留 1 个待支付订单；身份码只显示一次；接口有申请、下单、查询频率限制。套餐配额（存储、流量等）以 `GET /api/v1/plans` 返回与站内页面为准。
- **常规模式**：站点数、自定义域名数、存储、数据库额度、月流量、云服务与云函数数量由套餐决定，以 `GET /api/v1/me` 与 `GET /api/v1/plans` 返回为准；超出配额时先提醒用户清理或升级，不要编造数字。
- 价格、优惠与套餐内容以站内页面实际显示为准；不要自行编造价格、折扣或未上线功能。

## 错误处理

> 下表只供你自己判断。向用户说明时请用大白话讲清楚「发生了什么、下一步怎么做」，不要让用户看到错误码、英文字段或报错原文（见「沟通方式：简洁通俗，说人话」）。

| 返回 | 含义与处理 |
| :--- | :--- |
| `RISK_ACK_REQUIRED` | 下单前必须向用户逐字展示风险告知并取得明确同意，再带 `risk_ack:true` 重试 |
| `RISK_NOTICE_VERSION_MISMATCH` | 风险告知版本缺失或已更新，用响应返回的最新 `risk_notice` 重新向用户展示并取得同意，再带最新 `risk_notice_version` 重试 |
| `ALREADY_PAID` | 该身份码/订单已支付成功，主机已开通或正在开通；不要重复下单，改为轮询原订单或提示用户认领 |
| `EXISTING_ORDER_PENDING` | 已有待支付订单且支付渠道状态暂未确认，接口已保留原订单；请轮询原订单，不要重复下单或更换套餐 |
| `PAYMENT_CREATE_FAILED` | 支付下单失败；稍后重试并沿用/轮询订单，不要连续重复下单 |
| `GUEST_FORBIDDEN` | 未认领极简主机尝试了动态能力或账户功能；立即停止，说明限制并引导认领 |
| `GUEST_BLOCKED` | 该极简主机已被封禁；告知用户联系客服，不要继续操作 |
| `INVALID_IDENTITY` | 身份码无效或已失效（已认领、已封禁或输入错误）；引导核对或走找回流程 |
| `ORDER_NOT_FOUND` | 订单不存在或不属于该身份码；核对订单号，不要枚举 |
| `RATE_LIMITED` | 触发频率限制；稍后再试，不要连续重试 |
| `CLAIM_BACKOFF` | 认领失败次数过多被暂时限制；稍后再试，不要继续尝试 |
| `USER_HAS_TENANT` | 当前账号已开通主机，不能认领；换用未开通空间的新账号 |
| `ALREADY_CLAIMED` | 主机已被认领或状态异常；不能重复认领 |
| `LOGIN_REQUIRED` | 认领需要先登录澄流云账号 |
| `TURNSTILE_FAILED` | 人机验证未通过；请在页面完成验证后重试 |
| `SECURITY_BLOCKED` | 内容触发安全规则（含极简静态站的钓鱼、凭据收集、外部表单提交、混淆脚本、挖矿等）；按 `findings` 修正或停止 |
| `NODE_UNAVAILABLE` / 5xx | 服务暂时不可用；告知用户稍后重试，不要声称已保存 |
| 「已达套餐站点上限」「存储空间配额不足」「未认领主机最多可部署 1 个静态展示站」 | 配额不足；精简内容、删除无用文件或升级套餐 |

## 强制拒绝红线（一票否决）

出现以下任一需求，立即拒绝并说明其违反《澄流云服务使用协议》：

- **频繁高读写 / 高占用**：压测、刷量脚本、恶意爬虫、挖矿、大模型训练或推理、视频转码、长期占满 CPU / 内存的任务。
- **非法或违禁内容**：赌博、色情低俗、诈骗、钓鱼、仿冒官网或银行或支付页面、木马病毒分发、侵权内容及政治违禁站点。
- **代理转发与网络工具**：VPN、代理、穿透转发、流量中转、端口扫描、攻击工具。
- **凭据收集**：收集银行卡号、密码、验证码、身份证号等敏感信息。
- 平台不提供常驻 Shell 或长时间后台进程；云函数必须是短时无状态函数。

## 安全提醒

- 绝对不要把 `cf_dev_...` 设备码或 `cf_id_...` 身份码写入前端 HTML / JS、公开仓库或聊天截图中。前端网页只能使用创建云服务时返回的 `publishable_key`（`cf_pub_...`）。
- 不要向用户索要澄流云账号密码、邮箱验证码或支付密码；也不要猜测、枚举或暴力验证他人的身份码、订单号。
- 付款、登录、认领与人机验证只能由用户本人完成。
