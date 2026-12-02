#!/usr/bin/env python3
"""Validate repository integrity offline; never fetch or execute third-party code."""
import argparse
import json
import sys
from pathlib import Path
from urllib.parse import urlparse
from search import catalog, category, load, validate
from task import ROOT, allowed, check_routes, packet, render_domain, route

def require(condition, message):
    if not condition:
        raise ValueError(message)

def local_file(relative, parent=None):
    require(isinstance(relative, str) and relative, "Empty local path")
    path = (ROOT / relative).resolve()
    require(path.is_relative_to(parent or ROOT), "Path escapes allowed directory: " + relative)
    require(path.is_file(), "Missing local file: " + relative)
    return path

def valid_url(value):
    if not isinstance(value, str):
        return False
    p = urlparse(value)
    return p.scheme in ("http", "https") and bool(p.netloc)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--rebuild-packets", action="store_true",
                   help="Regenerate Markdown cards from cards.json")
    a = p.parse_args()
    try:
        items, groups = catalog()
        validate(items, groups)
        domains = {g["id"] for g in groups}
        registry = load(ROOT / "registry.json")
        ids = [x["id"] for x in registry["resources"]]
        require(len(ids) == len(set(ids)), "Duplicate registry resource")
        for rid, item in items.items():
            if item.get("alias_of"):
                require(item["alias_of"] in items and item["alias_of"] != rid, "Invalid alias: " + rid)
            rating = item.get("rating", {})
            if rating.get("evidence_level") == "E0":
                require(rating.get("quality_score") is None, "E0 cannot have measured score: " + rid)
            if item.get("url"):
                require(valid_url(item["url"]), "Invalid resource URL: " + rid)
        for g in groups:
            require(load(ROOT / "indexes" / (g["id"] + ".json")) == category(g, items),
                    "Stale category: " + g["id"] + "; run search.py --rebuild --check")

        notes = load(ROOT / "research" / "resource-index.json")["resources"]
        require(set(items) <= set(notes), "Missing research mappings: " + ", ".join(sorted(set(items) - set(notes))))
        headings = {}
        for rid, note in notes.items():
            path = local_file(note["file"], (ROOT / "research" / "resources").resolve())
            if path not in headings:
                headings[path] = path.read_text(encoding="utf-8").splitlines()
            require(headings[path].count("## " + note["heading"]) == 1, "Missing/duplicate report heading: " + rid)
            require(note.get("evidence"), "Missing evidence description: " + rid)
            require(valid_url(note.get("source")), "Invalid report source URL: " + rid)

        data = load(ROOT / "packets" / "cards.json")
        cards = data["cards"]
        require(data["schema_version"] == 2, "Unexpected task-card schema")
        require(len({c["id"] for c in cards}) == len(cards), "Duplicate card IDs")
        require({c["id"] for c in cards if c["id"] == c["domain"]} == domains, "Missing base domain cards")
        for c in cards:
            cid = c["id"]
            require(c["domain"] in domains, "Unknown card domain: " + cid)
            for field in ("design", "anti", "hard", "soft"):
                require(isinstance(c.get(field), str) and c[field].strip(), "Empty card field: " + cid + "/" + field)
            require(isinstance(c.get("keys"), list) and c["keys"] and
                    all(isinstance(k, str) and k.strip() for k in c["keys"]), "Invalid keywords: " + cid)
            require(len(packet(c, items, 1)) <= 240, "L1 exceeds 240 chars: " + cid)
            require(len(packet(c, items, 1, True)) <= 120, "Context card exceeds 120 chars: " + cid)
            if c.get("primary"):
                require(bool(c.get("trigger")), "Missing tool trigger: " + cid)
            for rid in (c.get("primary"), c.get("alternative")):
                if rid:
                    require(allowed(items, rid), "Unknown or blocked tool: " + cid + "/" + rid)
            local_file(c["detail"])
            require(c.get("checker") in (None, "web", "png", "pptx"), "Unknown checker: " + cid)
        for pair in data.get("composites", []):
            require(pair["primary"] in domains and pair["secondary"] in domains and
                    pair["primary"] != pair["secondary"], "Invalid compound route")
            require(pair["output"] and pair["context"], "Empty compound keys")
            require(pair.get("context_do") and pair.get("context_anti"), "Missing context-specific constraints")
        for domain in sorted(domains):
            path = ROOT / "packets" / (domain + ".md")
            expected = render_domain(cards, domain, items)
            if a.rebuild_packets:
                path.write_text(expected, encoding="utf-8")
            require(path.is_file() and path.read_text(encoding="utf-8") == expected,
                    "Stale Markdown packet: " + domain + "; run validate.py --rebuild-packets")
        local_file("scripts/qa.py")
        local_file("workflows/hard-checks.md")
        check_routes(data)
        test = load(ROOT / "tests" / "routing-holdout.json")["cases"] + load(ROOT / "tests" / "foundations-routing.json")["cases"]
        failures = []
        lengths = []
        for prompt, expected in test:
            chosen = route(data, prompt)
            actual = [c["id"] for c in chosen]
            lengths.append(len("\n\n".join(packet(c, items, 1, i > 0) for i, c in enumerate(chosen))))
            if actual != expected:
                failures.append((prompt, expected, actual))
            require(len(chosen) <= 2, "Too many cards: " + prompt)
            require(lengths[-1] <= 362, "Compound L1 exceeds character budget: " + prompt)
            if len(chosen) == 2:
                require(len(packet(chosen[1], items, 1, True)) <= 120, "Compound context too long: " + prompt)
        require(not failures, "Independent routing cases failed: " + repr(failures))
        print("PASS: %d searchable resources, %d domains, %d research mappings (%d research-only)"
              % (len(items), len(domains), len(notes), len(set(notes) - set(items))))
        print("PASS: %d cards, %d development + %d separate routing cases (%d compound)"
              % (len(cards), len(data["cases"]), len(test), sum(len(w) == 2 for _, w in test)))
        print("L1 holdout maximum: %d characters; not measured tokens" % max(lengths, default=0))
        print("NOT_RUN: remote URL reachability, downstream rendering and cross-model aesthetics")
        return 0
    except (OSError, ValueError, KeyError, TypeError, AssertionError) as e:
        print("FAIL:", e, file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
