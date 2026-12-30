# Loon Plugins Security Audit Report

- **Generated at (UTC):** `2026-12-30T07:15:57+00:00`
- **Plugins audited:** 9
- **Unrewritten upstream script/mock URLs:** 0
- **Potential secret leaks:** 0

## Summary

| Plugin ID | Risk | Assets | Size | Net Matches | Dynamic Exec | Storage | CORS `*` | MITM Hosts | Flags |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | :---: | :--- | :--- |
| `bilibili-adblock` | `low` | 3 | 1,312,261 B | 3 | 0 | 16 | no | `biliverse.github.io`, `manga.bilibili.com`, `api.live.bilibili.com`, `api.vc.bilibili.com` (+9) | OK |
| `biliverse-enhanced` | `low` | 8 | 507,923 B | 4 | 0 | 27 | no | `biliverse.github.io`, `app.bilibili.com`, `app.biliapi.net`, `grpc.biliapi.net` | OK |
| `boxjs` | `high` | 1 | 114,244 B | 4 | 1 | 4 | YES | `boxjs.com`, `boxjs.net`, `*.boxjs.com`, `*.boxjs.net` | HIGH: `Access-Control-Allow-Origin: *` + eval/storage; WARN: dynamic exec (1 match(es)) |
| `dualsubs-youtube` | `low` | 6 | 403,480 B | 9 | 0 | 43 | no | `dualsubs.github.io`, `www.youtube.com`, `m.youtube.com`, `tv.youtube.com` (+4) | WARN: invisible chars (U+200B) |
| `net-lsp-x` | `low` | 1 | 63,873 B | 4 | 0 | 4 | YES | `net-lsp-x.com` | HIGH: `Access-Control-Allow-Origin: *` + eval/storage |
| `script-hub` | `medium` | 4 | 540,998 B | 22 | 15 | 23 | YES | `script.hub`, `*.script.hub` | HIGH: `Access-Control-Allow-Origin: *` + eval/storage; WARN: dynamic exec (15 match(es)) |
| `sub-store` | `medium` | 3 | 4,109,909 B | 45 | 105 | 36 | no | `sub.store` | WARN: dynamic exec (105 match(es)); WARN: invisible chars (U+0001, U+0002, U+0018, U+001F, U+200D) |
| `vvebo` | `low` | 2 | 1,406 B | 0 | 0 | 2 | no | `api.weibo.cn` | OK |
| `xiaomao-reverse-tools` | `high` | 4 | 68,953 B | 8 | 0 | 58 | no | `*` | HIGH: MITM `*` wildcard |

## Per-Plugin Details

### `bilibili-adblock` — BiliBili: ADBlock
- **Risk level:** `low`
- **Notes:** Bilibili ad-blocking. Optional SponsorBlock feature sends GET requests with video BV/cid to bsbsb.top when enabled.
- **MITM hosts (13):** `biliverse.github.io`, `manga.bilibili.com`, `api.live.bilibili.com`, `api.vc.bilibili.com`, `app.bilibili.com`, `app.biliapi.net`, `app.biliapi.com`, `api.bilibili.com`, `api.biliapi.net`, `grpc.biliapi.net`, `cm.bilibili.com`, `adtrack.qianwen.com`, `tkio-redirect.solar-engine.com`
- **Referenced script/mock URLs:** 16 (unrewritten: 0)
- **Distinct URL domains in assets (2):** `bsbsb.top`, `github.com`

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `BiliBili.ADBlock.boxjs.json` | 5,981 B | 0 | 0 | 0 | no |
| `request.bundle.js` | 215,238 B | 0 | 0 | 8 | no |
| `response.bundle.js` | 1,091,042 B | 3 | 0 | 8 | no |

### `biliverse-enhanced` — Biliverse: Enhanced
- **Risk level:** `low`
- **Notes:** Bilibili enhancement & UI customization. Vendors PreferencePanes api.js/home.html instead of tracking releases/latest.
- **MITM hosts (4):** `biliverse.github.io`, `app.bilibili.com`, `app.biliapi.net`, `grpc.biliapi.net`
- **Referenced script/mock URLs:** 12 (unrewritten: 0)
- **Distinct URL domains in assets (18):** `app.bilibili.com`, `biliverse.github.io`, `developer.mozilla.org`, `github.com`, `i0.hdslb.com`, `live.bilibili.com`, `lodash.com`, `love.bilibili.com`, `m.bilibili.com`, `mall.bilibili.com`, `member.bilibili.com`, `music.bilibili.com`, `preference-panes.invalid`, `s1.hdslb.com`, `www.bilibili.com`, `www.example.com`, `www.ietf.org`, `www.lodashjs.com`

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `Biliverse.Enhanced.PreferencePanes.json` | 8,158 B | 0 | 0 | 0 | no |
| `api.js` | 56,479 B | 0 | 0 | 11 | no |
| `bridge.mjs` | 6,715 B | 0 | 0 | 0 | no |
| `home.html` | 117,536 B | 4 | 0 | 0 | no |
| `home.json` | 2,077 B | 0 | 0 | 0 | no |
| `request.bundle.js` | 149,812 B | 0 | 0 | 8 | no |
| `response.bundle.js` | 165,562 B | 0 | 0 | 8 | no |
| `theme.css` | 1,584 B | 0 | 0 | 0 | no |

### `boxjs` — BoxJs
- **Risk level:** `high`
- **Notes:** Keep disabled by default. Enable temporarily only when accessing boxjs.com/boxjs.net.
- **MITM hosts (4):** `boxjs.com`, `boxjs.net`, `*.boxjs.com`, `*.boxjs.net`
- **Referenced script/mock URLs:** 1 (unrewritten: 0)
- **Distinct URL domains in assets (11):** `127.0.0.1`, `api.btstu.cn`, `avatars0.githubusercontent.com`, `avatars1.githubusercontent.com`, `avatars3.githubusercontent.com`, `boxjs.com`, `cdn.jsdelivr.net`, `github.com`, `raw.githubusercontent.com`, `t.me`, `uploadbeta.com`
- **Flags:** HIGH: `Access-Control-Allow-Origin: *` + eval/storage, WARN: dynamic exec (1 match(es))

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `chavy.boxjs.js` | 114,244 B | 4 | 1 | 4 | YES |

### `dualsubs-youtube` — DualSubs: YouTube
- **Risk level:** `low`
- **Notes:** YouTube dual subtitles. Vendors DualSubs/Universal & PreferencePanes scripts; network calls only target chosen translation API.
- **MITM hosts (8):** `dualsubs.github.io`, `www.youtube.com`, `m.youtube.com`, `tv.youtube.com`, `music.youtube.com`, `youtubei.googleapis.com`, `-redirector*.googlevideo.com`, `*.googlevideo.com`
- **Referenced script/mock URLs:** 14 (unrewritten: 0)
- **Distinct URL domains in assets (19):** `DualSubs.github.io`, `api-free.deepl.com`, `api.cognitive.microsofttranslator.com`, `api.cognitive.microsofttranslator.us`, `api.deepl.com`, `api.translator.azure.cn`, `clients5.google.com`, `developer.mozilla.org`, `fanyi-api.baidu.com`, `github.com`, `lodash.com`, `openapi.youdao.com`, `translate.google.com`, `translate.googleapis.com`, `translation.googleapis.com`, `www.example.com`, `www.ietf.org`, `www.lodashjs.com`, `www.youtube.com`
- **Flags:** WARN: invisible chars (U+200B)

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `Composite.Subtitles.response.bundle.js` | 65,498 B | 3 | 0 | 8 | no |
| `DualSubs.YouTube.PreferencePanes.json` | 1,953 B | 0 | 0 | 0 | no |
| `Translate.response.bundle.js` | 125,684 B | 3 | 0 | 8 | no |
| `api.js` | 56,479 B | 0 | 0 | 11 | no |
| `request.bundle.js` | 82,611 B | 3 | 0 | 8 | no |
| `response.bundle.js` | 71,255 B | 0 | 0 | 8 | no |

### `net-lsp-x` — 网络信息 𝕏
- **Risk level:** `low`
- **Notes:** IP / ASN / entrance-landing inspector. Triggers network-changed queries to public IP services on network switches.
- **MITM hosts (1):** `net-lsp-x.com`
- **Referenced script/mock URLs:** 3 (unrewritten: 0)
- **Distinct URL domains in assets (34):** `1.0.0.1`, `119.28.28.28`, `127.0.0.1`, `223.6.6.6`, `8.8.4.4`, `admin-app.edifier.com`, `api-ipv4.ip.sb`, `api-ipv6.ip.sb`, `api-v3.`, `api.bilibili.com`, `api.ipapi.is`, `api.live.bilibili.com`, `api.zhuishushenqi.com`, `api6.ipify.org`, `cip.cc`, `dashi.163.com`, `foundation-ipv4.youdao.com`, `foundation-ipv6.youdao.com`, `ihateregex.io`, `ip-api.com`, `ip.im`, `ip.ip233.cn`, `ip.netart.cn`, `ip.qtfm.cn`, `ip233.cn` (+9 more)
- **Flags:** HIGH: `Access-Control-Allow-Origin: *` + eval/storage

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `net-lsp-x.js` | 63,873 B | 4 | 0 | 4 | YES |

### `script-hub` — Script Hub: 重写 & 规则集转换
- **Risk level:** `medium`
- **Notes:** Official upstream (Script-Hub-Org/Script-Hub). Dynamically fetches and converts remote scripts on demand.
- **MITM hosts (2):** `script.hub`, `*.script.hub`
- **Referenced script/mock URLs:** 4 (unrewritten: 0)
- **Distinct URL domains in assets (14):** `api.boxjs.app`, `cdn.jsdelivr.net`, `cli.vuejs.org`, `github.com`, `local.text`, `mdn.io`, `new-issue.vuejs.org`, `quantumult.app`, `raw.githubusercontent.com`, `script.hub`, `t.me`, `unpkg.com`, `www.nsloon.com`, `www.w3.org`
- **Flags:** HIGH: `Access-Control-Allow-Origin: *` + eval/storage, WARN: dynamic exec (15 match(es))

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `Rewrite-Parser.js` | 225,518 B | 4 | 4 | 4 | YES |
| `rule-parser.js` | 25,016 B | 4 | 4 | 4 | YES |
| `script-converter.js` | 29,542 B | 10 | 4 | 11 | YES |
| `script-hub.js` | 260,922 B | 4 | 3 | 4 | YES |

### `sub-store` — Sub-Store
- **Risk level:** `medium`
- **Notes:** Official upstream (sub-store-org/Sub-Store). Manages proxy subscriptions and optional Gist sync.
- **MITM hosts (1):** `sub.store`
- **Referenced script/mock URLs:** 3 (unrewritten: 0)
- **Distinct URL domains in assets (27):** `1.0.0.1`, `119.28.28.28`, `223.6.6.6`, `8.8.4.4`, `a.com`, `api.github.com`, `cdn3.iconfinder.com`, `code.google.com`, `crypto-js.googlecode.com`, `dns.alidns.com`, `doh-pure.onedns.net`, `doh.pub`, `feross.org`, `getsurfboard.com`, `github.com`, `gitlab.com`, `ip-api.com`, `lodash.com`, `npms.io`, `openjsf.org`, `peggyjs.org`, `sub-store.vercel.app`, `sub.xream.eu.org`, `substore.stash`, `telegram.me` (+2 more)
- **Flags:** WARN: dynamic exec (105 match(es)), WARN: invisible chars (U+0001, U+0002, U+0018, U+001F, U+200D)

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `cron-sync-artifacts.min.js` | 1,333,066 B | 15 | 31 | 12 | no |
| `sub-store-0.min.js` | 1,403,878 B | 15 | 37 | 12 | no |
| `sub-store-1.min.js` | 1,372,965 B | 15 | 37 | 12 | no |

### `vvebo` — VVebo Loon 专用
- **Risk level:** `low`
- **Notes:** Fixes VVebo user timeline & fans list. Vendors both scripts from suiyuran/stash (zero outbound requests).
- **MITM hosts (1):** `api.weibo.cn`
- **Referenced script/mock URLs:** 4 (unrewritten: 0)
- **Distinct URL domains in assets (0):** none

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `fix-vvebo-fans.js` | 277 B | 0 | 0 | 0 | no |
| `fix-vvebo-user-timeline.js` | 1,129 B | 0 | 0 | 2 | no |

### `xiaomao-reverse-tools` — XiaoMao 逆向分析工具链（4 合 1）
- **Risk level:** `high`
- **Notes:** Static code is currently clean, but wildcard MITM exposes all HTTPS traffic. Keep disabled by default.
- **MITM hosts (1):** `*`
- **Referenced script/mock URLs:** 4 (unrewritten: 0)
- **Distinct URL domains in assets (2):** `github.com`, `raw.githubusercontent.com`
- **Flags:** HIGH: MITM `*` wildcard

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `ad_block.js` | 13,359 B | 2 | 0 | 13 | no |
| `resp_inspector.js` | 13,783 B | 2 | 0 | 17 | no |
| `sign_lab.js` | 25,759 B | 2 | 0 | 15 | no |
| `vip_patch.js` | 16,052 B | 2 | 0 | 13 | no |

