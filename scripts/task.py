#!/usr/bin/env python3
"""Offline, bounded task-card routing. No network or installation."""
import argparse
import json
import re
from pathlib import Path
from search import catalog

ROOT = Path(__file__).resolve().parents[1]

def norm(s):
    return re.sub(r"\s+", "", s.casefold())

def matched(key, task):
    # Short Latin aliases are whole terms; Chinese and mixed phrases ignore whitespace.
    if re.fullmatch(r"[a-zA-Z0-9. -]+", key):
        phrase = r"\s*".join(re.escape(w) for w in key.casefold().split())
        return bool(re.search(r"(?<![a-z0-9])" + phrase + r"(?![a-z0-9])", task.casefold()))
    return norm(key) in norm(task)

def choose(cards, task, domain=None):
    ranked = []
    for order, c in enumerate(cards):
        if domain and c["domain"] != domain:
            continue
        hits = [norm(k) for k in c["keys"] if norm(k) and matched(k, task)]
        if hits:
            score = 10 * max(map(len, hits)) + len(hits) + (30 if c["id"] != c["domain"] else 0)
            ranked.append((-score, order, c))
    if ranked:
        return min(ranked, key=lambda x: (x[0], x[1]))[2]
    return next((c for c in cards if c["id"] == domain), None)

def packet(c, items, level=1):
    lines = [c["id"], "设计：" + c["design"], "验收：" + c["verify"]]
    for k in ("primary", "alternative") if level >= 2 else ("primary",):
        rid = c.get(k)
        if not rid or rid not in items:
            continue
        x = items[rid]
        if x.get("rating", {}).get("tier") == "D":
            continue
        lines.append(("候选（仅按需）：" if k == "primary" else "备选（非同时加载）：") + rid)
    if level >= 2:
        lines.append("深化：" + c["detail"])
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("task", nargs="?", default="")
    p.add_argument("--domain", help="Explicit domain ID overrides auto routing")
    p.add_argument("--level", type=int, choices=[0, 1, 2, 3], default=1)
    p.add_argument("--check", action="store_true")
    a = p.parse_args()
    if a.level == 0 and not a.check:
        print("沿用现有规范，只验证改动；不加载资源。")
        return
    data = json.loads((ROOT / "packets" / "cards.json").read_text(encoding="utf-8"))
    cards = data["cards"]
    items, groups = catalog()
    domains = {g["id"] for g in groups}
    if a.domain and a.domain not in domains:
        p.error("Unknown domain; use search.py --domains")
    if a.check:
        assert len({c["id"] for c in cards}) == len(cards)
        assert domains == {c["id"] for c in cards if c["id"] == c["domain"]}
        for c in cards:
            assert c["domain"] in domains
            assert all(r in items for r in (c["primary"], c.get("alternative")) if r)
            assert (ROOT / c["detail"]).is_file(), c["detail"]
            assert len(packet(c, items, 1)) <= 240, c["id"]
            md = (ROOT / "packets" / (c["domain"] + ".md")).read_text(encoding="utf-8")
            assert "## " + c["id"] + "\n" in md
        for task, want in data["cases"]:
            c = choose(cards, task)
            assert (c and c["id"]) == want, (task, want, c and c["id"])
        assert choose(cards, "zzzz-no-known-task") is None
        assert choose(cards, "游戏配乐", "audio")["domain"] == "audio"
        print("OK: %d cards, %d routing cases; L1 <= 240 characters" % (len(cards), len(data["cases"])))
        return
    c = choose(cards, a.task, a.domain)
    if c is None:
        print("未识别任务；指定 --domain 或用 search.py --task DOMAIN --query 关键词 --limit 1。")
        return
    print(packet(c, items, a.level))
    if a.level == 3:
        print("仅针对未解决的视觉或技术缺口补查案例及完整报告。")

if __name__ == "__main__":
    main()
