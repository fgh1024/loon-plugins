#!/usr/bin/env python3
"""Sync and vendor Loon plugins and all referenced scripts/assets.

Usage:
  python3 tools/sync_upstream.py check [--plugin <id>]
  python3 tools/sync_upstream.py apply [--plugin <id>]
"""

from __future__ import annotations

import argparse
import datetime as dt
import difflib
import hashlib
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM_FILE = ROOT / "upstream.json"
STAGING_DIR = ROOT / ".staging"
LOCAL_DIR = ROOT / "local"
PLUGINS_DIR = ROOT / "plugins"
ASSETS_DIR = ROOT / "assets"
LOCK_FILE = ROOT / "lock.json"

OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))

# Regexes matching Loon plugin executable / mock asset references.
SCRIPT_PATH_RE = re.compile(r"(script-path\s*=\s*)(https?://[^\s,]+)")
SCRIPT_FUNC_RE = re.compile(r'(script\(\s*")(https?://[^"]+)(")')
MOCK_FILE_RE = re.compile(r'(mock_file\(\s*"[^"]*"\s*,\s*")(https?://[^"]+)(")')


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fetch_url(url: str, retries: int = 3, timeout: int = 30) -> bytes:
    last_err: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Loon/3.5.5"})
            with OPENER.open(req, timeout=timeout) as resp:
                return resp.read()
        except Exception as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(1.5 * attempt)
    raise RuntimeError(f"Failed to fetch {url} after {retries} attempts: {last_err}")


def safe_filename(url: str, used: dict[str, str]) -> str:
    parsed = urllib.parse.urlparse(url)
    base = posixpath.basename(parsed.path) or "asset"
    base = re.sub(r"[^A-Za-z0-9._-]+", "_", base).strip("._") or "asset"
    if base in used and used[base] != url:
        stem, dot, ext = base.rpartition(".")
        short = sha256_bytes(url.encode("utf-8"))[:8]
        if dot and stem:
            base = f"{stem}_{short}.{ext}"
        else:
            base = f"{base}_{short}"
    used[base] = url
    return base


def extract_refs(text: str) -> list[str]:
    refs: set[str] = set()
    for regex in (SCRIPT_PATH_RE, SCRIPT_FUNC_RE, MOCK_FILE_RE):
        for m in regex.finditer(text):
            refs.add(m.group(2))
    return sorted(refs)


def rewrite_manifest(
    text: str,
    url_map: dict[str, str],
    warning_comment: str | None = None,
) -> str:
    # Normalize CRLF to LF while preserving trailing newline semantics.
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")

    def repl(m: re.Match[str]) -> str:
        prefix = m.group(1)
        orig_url = m.group(2)
        suffix = m.group(3) if m.lastindex and m.lastindex >= 3 else ""
        return f"{prefix}{url_map.get(orig_url, orig_url)}{suffix}"

    rewritten = SCRIPT_PATH_RE.sub(repl, normalized)
    rewritten = SCRIPT_FUNC_RE.sub(repl, rewritten)
    rewritten = MOCK_FILE_RE.sub(repl, rewritten)

    if warning_comment:
        header = f"# {warning_comment.strip()}\n"
        if not rewritten.startswith(header):
            rewritten = header + rewritten

    if not rewritten.endswith("\n"):
        rewritten += "\n"
    return rewritten


def load_config() -> dict:
    return json.loads(UPSTREAM_FILE.read_text(encoding="utf-8"))


def stage_plugins(cfg: dict, only_plugin: str | None = None) -> dict:
    raw_base = cfg["raw_base"].rstrip("/")
    plugins = [p for p in cfg["plugins"] if p.get("enabled", True)]
    if only_plugin:
        plugins = [p for p in plugins if p["id"] == only_plugin]
        if not plugins:
            raise SystemExit(f"Plugin id not found or disabled in upstream.json: {only_plugin}")

    if STAGING_DIR.exists():
        shutil.rmtree(STAGING_DIR)
    (STAGING_DIR / "plugins").mkdir(parents=True, exist_ok=True)
    (STAGING_DIR / "assets").mkdir(parents=True, exist_ok=True)

    lock_entries: dict[str, dict] = {}
    if only_plugin and LOCK_FILE.exists():
        try:
            old_lock = json.loads(LOCK_FILE.read_text(encoding="utf-8"))
            lock_entries = dict(old_lock.get("plugins", {}))
        except Exception:
            lock_entries = {}

    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()

    for p in plugins:
        pid = p["id"]
        src_type = p.get("source_type", "remote")
        upstream_url = p.get("upstream_url", "")
        print(f"[sync] {pid} ({src_type}) ...", flush=True)

        if src_type == "local":
            local_rel = p.get("local_path", f"local/{pid}.plugin")
            local_file = ROOT / local_rel
            if not local_file.exists():
                raise FileNotFoundError(f"Local plugin source missing: {local_file}")
            raw_manifest = local_file.read_bytes()
            upstream_ref = local_rel
        else:
            raw_manifest = fetch_url(upstream_url)
            upstream_ref = upstream_url

        manifest_text = raw_manifest.decode("utf-8", errors="replace")
        refs = extract_refs(manifest_text)

        used_names: dict[str, str] = {}
        url_map: dict[str, str] = {}
        assets_meta: list[dict] = []
        p_asset_dir = STAGING_DIR / "assets" / pid
        if refs:
            p_asset_dir.mkdir(parents=True, exist_ok=True)

        for ref_url in refs:
            fname = safe_filename(ref_url, used_names)
            data = fetch_url(ref_url)
            out_path = p_asset_dir / fname
            out_path.write_bytes(data)
            target_url = f"{raw_base}/assets/{pid}/{fname}"
            url_map[ref_url] = target_url
            assets_meta.append(
                {
                    "filename": fname,
                    "upstream_url": ref_url,
                    "self_hosted_url": target_url,
                    "sha256": sha256_bytes(data),
                    "size": len(data),
                }
            )
            print(f"       asset: {fname} ({len(data)} B)", flush=True)

        rewritten = rewrite_manifest(
            manifest_text,
            url_map,
            warning_comment=p.get("warning_comment"),
        )
        rewritten_bytes = rewritten.encode("utf-8")
        out_manifest = STAGING_DIR / "plugins" / f"{pid}.plugin"
        out_manifest.write_bytes(rewritten_bytes)

        lock_entries[pid] = {
            "id": pid,
            "name": p.get("name", pid),
            "category": p.get("category", "other"),
            "risk_level": p.get("risk_level", "unknown"),
            "source_type": src_type,
            "upstream_url": upstream_ref,
            "upstream_sha256": sha256_bytes(raw_manifest),
            "upstream_size": len(raw_manifest),
            "plugin_file": f"plugins/{pid}.plugin",
            "self_hosted_url": f"{raw_base}/plugins/{pid}.plugin",
            "plugin_sha256": sha256_bytes(rewritten_bytes),
            "plugin_size": len(rewritten_bytes),
            "synced_at": now,
            "assets": assets_meta,
        }

    lock_doc = {
        "repo": cfg["repo"],
        "branch": cfg["branch"],
        "updated_at": now,
        "plugins": dict(sorted(lock_entries.items())),
    }
    (STAGING_DIR / "lock.json").write_text(
        json.dumps(lock_doc, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return lock_doc


def diff_staging(only_plugin: str | None = None) -> int:
    changed = 0
    staged_lock = json.loads((STAGING_DIR / "lock.json").read_text(encoding="utf-8"))
    pids = [only_plugin] if only_plugin else sorted(staged_lock["plugins"].keys())

    print("\n=== DIFF SUMMARY (committed vs .staging) ===")
    for pid in pids:
        if pid is None:
            continue
        sp = STAGING_DIR / "plugins" / f"{pid}.plugin"
        cp = PLUGINS_DIR / f"{pid}.plugin"
        if sp.exists():
            if not cp.exists():
                print(f"[NEW] plugins/{pid}.plugin")
                changed += 1
            elif sp.read_bytes() != cp.read_bytes():
                print(f"[MOD] plugins/{pid}.plugin")
                diff = list(
                    difflib.unified_diff(
                        cp.read_text(encoding="utf-8", errors="replace").splitlines(),
                        sp.read_text(encoding="utf-8", errors="replace").splitlines(),
                        fromfile=f"a/plugins/{pid}.plugin",
                        tofile=f"b/plugins/{pid}.plugin",
                        lineterm="",
                    )
                )
                for line in diff[:80]:
                    print("  " + line)
                if len(diff) > 80:
                    print(f"  ... ({len(diff) - 80} more diff lines)")
                changed += 1

        sa_dir = STAGING_DIR / "assets" / pid
        ca_dir = ASSETS_DIR / pid
        s_files = {p.name: p for p in sa_dir.iterdir() if p.is_file()} if sa_dir.exists() else {}
        c_files = {p.name: p for p in ca_dir.iterdir() if p.is_file()} if ca_dir.exists() else {}

        for name in sorted(set(s_files) | set(c_files)):
            if name not in c_files:
                print(f"[NEW] assets/{pid}/{name} ({s_files[name].stat().st_size} B)")
                changed += 1
            elif name not in s_files:
                print(f"[DEL] assets/{pid}/{name}")
                changed += 1
            else:
                sb = s_files[name].read_bytes()
                cb = c_files[name].read_bytes()
                if sb != cb:
                    print(
                        f"[MOD] assets/{pid}/{name} "
                        f"({len(cb)}B -> {len(sb)}B, "
                        f"sha256 {sha256_bytes(cb)[:12]} -> {sha256_bytes(sb)[:12]})"
                    )
                    changed += 1

    if changed == 0:
        print("No changes detected against committed files (0 diffs).")
    else:
        print(f"\nTotal changed files: {changed}")
    return changed


def promote_staging(only_plugin: str | None = None) -> None:
    PLUGINS_DIR.mkdir(parents=True, exist_ok=True)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    staged_plugins = sorted((STAGING_DIR / "plugins").glob("*.plugin"))
    if only_plugin:
        staged_plugins = [p for p in staged_plugins if p.stem == only_plugin]

    for sp in staged_plugins:
        pid = sp.stem
        shutil.copy2(sp, PLUGINS_DIR / sp.name)
        src_assets = STAGING_DIR / "assets" / pid
        dst_assets = ASSETS_DIR / pid
        if dst_assets.exists():
            shutil.rmtree(dst_assets)
        if src_assets.exists():
            shutil.copytree(src_assets, dst_assets)

    shutil.copy2(STAGING_DIR / "lock.json", LOCK_FILE)
    print(f"[apply] Promoted {len(staged_plugins)} plugin(s) into plugins/ and assets/.")


def run_audit(root_dir: Path, strict: bool = False) -> int:
    cmd = [sys.executable, str(ROOT / "tools" / "audit_plugins.py"), "--root", str(root_dir)]
    if strict:
        cmd.append("--strict")
    return subprocess.call(cmd)


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync and vendor Loon plugins from upstream.")
    parser.add_argument("action", choices=("check", "apply"))
    parser.add_argument("--plugin", help="Only process a single plugin id.")
    args = parser.parse_args()

    cfg = load_config()
    if args.action == "check":
        stage_plugins(cfg, only_plugin=args.plugin)
        diff_staging(only_plugin=args.plugin)
        print("\n=== SECURITY AUDIT (STAGING) ===")
        rc = run_audit(STAGING_DIR, strict=True)
        print("\nStaged files kept at .staging/ (gitignored). Run 'python3 tools/sync_upstream.py apply' after reviewing.")
        return rc

    # action == apply
    if not (STAGING_DIR / "lock.json").exists() or args.plugin:
        stage_plugins(cfg, only_plugin=args.plugin)
    promote_staging(only_plugin=args.plugin)
    shutil.rmtree(STAGING_DIR, ignore_errors=True)
    print("\n=== SECURITY AUDIT (REPO) ===")
    return run_audit(ROOT, strict=True)


if __name__ == "__main__":
    raise SystemExit(main())
