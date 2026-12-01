#!/usr/bin/env python3
"""Fetch a selected skill into a local cache without executing it."""
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import tempfile
import urllib.request
import urllib.parse

ROOT = Path(__file__).resolve().parents[1]
CACHE = Path(os.environ.get("DESIGN_DIRECTOR_CACHE", str(Path.home() / ".cache" / "design-director")))
LIMIT = 20 * 1024 * 1024

def get(url, limit=LIMIT):
    req = urllib.request.Request(url, headers={"User-Agent": "Design-Director/0.1", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as res:
        data = res.read(limit + 1)
    if len(data) > limit:
        raise ValueError("Download exceeds size limit")
    return data

def api(repo, endpoint):
    return json.loads(get("https://api.github.com/repos/" + repo + "/" + endpoint))

def safe_path(path):
    p = PurePosixPath(path)
    if p.is_absolute() or not p.parts or any(x in ("..", ".") for x in p.parts) or "\\" in path or ":" in path:
        raise ValueError("Unsafe path: " + path)
    return p

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("list")
    fetch = sub.add_parser("get")
    fetch.add_argument("id")
    fetch.add_argument("--refresh", action="store_true")
    args = parser.parse_args()
    resources = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))["resources"]
    if args.action == "list":
        for item in resources:
            print(item["id"], item["type"], item["trigger"], sep=" | ")
        return
    item = next((r for r in resources if r["id"] == args.id and r["type"] == "skill"), None)
    if not item:
        parser.error("Unknown downloadable skill ID; use scripts/search.py --show ID to inspect its entry")
    if not item.get("path") or not item.get("repository"):
        parser.error("No confirmed GitHub subdirectory configured; inspect entry_file, skill_url or upstream documentation instead")
    if not re.fullmatch(r"[a-z0-9-]+", item["id"]) or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", item["repository"]):
        raise ValueError("Invalid registry entry")
    target = CACHE / item["id"]
    marker = target / ".source.json"
    if not args.refresh and marker.is_file() and (target / "SKILL.md").is_file():
        saved = json.loads(marker.read_text(encoding="utf-8"))
        if all(saved.get(k) == item.get(k) for k in ("repository", "ref", "path")):
            print(target / "SKILL.md")
            return
    repo = item["repository"]
    ref = item.get("ref") or api(repo, "")["default_branch"]
    sha = api(repo, "commits/" + urllib.parse.quote(ref, safe=""))["sha"]
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Invalid commit SHA")
    tree = api(repo, "git/trees/" + sha + "?recursive=1")
    if tree.get("truncated"):
        raise RuntimeError("Repository tree truncated; inspect source manually")
    prefix = str(safe_path(item["path"])).rstrip("/") + "/"
    files = [f for f in tree["tree"] if f["path"].startswith(prefix) and f["type"] == "blob" and f.get("mode") in ("100644", "100755")]
    if not any(f["path"] == prefix + "SKILL.md" for f in files):
        raise RuntimeError("Configured SKILL.md not found. Inspect the upstream repository and correct registry.json; do not guess.")
    if len(files) > 300 or sum(f.get("size", LIMIT) for f in files) > LIMIT:
        raise RuntimeError("Skill exceeds cache budget; read required files manually")
    CACHE.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=CACHE) as tmp:
        staging = Path(tmp) / "skill"
        staging.mkdir()
        total = 0
        for f in files:
            rel = safe_path(f["path"][len(prefix):])
            out = staging.joinpath(*rel.parts)
            out.parent.mkdir(parents=True, exist_ok=True)
            url = "https://raw.githubusercontent.com/" + repo + "/" + sha + "/" + urllib.parse.quote(f["path"], safe="/")
            data = get(url, LIMIT - total)
            total += len(data)
            out.write_bytes(data)
        (staging / ".source.json").write_text(json.dumps({"repository": repo, "path": item["path"], "ref": item.get("ref"), "commit": sha}, indent=2), encoding="utf-8")
        backup = Path(tmp) / "backup"
        if target.exists():
            target.rename(backup)
        try:
            staging.rename(target)
        except Exception:
            if backup.exists():
                backup.rename(target)
            raise
    print(target / "SKILL.md")

if __name__ == "__main__":
    main()
