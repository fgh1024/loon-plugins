# loon-plugins

自托管并经过安全审计的 Loon 插件镜像仓库。

**核心安全原则：**
1. **零上游热更新**：每个 `.plugin` 引用的全部脚本（`.js` / `.mjs` / `.html` / `.json` / `.css`）均已完整同步至本仓库 `assets/<plugin-id>/`，并将 `script-path=`、`script()`、`mock_file()` 全部改写指向本仓库。
2. **先审计、后同步**：上游更新先拉取到 `.staging/` 做 diff 与静态安全扫描（MITM 通配符、外链域名、`$httpClient`/`fetch`、`eval`、`CORS *`、隐蔽字符、密钥泄露检测），确认无误后再合并推送。
3. **零个人隐私**：本仓库为公开仓库，仅保存插件清单与公开上游脚本，**绝不存放** Cookie、Token、机场订阅或个人 `.lcf` 配置。

---

## 手机 Loon 订阅地址

> **风险提示**：标有 `high` 的两个插件平时请保持**关闭**，仅在需要时临时开启。

| 插件 | 风险等级 | Loon 订阅 URL | 使用说明 |
| :--- | :---: | :--- | :--- |
| Biliverse: Enhanced | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/biliverse-enhanced.plugin` | B 站增强与 UI 自定义，已锁定 PreferencePanes 资源 |
| BiliBili: ADBlock | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/bilibili-adblock.plugin` | B 站去广告；空降助手会向 `bsbsb.top` 发起 GET 查询（可按需关闭） |
| DualSubs: YouTube | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/dualsubs-youtube.plugin` | YouTube 双语字幕，已锁定 Universal 与 PreferencePanes 资源 |
| 网络信息 𝕏 | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/net-lsp-x.plugin` | IP / ASN / 入口落地检测，切网时触发公开 IP 查询 |
| VVebo Loon 专用 | `low` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/vvebo.plugin` | 修复 VVebo 时间线与粉丝列表（零外部请求） |
| Sub-Store | `medium` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/sub-store.plugin` | 官方上游 `sub-store-org/Sub-Store`，已收紧 CORS 白名单，管理订阅与可选 Gist 同步 |
| Script Hub | `medium` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/script-hub.plugin` | 官方上游 `Script-Hub-Org/Script-Hub`；含 `CORS *` 及预处理参数 `eval()`，**建议按需开启、用完关闭** |
| BoxJs | `high` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/boxjs.plugin` | `CORS *` + 无鉴权 `/api/runScript` (`eval`)，**平时关闭，改配置时再开** |
| XiaoMao 逆向分析工具链 | `high` | `https://raw.githubusercontent.com/fgh1024/loon-plugins/main/plugins/xiaomao-reverse-tools.plugin` | 注入 `MITM hostname = *` 抓全量 body，**平时关闭，逆向时再开** |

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

## 后续导入本地 / `kelee.one` 插件

对于开启 Cloudflare 防护、无法自动拉取的 `.lpx` 插件，可从手机 Loon 导出或复制内容放到 `local/<plugin-id>.plugin`，然后在 `upstream.json` 中登记：

```json
{
  "id": "example-plugin",
  "name": "Example Plugin",
  "category": "utility",
  "risk_level": "low",
  "enabled": true,
  "source_type": "local",
  "local_path": "local/example-plugin.plugin",
  "notes": "Imported manually from Loon"
}
```

再执行 `python3 tools/sync_upstream.py apply`，脚本会自动抓取引用的外部 JS 并完成改写与审计。
