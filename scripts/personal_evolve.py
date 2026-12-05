#!/usr/bin/env python3
"""Opt-in local personal skill experiment. Python 3.9+, stdlib, no network."""
import argparse
import json
import os
import random
import re
import tempfile
import uuid
from pathlib import Path

POLICY = json.loads((Path(__file__).resolve().parents[1] / "evolution" / "policy.json").read_text(encoding="utf-8"))
DEFAULT = Path.home() / ".design-director" / "personal"
TOKEN = re.compile(r"^[A-Za-z0-9_.:-]{1,80}$")
def key(value):
    if not TOKEN.fullmatch(value):
        raise ValueError("Use an opaque identifier, not a prompt or personal name.")
    return value

def load(root):
    path = root / "state.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"patches": {}, "trials": {}}

def save(root, state):
    root.mkdir(parents=True, exist_ok=True, mode=0o700)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=root, delete=False) as f:
        json.dump(state, f, ensure_ascii=False, indent=2)
        name = f.name
    os.replace(name, root / "state.json")

def add(state, identifier, engine, scope, failure, text):
    identifier, engine, scope, failure = map(key, (identifier, engine, scope, failure))
    if identifier in state["patches"]:
        raise ValueError("Duplicate patch ID")
    if not text.strip() or len(text) > POLICY["max_patch_chars"] or "\n" in text:
        raise ValueError("Patch must be one short actionable rule")
    state["patches"][identifier] = dict(id=identifier, engine=engine, scope=scope, failure=failure,
        text=text, status="CANDIDATE", weight=0.5, wins=0, losses=0, ties=0)

def plan(state, engine, scope, failure, rng, enabled=False):
    engine, scope, failure = map(key, (engine, scope, failure))
    if not enabled:
        return {"arm": "direct", "patch": None, "trial": None}
    matches = [p for p in state["patches"].values() if p["engine"] == engine and p["scope"] == scope and p["failure"] == failure]
    gray = [p for p in matches if p["status"] == "GRAY"]
    active = [p for p in matches if p["status"] == "ACTIVE"]
    draw = rng.random()
    # No extra generation; one assigned strategy or naked-model control.
    if draw < POLICY["control_rate"]:
        arm, patch = "control", None
    elif draw < POLICY["control_rate"] + POLICY["gray_rate"] and gray:
        arm, patch = "gray", rng.choices(gray, weights=[p["weight"] for p in gray])[0]
    elif active:
        arm, patch = "active", rng.choices(active, weights=[p["weight"] for p in active])[0]
    else:
        arm, patch = "direct", None
    trial = uuid.uuid4().hex
    state["trials"][trial] = dict(engine=engine, scope=scope, failure=failure, arm=arm,
        patch=patch["id"] if patch else None, feedback=None)
    return {"arm": arm, "patch": patch["text"] if patch else None, "trial": trial}

def feedback(state, trial, result, source):
    t = state["trials"][trial]
    if t["feedback"] is not None:
        raise ValueError("Trial already recorded")
    t["feedback"] = dict(result=result, source=source)
    p = state["patches"].get(t["patch"])
    # Ordinary user ratings are observational; only explicit single-variable
    # comparison with a control can alter a patch's experimental weight.
    if p and source == "owner-paired" and result in ("win","loss","tie"):
        p[{"win":"wins","loss":"losses","tie":"ties"}[result]] += 1
        delta = {"win":1,"loss":-1,"tie":0}[result] * POLICY["max_weight_step"]
        p["weight"] = round(max(POLICY["weight_min"],min(POLICY["weight_max"],p["weight"]+delta)), 4)

def transition(state, identifier, target, evidence=None, owner=False):
    p = state["patches"][identifier]
    before = p["status"]
    if target == "GRAY" and before == "CANDIDATE":
        p["status"] = target
    elif target == "RETIRED" and before in ("GRAY","ACTIVE") and owner:
        p["status"] = target
    elif target == "ACTIVE" and before == "GRAY" and owner:
        # The evidence ID points to an independently reviewed local evaluation;
        # this is a manual gate, NOT an automated statistical validator.
        if not evidence or not TOKEN.fullmatch(evidence) or p["wins"] <= p["losses"] or p["wins"] + p["losses"] + p["ties"] < 10:
            raise ValueError("Need >=10 owner-paired trials, net wins, and an independent evaluation ID")
        n = sum(q["engine"] == p["engine"] and q["status"] == "ACTIVE" for q in state["patches"].values())
        if n >= POLICY["active_cap_per_engine_version"]:
            raise ValueError("Active pool full; retire a weaker strategy after review")
        p["status"], p["evidence"] = target, evidence
    else:
        raise ValueError("Invalid transition or missing explicit owner review")

def export(state, engine, scope):
    key(engine); key(scope)
    patches = [p for p in state["patches"].values() if p["status"] == "ACTIVE" and p["engine"] == engine and p["scope"] == scope]
    return {"engine": engine, "scope": scope, "rules": [
        {"id":p["id"],"failure":p["failure"],"text":p["text"],"weight":p["weight"],"evidence":p["evidence"]}
        for p in sorted(patches,key=lambda q:(-q["weight"],q["id"]))]}

def selftest():
    s = {"patches":{},"trials":{}}
    add(s,"a","image:v1","project","pose","保持参考轮廓")
    assert plan(s,"image:v1","project","pose",random.Random(1))["trial"] is None
    transition(s,"a","GRAY")
    class Fake:
        def random(self): return 0.12
        def choices(self, seq, weights): return [seq[0]]
    assert plan(s,"image:v2","project","pose",Fake(),True)["patch"] is None
    for _ in range(10):
        t=plan(s,"image:v1","project","pose",Fake(),True)
        assert t["arm"]=="gray"
        feedback(s,t["trial"],"win","owner-paired")
    assert s["patches"]["a"]["weight"]==0.9
    try:
        transition(s,"a","ACTIVE")
    except ValueError:
        pass
    else:
        raise AssertionError("No unauthorised promotion")
    transition(s,"a","ACTIVE","eval-001",True)
    assert len(export(s,"image:v1","project")["rules"])==1
    assert not export(s,"image:v2","project")["rules"]
    transition(s,"a","RETIRED",owner=True)
    assert not export(s,"image:v1","project")["rules"]
    print("PASS: synthetic state, isolation, bounded weight, manual gate, export")
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root",type=Path,default=DEFAULT,help="Private local state; never commit it")
    sub=ap.add_subparsers(dest="cmd",required=True)
    sub.add_parser("selftest")
    a=sub.add_parser("add")
    for n in ("id","engine","scope","failure","text"): a.add_argument(n)
    a=sub.add_parser("plan")
    for n in ("engine","scope","failure"): a.add_argument(n)
    a.add_argument("--opt-in",action="store_true")
    a=sub.add_parser("feedback")
    a.add_argument("trial"); a.add_argument("result",choices=["win","loss","tie","unknown"])
    a.add_argument("--source",required=True,choices=["owner-paired","owner-observed","ai","unknown"])
    a=sub.add_parser("transition")
    a.add_argument("id"); a.add_argument("target",choices=["GRAY","ACTIVE","RETIRED"])
    a.add_argument("--evidence"); a.add_argument("--owner-approved",action="store_true")
    a=sub.add_parser("export")
    a.add_argument("engine"); a.add_argument("scope")
    args=ap.parse_args()
    if args.cmd=="selftest": return selftest()
    s=load(args.root)
    if args.cmd=="add": add(s,args.id,args.engine,args.scope,args.failure,args.text)
    elif args.cmd=="plan":
        result=plan(s,args.engine,args.scope,args.failure,random.SystemRandom(),args.opt_in)
        if args.opt_in: save(args.root,s)
        print(json.dumps(result,ensure_ascii=False)); return
    elif args.cmd=="feedback": feedback(s,args.trial,args.result,args.source)
    elif args.cmd=="transition": transition(s,args.id,args.target,args.evidence,args.owner_approved)
    elif args.cmd=="export":
        print(json.dumps(export(s,args.engine,args.scope),ensure_ascii=False,indent=2)); return
    save(args.root,s)
if __name__=="__main__":
    main()
