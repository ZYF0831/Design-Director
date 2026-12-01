#!/usr/bin/env python3
"""Local progressive resource lookup; standard library only, no network."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TIER = {"S": 0, "A": 1, "B": 2, "D": 3}
EVIDENCE = {"E0": 0, "E1": 1, "E2": 2, "E3": 3}

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def catalog():
    data = load(ROOT / "registry.json")
    items = {x["id"]: x for x in data["resources"]}
    for x in data.get("recent_design", {}).get("skills", []):
        old = items.get(x["id"], {})
        items[x["id"]] = {**x, **old, "type": old.get("type", "catalog")}
    for x in data.get("inspiration", []):
        if x["id"] not in items:
            items[x["id"]] = {**x, "type": "inspiration", "stage": "research",
                "rating": {"tier": "S", "status": "provisional", "evidence_level": "E0",
                           "quality_score": None, "verification": "not_tested"},
                "conditions": "公开案例按任务选读；不等于内置或永久学习。"}
    return items, load(ROOT / "routing.json")["domains"]

def compact(x):
    use = x.get("trigger", "用途待确认")
    rating = x.get("rating", {})
    out = {"id": x["id"], "tier": rating.get("tier", "B"),
           "evidence": rating.get("evidence_level", "E0"), "type": x["type"],
           "stage": x.get("stage", "research"), "use": use[:120] + ("…" if len(use)>120 else ""),
           "url": x.get("url")}
    for key in ("alias_of", "exclusive_group"):
        if x.get(key):
            out[key] = x[key]
    if x.get("path"):
        out.update(entry=x["path"] + "/SKILL.md", ref=x.get("ref", "main"))
    elif x.get("entry_file"):
        out.update(entry=x["entry_file"], ref=x.get("ref", "main"))
    elif x.get("skill_url"):
        out["entry"] = x["skill_url"]
    return out

def category(g, items):
    return {"domain": g["id"], "label": g["label"],
            "resources": [compact(items[i]) for i in g["resources"]]}

def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"

def validate(items, groups):
    names = [g["id"] for g in groups]
    if len(set(names)) != len(names):
        raise ValueError("Duplicate domain ID")
    seen = set()
    for g in groups:
        ids = g["resources"]
        if len(set(ids)) != len(ids):
            raise ValueError("Duplicate resource in " + g["id"])
        for i in ids:
            if i not in items:
                raise ValueError("Unknown resource: " + i)
            seen.add(i)
    missing = sorted(set(items) - seen)
    if missing:
        raise ValueError("Unassigned resources: " + ", ".join(missing))

def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--task", help="Domain ID or exact alias; e.g. pdf, 网页, video")
    p.add_argument("--stage", help="Exact stage: research, plan, build, motion, verify, etc.")
    p.add_argument("--tier", choices=["S", "A", "B", "D"])
    p.add_argument("--type", dest="kind")
    p.add_argument("--query", help="Keyword in selected resource fields")
    p.add_argument("--limit", type=int, default=5)
    p.add_argument("--show", metavar="ID", help="Return a single full record")
    p.add_argument("--research", metavar="ID", help="Return one source-level research note")
    p.add_argument("--domains", action="store_true")
    p.add_argument("--rebuild", action="store_true", help="Regenerate static category JSON")
    p.add_argument("--check", action="store_true", help="Validate routing and static indexes")
    p.add_argument("--include-aliases", action="store_true")
    a = p.parse_args()
    items, groups = catalog()
    if a.rebuild or a.check:
        validate(items, groups)
        folder = ROOT / "indexes"
        if a.rebuild:
            folder.mkdir(exist_ok=True)
            for g in groups:
                (folder / (g["id"] + ".json")).write_text(dump(category(g, items)), encoding="utf-8")
        if a.check:
            for g in groups:
                if load(folder / (g["id"] + ".json")) != category(g, items):
                    raise ValueError("Stale index: " + g["id"] + "; run --rebuild")
        print("OK: %d resources, %d domains" % (len(items), len(groups)))
        return
    if a.research:
        notes = load(ROOT / "research" / "resource-index.json")["resources"]
        if a.research not in notes:
            p.error("No research note for ID: " + a.research)
        note = notes[a.research]
        path = (ROOT / note["file"]).resolve()
        if not path.is_relative_to((ROOT / "research" / "resources").resolve()):
            p.error("Invalid research note path")
        lines = path.read_text(encoding="utf-8").splitlines()
        heading = "## " + note["heading"]
        if heading not in lines:
            p.error("Research heading missing; check research index")
        start = lines.index(heading)
        end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
        print("\n".join(lines[start:end]).strip())
        return
    if a.show:
        if a.show not in items:
            p.error("Unknown resource ID: " + a.show)
        print(dump(items[a.show]), end="")
        return
    if a.domains:
        print(dump([{"id": g["id"], "label": g["label"], "aliases": g["aliases"],
                     "count": len(g["resources"])} for g in groups]), end="")
        return
    if not a.task:
        p.error("Use --task DOMAIN, --show ID, --domains, --check or --rebuild")
    if not 1 <= a.limit <= 30:
        p.error("--limit must be between 1 and 30")
    task = a.task.casefold().strip()
    g = next((g for g in groups if task in [g["id"].casefold()] + [v.casefold() for v in g["aliases"]]), None)
    if not g:
        p.error("Unknown domain; use --domains")
    matches = []
    for order, id_ in enumerate(g["resources"]):
        x = items[id_]
        b = compact(x)
        if b["tier"] == "D" and a.tier != "D":
            continue
        if a.tier and b["tier"] != a.tier:
            continue
        if a.stage and b["stage"] != a.stage:
            continue
        if a.kind and b["type"] != a.kind:
            continue
        if a.query:
            haystack = " ".join(str(x.get(k, "")) for k in ("id", "name", "trigger", "conditions", "repository", "url")).casefold()
            if a.query.casefold() not in haystack:
                continue
        matches.append((order, b))
    matches.sort(key=lambda ob: (-EVIDENCE.get(ob[1]["evidence"], 0), TIER.get(ob[1]["tier"], 4), ob[0]))
    out, seen = [], set()
    for _, b in matches:
        family = b.get("alias_of", b["id"])
        group = b.get("exclusive_group")
        keys = [family] + (["group:" + group] if group else [])
        if not (a.include_aliases or a.query) and any(k in seen for k in keys):
            continue
        seen.update(keys)
        out.append(b)
        if len(out) == a.limit:
            break
    print(dump({"domain": g["id"], "matched": len(matches), "returned": len(out),
                "note": "候选而非安装命令。实测优先；核验具体适用性、入口与授权。", "results": out}), end="")

if __name__ == "__main__":
    main()
