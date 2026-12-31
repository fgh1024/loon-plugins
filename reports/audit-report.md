# Loon Plugins Security Audit Report

- **Generated at (UTC):** `2026-12-31T08:59:47+00:00`
- **Plugins audited:** 23
- **Unrewritten upstream script/mock URLs:** 0
- **Potential secret leaks:** 0

## Summary

| Plugin ID | Risk | Assets | Size | Net Matches | Dynamic Exec | Storage | CORS `*` | MITM Hosts | Flags |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | :---: | :--- | :--- |
| `12306-adblock` | `low` | 1 | 4,535 B | 0 | 0 | 0 | no | `mobile.12306.cn` | OK |
| `aliyun-drive-checkin` | `medium` | 2 | 33,245 B | 12 | 0 | 8 | no | `member.aliyundrive.com`, `auth.alipan.com`, `aliyundrive.alipan.com`, `auth.aliyundrive.com` | OK |
| `amap-adblock` | `low` | 1 | 21,690 B | 0 | 0 | 0 | no | `amap-aos-info-nogw.amap.com`, `m*.amap.com`, `oss.amap.com`, `sns.amap.com` | OK |
| `bilibili-adblock` | `low` | 3 | 1,312,261 B | 3 | 0 | 16 | no | `biliverse.github.io`, `manga.bilibili.com`, `api.live.bilibili.com`, `api.vc.bilibili.com` (+9) | OK |
| `biliverse-enhanced` | `low` | 8 | 507,923 B | 4 | 0 | 27 | no | `biliverse.github.io`, `app.bilibili.com`, `app.biliapi.net`, `grpc.biliapi.net` | OK |
| `bingshan-scatter` | `low` | 1 | 2,030 B | 0 | 0 | 2 | no | `www.bingshanai.com` | OK |
| `boxjs` | `high` | 1 | 114,244 B | 4 | 1 | 4 | YES | `boxjs.com`, `boxjs.net`, `*.boxjs.com`, `*.boxjs.net` | HIGH: `Access-Control-Allow-Origin: *` + eval/storage; WARN: dynamic exec (1 match(es)) |
| `dualsubs-youtube` | `low` | 6 | 403,480 B | 9 | 0 | 43 | no | `dualsubs.github.io`, `www.youtube.com`, `m.youtube.com`, `tv.youtube.com` (+4) | WARN: invisible chars (U+200B) |
| `google-redirect` | `low` | 0 | 0 B | 0 | 0 | 0 | no | `www.google.cn`, `www.g.cn` | OK |
| `iringo-weatherkit` | `low` | 2 | 726,222 B | 6 | 0 | 16 | YES | `weatherkit.apple.com` | HIGH: `Access-Control-Allow-Origin: *` + eval/storage |
| `jd-adblock` | `low` | 1 | 6,421 B | 0 | 0 | 0 | no | `api.m.jd.com`, `*.jddebug.com`, `bdsp-x.jd.com`, `dsp-x.jd.com` (+3) | OK |
| `loonkit-diagnostics` | `low` | 3 | 33,707 B | 6 | 0 | 0 | no | - | OK |
| `meituan-adblock` | `low` | 1 | 2,090 B | 0 | 0 | 0 | no | `apimobile.meituan.com`, `img.meituan.net`, `p*.meituan.net`, `www.meituan.com` (+5) | OK |
| `net-lsp-x` | `low` | 1 | 63,873 B | 4 | 0 | 4 | YES | `net-lsp-x.com` | HIGH: `Access-Control-Allow-Origin: *` + eval/storage |
| `prevent-dns-leaks` | `low` | 0 | 0 B | 0 | 0 | 0 | no | - | OK |
| `script-hub` | `medium` | 4 | 540,998 B | 22 | 15 | 23 | YES | `script.hub`, `*.script.hub` | HIGH: `Access-Control-Allow-Origin: *` + eval/storage; WARN: dynamic exec (15 match(es)) |
| `smzdm-adblock` | `low` | 1 | 4,870 B | 0 | 0 | 0 | no | `haojia.m.smzdm.com`, `user-api.smzdm.com`, `app-api.smzdm.com`, `haojia-api.smzdm.com` (+5) | OK |
| `sub-store` | `medium` | 3 | 4,109,909 B | 45 | 105 | 36 | no | `sub.store` | WARN: dynamic exec (105 match(es)); WARN: invisible chars (U+0001, U+0002, U+0018, U+001F, U+200D) |
| `vvebo` | `low` | 2 | 1,406 B | 0 | 0 | 2 | no | `api.weibo.cn` | OK |
| `weibo-adblock` | `low` | 1 | 44,872 B | 0 | 0 | 0 | no | `*.weibo.cn`, `*.weibo.com` | OK |
| `xiaohongshu-adblock` | `low` | 1 | 24,734 B | 4 | 0 | 4 | no | `mediacloud.xiaohongshu.com`, `edith.xiaohongshu.com`, `www.xiaohongshu.com`, `rec.xiaohongshu.com` (+1) | OK |
| `xiaomao-reverse-tools` | `high` | 4 | 68,953 B | 8 | 0 | 58 | no | `*` | HIGH: MITM `*` wildcard |
| `youtube-enhance` | `low` | 2 | 176,997 B | 8 | 0 | 8 | no | `*.googlevideo.com`, `youtubei.googleapis.com` | OK |

## Per-Plugin Details

### `12306-adblock` — 12306 去广告
- **Risk level:** `low`
- **Notes:** Railway 12306 splash screen and in-app ad-blocking (zirawell/R-Store).
- **MITM hosts (1):** `mobile.12306.cn`
- **Referenced script/mock URLs:** 1 (unrewritten: 0)
- **Distinct URL domains in assets (1):** `raw.githubusercontent.com`

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `mgw.js` | 4,535 B | 0 | 0 | 0 | no |

### `aliyun-drive-checkin` — 阿里云盘签到+奖励领取
- **Risk level:** `medium`
- **Notes:** Aliyun Drive daily check-in and reward claim (XiaoMao + zqzess scripts). Captures the Aliyun Drive request headers/refresh token and stores them locally in Loon persistent store; outbound requests only target auth.aliyundrive.com and member.aliyundrive.com.
- **MITM hosts (4):** `member.aliyundrive.com`, `auth.alipan.com`, `aliyundrive.alipan.com`, `auth.aliyundrive.com`
- **Referenced script/mock URLs:** 3 (unrewritten: 0)
- **Distinct URL domains in assets (7):** `aliyundrive.com`, `auth.aliyundrive.com`, `github.com`, `member.aliyundrive.com`, `pages.aliyundrive.com`, `raw.githubusercontent.com`, `t.me`

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `XiaoMaoALiSignReward.js` | 13,189 B | 7 | 0 | 4 | no |
| `aDriveCheckIn.js` | 20,056 B | 5 | 0 | 4 | no |

### `amap-adblock` — 高德地图去广告
- **Risk level:** `low`
- **Notes:** Amap (Gaode Maps) app ad-blocking (zirawell/R-Store).
- **MITM hosts (4):** `amap-aos-info-nogw.amap.com`, `m*.amap.com`, `oss.amap.com`, `sns.amap.com`
- **Referenced script/mock URLs:** 14 (unrewritten: 0)
- **Distinct URL domains in assets (1):** `raw.githubusercontent.com`

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `amap.js` | 21,690 B | 0 | 0 | 0 | no |

### `bilibili-adblock` — BiliBili: ADBlock
- **Risk level:** `low`
- **Notes:** Bilibili ad-blocking. Optional SponsorBlock queries bsbsb.top with video BV/cid when enabled.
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
- **Notes:** Bilibili enhancement and UI customization.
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

### `bingshan-scatter` — 冰山查成交 · 真实成交价
- **Risk level:** `low`
- **Notes:** Read-only http-response hook on www.bingshanai.com transaction_scatter_data; posts a local notification with the matched transaction's unit/total price. No outbound requests, does not alter response body.
- **MITM hosts (1):** `www.bingshanai.com`
- **Referenced script/mock URLs:** 1 (unrewritten: 0)
- **Distinct URL domains in assets (0):** none

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `bsv3.js` | 2,030 B | 0 | 0 | 2 | no |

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
- **Notes:** YouTube dual subtitles; queries the configured translation API when translating subtitles.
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

### `google-redirect` — Google 搜索重定向
- **Risk level:** `low`
- **Notes:** 302 redirect from google.cn and g.cn to www.google.com.
- **MITM hosts (2):** `www.google.cn`, `www.g.cn`
- **Referenced script/mock URLs:** 0 (unrewritten: 0)
- **Distinct URL domains in assets (0):** none

### `iringo-weatherkit` — iRingo: WeatherKit
- **Risk level:** `low`
- **Notes:** Apple Weather data, air quality, and precipitation enhancements (NSRingo/WeatherKit v4.0.0).
- **MITM hosts (1):** `weatherkit.apple.com`
- **Referenced script/mock URLs:** 6 (unrewritten: 0)
- **Distinct URL domains in assets (12):** `api.caiyunapp.com`, `api.waqi.info`, `api2.waqi.info`, `caiyunapp.com`, `developer.qweather.com`, `raw.githubusercontent.com`, `singer.caiyunhub.com`, `waqi.info`, `weatherkit.apple.com`, `www.12379.cn`, `www.caiyunapp.com`, `www.qweather.com`
- **Flags:** HIGH: `Access-Control-Allow-Origin: *` + eval/storage

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `request.bundle.js` | 265,969 B | 3 | 0 | 8 | YES |
| `response.bundle.js` | 460,253 B | 3 | 0 | 8 | no |

### `jd-adblock` — 京东去广告
- **Risk level:** `low`
- **Notes:** JD app ad-blocking and update prompt suppression (zirawell/R-Store).
- **MITM hosts (7):** `api.m.jd.com`, `*.jddebug.com`, `bdsp-x.jd.com`, `dsp-x.jd.com`, `storage.360buyimg.com`, `img*.360buyimg.com`, `storage.jd.com`
- **Referenced script/mock URLs:** 1 (unrewritten: 0)
- **Distinct URL domains in assets (1):** `raw.githubusercontent.com`

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `jd.js` | 6,421 B | 0 | 0 | 0 | no |

### `loonkit-diagnostics` — LoonKit · 网络辅助
- **Risk level:** `low`
- **Notes:** Node exit, network diagnostics, and streaming unlock checker (YohakuSama/loonkit).
- **MITM hosts (0):** none
- **Referenced script/mock URLs:** 3 (unrewritten: 0)
- **Distinct URL domains in assets (12):** `chatgpt.com`, `disney.api.edge.bamgrid.com`, `github.com`, `ios.chat.openai.com`, `ipconfig.is`, `startup.core.indazn.com`, `us1-prod-direct.discoveryplus.com`, `wifi.vivo.com.cn`, `www.gstatic.com`, `www.netflix.com`, `www.paramountplus.com`, `www.youtube.com`

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `media-unlock.js` | 15,047 B | 2 | 0 | 0 | no |
| `network-diagnostics.js` | 10,305 B | 2 | 0 | 0 | no |
| `node-intelligence.js` | 8,355 B | 2 | 0 | 0 | no |

### `meituan-adblock` — 美团去广告
- **Risk level:** `low`
- **Notes:** Meituan app ad-blocking (zirawell/R-Store).
- **MITM hosts (9):** `apimobile.meituan.com`, `img.meituan.net`, `p*.meituan.net`, `www.meituan.com`, `s3plus.meituan.net`, `w.meituan.net`, `flowplus.meituan.net`, `portal-portm.meituan.com`, `sqt.meituan.com`
- **Referenced script/mock URLs:** 1 (unrewritten: 0)
- **Distinct URL domains in assets (1):** `raw.githubusercontent.com`

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `meituan.js` | 2,090 B | 0 | 0 | 0 | no |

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

### `prevent-dns-leaks` — DNS 防泄露
- **Risk level:** `low`
- **Notes:** Routing rules directing common DNS leak test domains through proxy.
- **MITM hosts (0):** none
- **Referenced script/mock URLs:** 0 (unrewritten: 0)
- **Distinct URL domains in assets (0):** none

### `script-hub` — Script Hub: 重写 & 规则集转换
- **Risk level:** `medium`
- **Notes:** Rewrite and ruleset converter (Script-Hub-Org/Script-Hub). Exposes CORS * and URL-driven eval; keep disabled unless actively converting scripts.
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

### `smzdm-adblock` — 什么值得买去广告
- **Risk level:** `low`
- **Notes:** SMZDM app ad-blocking (zirawell/R-Store).
- **MITM hosts (9):** `haojia.m.smzdm.com`, `user-api.smzdm.com`, `app-api.smzdm.com`, `haojia-api.smzdm.com`, `homepage-api.smzdm.com`, `article-api.smzdm.com`, `qianbao.smzdm.com`, `s-api.smzdm.com`, `post.m.smzdm.com`
- **Referenced script/mock URLs:** 9 (unrewritten: 0)
- **Distinct URL domains in assets (1):** `raw.githubusercontent.com`

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `smzdm.js` | 4,870 B | 0 | 0 | 0 | no |

### `sub-store` — Sub-Store
- **Risk level:** `medium`
- **Notes:** Proxy subscription manager with optional Gist sync (sub-store-org/Sub-Store).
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
- **Notes:** Fixes VVebo user timeline and follower list display.
- **MITM hosts (1):** `api.weibo.cn`
- **Referenced script/mock URLs:** 4 (unrewritten: 0)
- **Distinct URL domains in assets (0):** none

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `fix-vvebo-fans.js` | 277 B | 0 | 0 | 0 | no |
| `fix-vvebo-user-timeline.js` | 1,129 B | 0 | 0 | 2 | no |

### `weibo-adblock` — 微博去广告
- **Risk level:** `low`
- **Notes:** Weibo app ad-blocking (zirawell/R-Store).
- **MITM hosts (2):** `*.weibo.cn`, `*.weibo.com`
- **Referenced script/mock URLs:** 19 (unrewritten: 0)
- **Distinct URL domains in assets (1):** `raw.githubusercontent.com`

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `weibo.js` | 44,872 B | 0 | 0 | 0 | no |

### `xiaohongshu-adblock` — 小红书去广告
- **Risk level:** `low`
- **Notes:** Xiaohongshu app ad-blocking (zirawell/R-Store).
- **MITM hosts (5):** `mediacloud.xiaohongshu.com`, `edith.xiaohongshu.com`, `www.xiaohongshu.com`, `rec.xiaohongshu.com`, `ci.xiaohongshu.com`
- **Referenced script/mock URLs:** 11 (unrewritten: 0)
- **Distinct URL domains in assets (1):** `raw.githubusercontent.com`

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `xiaohongshu.js` | 24,734 B | 4 | 0 | 4 | no |

### `xiaomao-reverse-tools` — XiaoMao 逆向分析工具链（4 合 1）
- **Risk level:** `high`
- **Notes:** Reverse-engineering toolkit with wildcard MITM (*). Keep disabled unless actively debugging.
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

### `youtube-enhance` — YouTube Enhance
- **Risk level:** `low`
- **Notes:** YouTube and YouTube Music ad-blocking and UI enhancements (Maasea/sgmodule). Matched initplayback requests redirect to init-stream.maasea.workers.dev.
- **MITM hosts (2):** `*.googlevideo.com`, `youtubei.googleapis.com`
- **Referenced script/mock URLs:** 3 (unrewritten: 0)
- **Distinct URL domains in assets (2):** `github.com`, `init-stream.maasea.workers.dev`

| Asset | Size | Net | Exec | Store | CORS `*` |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `youtube.request.js` | 44,024 B | 4 | 0 | 4 | no |
| `youtube.response.js` | 132,973 B | 4 | 0 | 4 | no |

