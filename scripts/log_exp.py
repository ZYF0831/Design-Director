#!/usr/bin/env python3
"""Opt-in local pilot ledger. Python 3.9+, standard library, no network."""
import argparse
import datetime
import json
import os
import pathlib
import re
import uuid

DEFAULT = pathlib.Path(os.environ.get("DD_LEDGER") or
    str(pathlib.Path.home() / ".local/state/design-director/ledger.jsonl"))
LABEL = re.compile(r"[A-Za-z0-9_.:-]{1,80}")

def label(value):
    if not LABEL.fullmatch(value):
        raise argparse.ArgumentTypeError("Expected a short opaque label")
    return value

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--ledger", type=pathlib.Path, default=DEFAULT)
    ap.add_argument("--task-id", type=label, required=True, help="Reuse the same opaque ID for all rounds of one task")
    ap.add_argument("--domain", type=label, required=True)
    ap.add_argument("--scope", type=label, help="Optional opaque project label")
    ap.add_argument("--engine", type=label, required=True, help="Actual engine/version, or unknown")
    ap.add_argument("--risk", choices=("low", "high"), default="high")
    ap.add_argument("--signal", choices=("positive", "negative", "choice", "unknown"), required=True)
    ap.add_argument("--note", default="", help="Short, redacted observation; no prompts or private content")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--reworked", dest="reworked", action="store_true")
    g.add_argument("--no-rework", dest="reworked", action="store_false")
    ap.set_defaults(reworked=None)
    ap.add_argument("--probe", choices=("none", "problem", "explore"), default="none")
    ap.add_argument("--rule-id", type=label)
    ap.add_argument("--revise", action="store_true", help="Append a correction for an existing task; latest row counts")
    a = ap.parse_args()
    note = a.note.strip()
    if len(note) > 240 or (a.signal != "unknown" and not note):
        ap.error("Known feedback requires a redacted note of 1–240 characters")
    if a.probe != "none" and (a.risk == "high" or not a.rule_id):
        ap.error("Probes require a low-risk task and an actual rule ID")
    if a.probe == "none" and a.rule_id:
        ap.error("Do not attach a probe rule to an untested task")
    row = dict(ts=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        task_id=a.task_id, domain=a.domain, scope=a.scope, engine=a.engine, risk=a.risk,
        signal=a.signal, reworked=a.reworked, probe=a.probe, rule_id=a.rule_id, note=note)
    p = a.ledger.expanduser().resolve()
    p.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    lock = p.with_name(p.name + ".lock")
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        ap.error("Ledger is locked; retry after the other writer exits")
    try:
        with os.fdopen(fd, "w") as f:
            f.write(str(os.getpid()))
        latest = {}
        if p.exists():
            with p.open(encoding="utf-8") as f:
                for line in f:
                    old = json.loads(line)
                    latest[old["task_id"]] = old
        old = latest.get(a.task_id)
        if old and not a.revise:
            ap.error("Task already recorded; use --revise for a genuine correction")
        if a.revise and old is None:
            ap.error("Cannot revise a missing task")
        if old and any(old[k] != row[k] for k in ("domain", "scope", "engine", "risk", "probe", "rule_id")):
            ap.error("Revision cannot change the original task context")
        with os.fdopen(os.open(p, os.O_APPEND | os.O_CREAT | os.O_WRONLY, 0o600), "a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")
            f.flush()
            os.fsync(f.fileno())
        print(json.dumps({"ok": True, "unique_tasks": len(latest) + (old is None)}))
    finally:
        lock.unlink()

if __name__ == "__main__":
    main()
