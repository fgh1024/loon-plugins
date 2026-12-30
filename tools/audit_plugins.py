#!/usr/bin/env python3
"""Static security auditor for self-hosted Loon plugins and vendored assets."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
UPSTREAM_FILE = REPO_ROOT / "upstream.json"
REPORT_FILE = REPO_ROOT / "reports" / "audit-report.md"

SCRIPT_PATH_RE = re.compile(r"script-path\s*=\s*(https?://[^\s,]+)")
SCRIPT_FUNC_RE = re.compile(r'script\(\s*"(https?://[^"]+)"')
MOCK_FILE_RE = re.compile(r'mock_file\(\s*"[^"]*"\s*,\s*"(https?://[^"]+)"')

NET_RE = re.compile(r"\$httpClient|\$task\.fetch|\bfetch\s*\(|XMLHttpRequest|WebSocket|sendBeacon")
EXEC_RE = re.compile(r"\beval\s*\(|new\s+Function\b")
STORE_RE = re.compile(r"\$persistentStore|\$prefs")
CORS_STAR_RE = re.compile(r"Access-Control-Allow-Origin['\"]?\s*[:=]\s*['\"]?\*")
DOMAIN_RE = re.compile(r"https?://([A-Za-z0-9.-]+)")

# Secret leak patterns for public repository safety checks.
SECRET_PATTERNS = [
    ("GitHub classic PAT", re.compile(r"\bghp_[A-Za-z0-9]{20,}\b")),
    ("GitHub OAuth token", re.compile(r"\bgho_[A-Za-z0-9]{20,}\b")),
    ("GitHub fine-grained PAT", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("OpenAI-style key", re.compile(r"\bsk-[A-Za-z0-9]{24,}\b")),
    ("Private key block", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("Bearer hex token", re.compile(r"Bearer\s+[0-9a-fA-F]{32,}")),
]

TEXT_EXTS = {".js", ".mjs", ".cjs", ".html", ".htm", ".json", ".css", ".plugin", ".lpx", ".txt", ".md"}


def find_invisible_chars(text: str) -> list[str]:
    bad: set[str] = set()
    for ch in text:
        code = ord(ch)
        if (code < 32 and ch not in "\r\n\t") or (0x200B <= code <= 0x200F) or (0x202A <= code <= 0x202E) or code == 0xFEFF:
            bad.add(f"U+{code:04X}")
    return sorted(bad)


def extract_mitm_hosts(manifest: str) -> list[str]:
    hosts: list[str] = []
    in_mitm = False
    for raw in manifest.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            in_mitm = line.lower() == "[mitm]"
            continue
        if in_mitm and line.lower().startswith("hostname"):
            _, _, rhs = line.partition("=")
            rhs = rhs.replace("%APPEND%", "").replace("%INSERT%", "")
            for part in rhs.split(","):
                h = part.strip()
                if h:
                    hosts.append(h)
    return hosts


def extract_exec_refs(manifest: str) -> list[str]:
    refs: list[str] = []
    for regex in (SCRIPT_PATH_RE, SCRIPT_FUNC_RE, MOCK_FILE_RE):
        refs.extend(regex.findall(manifest))
    return refs


def scan_secrets(scan_root: Path) -> list[str]:
    findings: list[str] = []
    for path in sorted(scan_root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in {".git", ".staging", "__pycache__"} for part in path.parts):
            continue
        if path.suffix.lower() not in TEXT_EXTS and path.name != ".gitignore":
            continue
        # Skip scanning audit_plugins.py itself (contains pattern descriptions).
        if path.resolve() == Path(__file__).resolve():
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        for label, pat in SECRET_PATTERNS:
            for m in pat.finditer(text):
                rel = path.relative_to(scan_root)
                sample = m.group(0)[:12] + "..."
                findings.append(f"{rel}: {label} ({sample})")
    return findings


def audit(scan_root: Path, strict: bool = False) -> tuple[list[dict], list[str], list[str]]:
    cfg = json.loads(UPSTREAM_FILE.read_text(encoding="utf-8"))
    raw_base = cfg["raw_base"].rstrip("/")
    allowed_prefix = f"{raw_base}/assets/"
    cfg_map = {p["id"]: p for p in cfg.get("plugins", [])}

    plugins_dir = scan_root / "plugins"
    assets_dir = scan_root / "assets"

    plugin_results: list[dict] = []
    unrewritten_errors: list[str] = []

    for pfile in sorted(plugins_dir.glob("*.plugin")):
        pid = pfile.stem
        meta = cfg_map.get(pid, {})
        manifest = pfile.read_text(encoding="utf-8", errors="replace")

        mitm_hosts = extract_mitm_hosts(manifest)
        wildcard_mitm = any(h == "*" for h in mitm_hosts)

        refs = extract_exec_refs(manifest)
        bad_refs = [u for u in refs if not u.startswith(allowed_prefix)]
        for u in bad_refs:
            unrewritten_errors.append(f"{pid}: unrewritten URL -> {u}")

        p_assets_dir = assets_dir / pid
        asset_files = sorted(p for p in p_assets_dir.iterdir() if p.is_file()) if p_assets_dir.exists() else []

        net_calls = 0
        exec_calls = 0
        store_calls = 0
        cors_star = False
        invisible_chars: set[str] = set()
        domains: set[str] = set()
        total_bytes = 0
        per_asset: list[dict] = []

        for af in asset_files:
            raw = af.read_bytes()
            total_bytes += len(raw)
            text = raw.decode("utf-8", errors="replace")
            a_net = len(NET_RE.findall(text))
            a_exec = len(EXEC_RE.findall(text))
            a_store = len(STORE_RE.findall(text))
            a_cors = bool(CORS_STAR_RE.search(text))
            a_inv = find_invisible_chars(text)
            a_domains = sorted(set(DOMAIN_RE.findall(text)))

            net_calls += a_net
            exec_calls += a_exec
            store_calls += a_store
            cors_star = cors_star or a_cors
            invisible_chars.update(a_inv)
            domains.update(a_domains)

            per_asset.append(
                {
                    "name": af.name,
                    "size": len(raw),
                    "net": a_net,
                    "exec": a_exec,
                    "store": a_store,
                    "cors_star": a_cors,
                    "domains": a_domains,
                }
            )

        flags: list[str] = []
        if wildcard_mitm:
            flags.append("HIGH: MITM `*` wildcard")
        if cors_star and (exec_calls > 0 or store_calls > 0):
            flags.append("HIGH: `Access-Control-Allow-Origin: *` + eval/storage")
        elif cors_star:
            flags.append("MED: `Access-Control-Allow-Origin: *`")
        if exec_calls > 0:
            flags.append(f"WARN: dynamic exec ({exec_calls} match(es))")
        if bad_refs:
            flags.append(f"FAIL: {len(bad_refs)} unrewritten upstream ref(s)")
        if invisible_chars:
            flags.append(f"WARN: invisible chars ({', '.join(sorted(invisible_chars))})")

        plugin_results.append(
            {
                "id": pid,
                "name": meta.get("name", pid),
                "risk_level": meta.get("risk_level", "unknown"),
                "mitm_hosts": mitm_hosts,
                "refs_count": len(refs),
                "bad_refs": bad_refs,
                "assets_count": len(asset_files),
                "total_bytes": total_bytes,
                "net_calls": net_calls,
                "exec_calls": exec_calls,
                "store_calls": store_calls,
                "cors_star": cors_star,
                "invisible_chars": sorted(invisible_chars),
                "domains": sorted(domains),
                "flags": flags,
                "notes": meta.get("notes", ""),
                "per_asset": per_asset,
            }
        )

    secret_findings = scan_secrets(scan_root)
    return plugin_results, unrewritten_errors, secret_findings


def render_markdown(results: list[dict], unrewritten: list[str], secrets: list[str]) -> str:
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()
    lines = [
        "# Loon Plugins Security Audit Report",
        "",
        f"- **Generated at (UTC):** `{now}`",
        f"- **Plugins audited:** {len(results)}",
        f"- **Unrewritten upstream script/mock URLs:** {len(unrewritten)}",
        f"- **Potential secret leaks:** {len(secrets)}",
        "",
        "## Summary",
        "",
        "| Plugin ID | Risk | Assets | Size | Net Matches | Dynamic Exec | Storage | CORS `*` | MITM Hosts | Flags |",
        "| :--- | :--- | ---: | ---: | ---: | ---: | ---: | :---: | :--- | :--- |",
    ]
    for r in results:
        mitm_disp = ", ".join(f"`{h}`" for h in r["mitm_hosts"][:4])
        if len(r["mitm_hosts"]) > 4:
            mitm_disp += f" (+{len(r['mitm_hosts']) - 4})"
        if not mitm_disp:
            mitm_disp = "-"
        flags_disp = "; ".join(r["flags"]) if r["flags"] else "OK"
        cors_disp = "YES" if r["cors_star"] else "no"
        lines.append(
            f"| `{r['id']}` | `{r['risk_level']}` | {r['assets_count']} | {r['total_bytes']:,} B "
            f"| {r['net_calls']} | {r['exec_calls']} | {r['store_calls']} | {cors_disp} "
            f"| {mitm_disp} | {flags_disp} |"
        )

    lines.extend(["", "## Per-Plugin Details", ""])
    for r in results:
        lines.append(f"### `{r['id']}` — {r['name']}")
        lines.append(f"- **Risk level:** `{r['risk_level']}`")
        if r["notes"]:
            lines.append(f"- **Notes:** {r['notes']}")
        lines.append(f"- **MITM hosts ({len(r['mitm_hosts'])}):** {', '.join(f'`{h}`' for h in r['mitm_hosts']) or 'none'}")
        lines.append(f"- **Referenced script/mock URLs:** {r['refs_count']} (unrewritten: {len(r['bad_refs'])})")
        lines.append(f"- **Distinct URL domains in assets ({len(r['domains'])}):** {', '.join(f'`{d}`' for d in r['domains'][:25]) or 'none'}"
                     + (f" (+{len(r['domains']) - 25} more)" if len(r["domains"]) > 25 else ""))
        if r["flags"]:
            lines.append(f"- **Flags:** {', '.join(r['flags'])}")
        if r["per_asset"]:
            lines.append("")
            lines.append("| Asset | Size | Net | Exec | Store | CORS `*` |")
            lines.append("| :--- | ---: | ---: | ---: | ---: | :---: |")
            for a in r["per_asset"]:
                lines.append(
                    f"| `{a['name']}` | {a['size']:,} B | {a['net']} | {a['exec']} | {a['store']} | {'YES' if a['cors_star'] else 'no'} |"
                )
        lines.append("")

    if unrewritten:
        lines.extend(["## Unrewritten Upstream URLs (FAIL)", ""])
        for err in unrewritten:
            lines.append(f"- {err}")
        lines.append("")

    if secrets:
        lines.extend(["## Potential Secret Leaks (FAIL)", ""])
        for sec in secrets:
            lines.append(f"- {sec}")
        lines.append("")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Static security scanner for Loon plugins.")
    parser.add_argument("--root", default=str(REPO_ROOT), help="Directory containing plugins/ and assets/.")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on unrewritten URLs or secret leaks.")
    args = parser.parse_args()

    scan_root = Path(args.root).resolve()
    results, unrewritten, secrets = audit(scan_root, strict=args.strict)
    report = render_markdown(results, unrewritten, secrets)

    if scan_root == REPO_ROOT:
        REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
        REPORT_FILE.write_text(report + "\n", encoding="utf-8")

    print(f"Audited {len(results)} plugins under {scan_root}")
    for r in results:
        flag_str = f" | FLAGS: {'; '.join(r['flags'])}" if r["flags"] else ""
        print(
            f"  - {r['id']} [{r['risk_level']}]: assets={r['assets_count']}, "
            f"net={r['net_calls']}, exec={r['exec_calls']}, store={r['store_calls']}, "
            f"cors*={r['cors_star']}, bad_refs={len(r['bad_refs'])}{flag_str}"
        )

    if unrewritten:
        print("\nERROR: Unrewritten upstream URLs detected:", file=sys.stderr)
        for err in unrewritten:
            print(f"  - {err}", file=sys.stderr)

    if secrets:
        print("\nERROR: Potential secret leaks detected:", file=sys.stderr)
        for sec in secrets:
            print(f"  - {sec}", file=sys.stderr)

    if args.strict and (unrewritten or secrets):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
