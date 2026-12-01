#!/usr/bin/env python3
"""Offline, bounded task-card routing; no network or installation."""
import argparse
import json
import re
from pathlib import Path
from search import catalog

ROOT = Path(__file__).resolve().parents[1]

def norm(s):
    return re.sub(r"\s+", "", s.casefold())

def matched(key, task):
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

def route(data, task, domain=None):
    cards = data["cards"]
    # Only explicit output + context pairs add a second card.
    # Explicit --domain is an override and suppresses compound matching.
    if domain is None:
        for pair in data.get("composites", []):
            if any(matched(k, task) for k in pair["output"]) and any(matched(k, task) for k in pair["context"]):
                primary = choose(cards, task, pair["primary"])
                context = choose(cards, task, pair["secondary"])
                # Reuse context ID, but apply deliverable-specific visual constraints only.
                return [primary, dict(context, design=pair["context_do"], anti=pair["context_anti"])]
    c = choose(cards, task, domain)
    return [c] if c else []

def allowed(items, rid):
    return rid in items and items[rid].get("rating", {}).get("tier") != "D"

def packet(c, items, level=1, secondary=False):
    if secondary:
        # Context is a visual constraint, not another production pipeline.
        return "\n".join([c["id"] + "（补充）", "DO：" + c["design"], "DON'T：" + c["anti"]])
    lines = [c["id"], "DO：" + c["design"], "DON'T：" + c["anti"], "硬检：" + c["hard"], "自检：" + c["soft"]]
    rid = c.get("primary")
    if rid and allowed(items, rid):
        lines.append("TOOL：" + c["trigger"] + " -> " + rid)
    if level >= 2:
        alt = c.get("alternative")
        if alt and allowed(items, alt):
            lines.append("备选（非同时加载）：" + alt)
        lines.append("深化：" + c["detail"])
    return "\n".join(lines)

def render_domain(cards, domain, items):
    sections = ["# " + domain + " · 任务知识包",
                "只读最相关一节；DON'T 为默认审美约束，明确风格可覆盖，安全/可用性不可覆盖。工具仅缺口触发。"]
    for c in cards:
        if c["domain"] == domain:
            sections.append("## " + c["id"] + "\n关键词：" + "、".join(c["keys"][:5]) + "\n" +
                            "\n".join(packet(c, items, 2).splitlines()[1:]))
    return "\n\n".join(sections) + "\n"

def check_routes(data):
    # Original fixtures test primary card only, preserving v0.7 semantics.
    for task, want in data["cases"]:
        c = choose(data["cards"], task)
        assert (c and c["id"]) == want, (task, want, c and c["id"])
    assert route(data, "zzzz-no-known-task") == []
    assert [c["domain"] for c in route(data, "游戏配乐", "audio")] == ["audio"]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("task", nargs="?", default="")
    p.add_argument("--domain", help="Explicit domain ID; single-card override")
    p.add_argument("--level", type=int, choices=[0, 1, 2, 3], default=1)
    p.add_argument("--check", action="store_true")
    a = p.parse_args()
    if a.level == 0 and not a.check:
        print("沿用现有规范，只验收改动；不加载资源。")
        return
    data = json.loads((ROOT / "packets" / "cards.json").read_text(encoding="utf-8"))
    items, groups = catalog()
    domains = {g["id"] for g in groups}
    if a.domain and a.domain not in domains:
        p.error("Unknown domain; use search.py --domains")
    if a.check:
        check_routes(data)
        for c in data["cards"]:
            assert len(packet(c, items, 1)) <= 240, c["id"]
        print("OK: %d routing fixtures; L1 primary <=240 characters" % len(data["cases"]))
        return
    selected = route(data, a.task, a.domain)
    if not selected:
        print("未识别任务；指定 --domain 或用 search.py --task DOMAIN --query 关键词 --limit 1。")
        return
    print("\n\n".join(packet(c, items, a.level, i > 0) for i, c in enumerate(selected)))
    if a.level == 3:
        print("仅针对未解决的视觉或技术缺口补查案例及完整报告。")

if __name__ == "__main__":
    main()
