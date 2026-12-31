# loon-plugins

自托管的 Loon 插件镜像仓库（共 **23 个**插件），将所有引用的脚本与资源文件完整托管在本仓库，避免上游静默变更。

**仓库机制：**
1. **固定版本托管**：每个 `.plugin` 引用的脚本与静态资源（`.js` / `.mjs` / `.html` / `.json` / `.css`）均完整同步至 `assets/<plugin-id>/`，并将插件内的 `script-path=`、`script()`、`mock_file()` 改写为指向本仓库。
2. **同步前检查**：上游更新先拉取到 `.staging/` 生成 diff 并运行静态检查（MITM 配置、外链域名、网络请求、动态执行、`CORS *`、隐蔽字符与密钥模式），确认后再合并推送。
3. **不含个人敏感信息**：本仓库为公开仓库，仅保存插件清单与公开脚本，不存放 Cookie、Token、机场订阅或个人 `.lcf` 配置。

---

## 手机 Loon 订阅地址

> **风险提示**：标有 `high` 的两个插件（`boxjs`、`xiaomao-reverse-tools`）以及 `script-hub` 平时请保持**关闭**，仅在需要时临时开启。

| 插件 | 风险等级 | Loon 订阅 URL | 使用说明 |
| :--- | :---: | :--- | :--- |
| Biliverse: Enhanced | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/biliverse-enhanced.plugin` | B 站功能增强与界面自定义 |
| BiliBili: ADBlock | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/bilibili-adblock.plugin` | B 站去广告；开启空降助手时会向 `bsbsb.top` 查询片段信息 |
| DualSubs: YouTube | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/dualsubs-youtube.plugin` | YouTube 双语字幕 |
| YouTube Enhance | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/youtube-enhance.plugin` | YouTube / YouTube Music 去广告与界面增强；特定 `initplayback` 请求会重定向至 `init-stream.maasea.workers.dev` |
| iRingo: WeatherKit | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/iringo-weatherkit.plugin` | Apple 天气数据与空气质量增强 |
| 12306 去广告 | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/12306-adblock.plugin` | 铁路 12306 开屏与广告拦截 |
| 什么值得买去广告 | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/smzdm-adblock.plugin` | 什么值得买 App 去广告 |
| 京东去广告 | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/jd-adblock.plugin` | 京东 App 去广告与更新提示拦截 |
| 高德地图去广告 | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/amap-adblock.plugin` | 高德地图 App 去广告 |
| 美团去广告 | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/meituan-adblock.plugin` | 美团 App 去广告 |
| 小红书去广告 | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/xiaohongshu-adblock.plugin` | 小红书 App 去广告 |
| 微博去广告 | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/weibo-adblock.plugin` | 微博 App 去广告 |
| 冰山查成交 · 真实成交价 | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/bingshan-scatter.plugin` | 只读响应弹出当前房源真实成交单价/总价通知，零外部请求、不改写 body |
| 阿里云盘签到+奖励领取 | `medium` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/aliyun-drive-checkin.plugin` | 捕获并保存阿里云盘请求凭证（本地存储）；仅向 `auth.aliyundrive.com` / `member.aliyundrive.com` 发请求，含 08:00 定时任务 |
| 网络信息 𝕏 | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/net-lsp-x.plugin` | IP / ASN / 入口落地信息检测，切网时自动查询 |
| LoonKit · 网络辅助 | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/loonkit-diagnostics.plugin` | 节点出口、网络检测与流媒体解锁检测 |
| DNS 防泄露 | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/prevent-dns-leaks.plugin` | 将常见 DNS 泄露检测站点分流至代理 |
| Google 搜索重定向 | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/google-redirect.plugin` | 将 `google.cn` / `g.cn` 302 重定向至 `www.google.com` |
| VVebo Loon 专用 | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/vvebo.plugin` | 修复 VVebo 用户时间线与粉丝列表显示 |
| Sub-Store | `medium` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/sub-store.plugin` | 代理订阅管理与可选 Gist 同步 |
| Script Hub | `medium` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/script-hub.plugin` | 重写与规则集格式转换；含 `CORS *` 与参数 `eval()`，**按需开启、用完关闭** |
| BoxJs | `high` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/boxjs.plugin` | 脚本配置与持久化数据管理；含 `CORS *` 与 `/api/runScript`（`eval`），**平时关闭，改配置时再开** |
| XiaoMao 逆向分析工具链 | `high` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/xiaomao-reverse-tools.plugin` | 抓包与逆向分析工具；启用全量 `MITM hostname = *`，**平时关闭，调试时再开** |

最新静态审计结果见 [reports/audit-report.md](reports/audit-report.md)，文件校验和见 [lock.json](lock.json)。

---

## 日常更新与审计流程

```bash
# 1. 拉取上游最新内容到 .staging/，输出文件 diff 并执行严格安全扫描（不会改动正式目录）
python3 tools/sync_upstream.py check

# 若只想检查单个插件：
python3 tools/sync_upstream.py check --plugin bilibili-adblock

# 2. 审查 diff 与扫描结果确认无风险后，应用到正式目录并重新生成审计报告
python3 tools/sync_upstream.py apply

# 3. 复核 git diff 后提交推送，再到手机 Loon 刷新插件
git diff
git add -A && git commit -m "chore: update audited plugins" && git push
```

也可以随时单独运行严格安全审计：

```bash
python3 tools/audit_plugins.py --strict
```

---

## 导入本地 / 手动适配插件

将插件源文件放到 `local/<plugin-id>.plugin`，在 `upstream.json` 中登记 `"source_type": "local"` 与 `"local_path"` 后执行 `python3 tools/sync_upstream.py apply`，脚本会自动抓取引用的外部 JS、改写链接并完成审计。
