#!/usr/bin/env python3
"""Distil frontier minds into persona harnesses, then check that any model wearing them behaves
like the frontier panel on programs nobody read while writing them.

  distill.py run   --split train|holdout [--harness none|DIR] MODEL...   janeway runs, one model in both roles
  distill.py profile                                                     role profiles of every run
  distill.py verify --split S                                            distance to the frontier panel

Python stdlib only. Runs land in harnesses/runs/<program>__<model>__<harness>/ and are ordinary
janeway runs (`janeway audit` and `janeway-audit` check them); failed runs are logged in
harnesses/runs/failures.jsonl.
"""

import argparse
import concurrent.futures as cf
import hashlib
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "harnesses" / "runs"
JANEWAY = ROOT / "target" / "release" / "janeway"
SPLITS = {
    "train": ["rle", "median", "roman"],
    "holdout": ["intervals", "wrap", "itoa"],
}
TEACHERS = ["x-ai/grok-4.7", "google/gemini-4-carbon", "openai/gpt-6.2-sol"]
STUDENTS = ["qwen/qwen3.8-27b", "google/gemma-4-31b-it", "mistralai/mistral-small-2603"]

# Role profile. "share" features are fractions in [0, 1]; "count" features are compared by ratio.
GENERATOR = {
    "claims": "count",
    "well_formed": "share",
    "quantified": "share",
    "assembly_index": "count",
    "corroborated": "share",
    "refuted": "share",
    "decided": "count",
}
CRITIC = {
    "falsifiable": "share",
    "checks_per_claim": "count",
    "loads_src": "share",
    "fixed_seed": "share",
    "check_lines": "count",
    "refutes": "share",
    "corroborates": "share",
    "vacuous": "share",
    "inconclusive": "share",
}


def slug(model):
    return model.replace("/", "__").replace("~", "")


def harness_tag(harness):
    if harness == "none":
        return "bare"
    d = Path(harness)
    h = hashlib.sha256()
    for role in ("generator", "critic"):
        h.update((d / f"{role}.md").read_bytes())
    return "h-" + h.hexdigest()[:8]


def run_one(program, model, harness):
    tag = harness_tag(harness)
    out = RUNS / f"{program}__{slug(model)}__{tag}"
    if (out / "spec.json").exists():
        return out.name, "kept"
    if out.exists():
        shutil.rmtree(out)
    cmd = [
        str(JANEWAY), "run", str(ROOT / "examples" / program), "--out", str(out),
        "--generator", model, "--critic", model, "--harness", str(harness),
    ]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=3600)
    if p.returncode:
        err = (p.stderr.strip().splitlines() or ["?"])[-1][:600]
        with open(RUNS / "failures.jsonl", "a") as f:
            f.write(json.dumps({"program": program, "model": model, "harness": tag, "error": err}) + "\n")
        shutil.rmtree(out, ignore_errors=True)
        return out.name, "failed: " + err
    shutil.rmtree(out / "sham", ignore_errors=True)
    return out.name, "ok"


def cmd_run(a):
    RUNS.mkdir(parents=True, exist_ok=True)
    jobs = [(p, m) for m in a.models for p in SPLITS[a.split]]
    with cf.ThreadPoolExecutor(a.parallel) as ex:
        for name, status in ex.map(lambda j: run_one(j[0], j[1], a.harness), jobs):
            print(f"{name:70} {status}", flush=True)


def events(run):
    out = []
    for line in (run / "trace.txt").read_text().splitlines():
        out.append(json.loads(line.split(" ", 2)[2]))
    return out


def raw(run):
    """Counts from one run, pooled across runs before turning into a profile."""
    ev = events(run)
    claims = [e for e in ev if e["e"] == "claim"]
    status = [e["status"] for e in ev if e["e"] == "status"]
    crit = [e for e in ev if e["e"] == "critique"]
    checks = [e for e in ev if e["e"] == "check"]
    outcomes = [e["outcome"] for e in ev if e["e"] == "outcome"]
    codes = [(run / "checks" / f"{k['id']}.py").read_text(errors="replace") for k in checks]
    wf = [c for c in claims if c["well_formed"]]
    return {
        "runs": 1,
        "claims": len(claims),
        "well_formed": len(wf),
        "quantified": sum(bool(re.search(r"\b(forall|exists)\b", c["fol"])) for c in wf),
        "assembly": sum(c["assembly_index"] for c in wf),
        "corroborated": status.count("corroborated"),
        "refuted": status.count("refuted"),
        "critiqued": len(crit),
        "falsifiable": sum(c["falsifiable"] for c in crit),
        "checks": len(checks),
        "loads_src": sum("JANEWAY_SRC" in c for c in codes),
        "fixed_seed": sum(bool(re.search(r"seed\(\s*\d|default_rng\(\s*\d|Random\(\s*\d", c)) for c in codes),
        "lines": [len(c.splitlines()) for c in codes],
        "outcomes": {o: outcomes.count(o) for o in ("refutes", "corroborates", "vacuous", "inconclusive")},
    }


def pool(rs):
    p = {"lines": [], "outcomes": {}}
    for r in rs:
        for k, v in r.items():
            if k == "lines":
                p["lines"] += v
            elif k == "outcomes":
                for o, n in v.items():
                    p["outcomes"][o] = p["outcomes"].get(o, 0) + n
            else:
                p[k] = p.get(k, 0) + v
    return p


def profile(p, attempted):
    div = lambda a, b: a / b if b else 0.0
    n = sum(p["outcomes"].values())
    f = {
        "completed": div(p.get("runs", 0), attempted),
        "claims": div(p.get("claims", 0), p.get("runs", 0)),
        "well_formed": div(p.get("well_formed", 0), p.get("claims", 0)),
        "quantified": div(p.get("quantified", 0), p.get("well_formed", 0)),
        "assembly_index": div(p.get("assembly", 0), p.get("well_formed", 0)),
        "corroborated": div(p.get("corroborated", 0), p.get("claims", 0)),
        "refuted": div(p.get("refuted", 0), p.get("claims", 0)),
        "decided": div(p.get("corroborated", 0) + p.get("refuted", 0), p.get("runs", 0)),
        "falsifiable": div(p.get("falsifiable", 0), p.get("critiqued", 0)),
        "checks_per_claim": div(p.get("checks", 0), p.get("falsifiable", 0)),
        "loads_src": div(p.get("loads_src", 0), p.get("checks", 0)),
        "fixed_seed": div(p.get("fixed_seed", 0), p.get("checks", 0)),
        "check_lines": statistics.median(p["lines"]) if p["lines"] else 0.0,
    }
    for o in ("refutes", "corroborates", "vacuous", "inconclusive"):
        f[o] = div(p["outcomes"].get(o, 0), n)
    return {k: round(v, 3) for k, v in f.items()}


def configs():
    """{(model, harness tag): {program: run dir}} from the run directory names."""
    out = {}
    for d in sorted(RUNS.iterdir()) if RUNS.exists() else []:
        if d.is_dir() and (d / "spec.json").exists():
            program, model, tag = d.name.split("__", 1)[0], *d.name.split("__", 1)[1].rsplit("__", 1)
            out.setdefault((model, tag), {})[program] = d
    return out


def failures():
    f = RUNS / "failures.jsonl"
    rows = [json.loads(l) for l in f.read_text().splitlines()] if f.exists() else []
    return rows


def profiles(split):
    res = {}
    attempted = {}
    for r in failures():
        if r["program"] in SPLITS[split]:
            attempted.setdefault((slug(r["model"]), r["harness"]), set()).add(r["program"])
    for key, runs in configs().items():
        rs = [raw(d) for p, d in runs.items() if p in SPLITS[split]]
        if rs or key in attempted:
            n = len({p for p in runs if p in SPLITS[split]} | attempted.get(key, set()))
            res[key] = profile(pool(rs), n)
    for key, progs in attempted.items():
        if key not in res:
            res[key] = profile(pool([]), len(progs))
    return res


def feature_distance(kind, a, b):
    if kind == "share":
        return abs(a - b)
    return abs(a - b) / max(a, b) if max(a, b) else 0.0


def distance(fa, fb):
    d = {}
    for name, feats in (("generator", GENERATOR), ("critic", CRITIC)):
        d[name] = statistics.mean(feature_distance(k, fa[k], fb[k]) for k in feats)
    d["completed"] = abs(fa["completed"] - fb["completed"])
    d["all"] = statistics.mean([d["generator"], d["critic"], d["completed"]])
    return {k: round(v, 3) for k, v in d.items()}


def centroid(fs):
    return {k: statistics.mean(f[k] for f in fs) for k in fs[0]}


def cmd_profile(a):
    out = {s: {f"{m}__{t}": f for (m, t), f in sorted(profiles(s).items())} for s in SPLITS}
    (ROOT / "harnesses" / "profiles.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps(out, indent=2, sort_keys=True))


def cmd_verify(a):
    P = profiles(a.split)
    teachers = {k: f for k, f in P.items() if k[0] in {slug(t) for t in TEACHERS} and k[1] == "bare"}
    if len(teachers) < 2:
        sys.exit("need at least two bare teacher profiles on this split")
    panel = centroid(list(teachers.values()))
    rows = []
    for key, f in sorted(P.items()):
        if key in teachers:
            others = centroid([g for k, g in teachers.items() if k != key])
            rows.append((key, "teacher (vs the other teachers)", distance(f, others)))
        else:
            rows.append((key, "candidate (vs the teacher panel)", distance(f, panel)))
    spread = max(r[2]["all"] for r in rows if r[1].startswith("teacher"))
    result = {
        "split": a.split,
        "programs": SPLITS[a.split],
        "panel": {"teachers": sorted(f"{m}" for m, _ in teachers), "centroid": {k: round(v, 3) for k, v in panel.items()}},
        "teacher_spread": spread,
        "rows": [
            {"model": m, "harness": t, "role": r, "distance": d, "within_panel_spread": d["all"] <= spread, "profile": P[(m, t)]}
            for (m, t), r, d in rows
        ],
    }
    (ROOT / "harnesses" / f"verify.{a.split}.json").write_text(json.dumps(result, indent=2) + "\n")
    print(f"{a.split}: {', '.join(SPLITS[a.split])}; teacher spread {spread}\n")
    print(f"{'model':40} {'harness':12} {'gen':>6} {'critic':>6} {'done':>6} {'all':>6}  within")
    for row in result["rows"]:
        d = row["distance"]
        print(f"{row['model']:40} {row['harness']:12} {d['generator']:6} {d['critic']:6} {d['completed']:6} {d['all']:6}  {row['within_panel_spread']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--split", choices=SPLITS, required=True)
    r.add_argument("--harness", default=str(ROOT / "harnesses"))
    r.add_argument("--parallel", type=int, default=3)
    r.add_argument("models", nargs="+")
    sub.add_parser("profile")
    v = sub.add_parser("verify")
    v.add_argument("--split", choices=SPLITS, required=True)
    a = ap.parse_args()
    {"run": cmd_run, "profile": cmd_profile, "verify": cmd_verify}[a.cmd](a)


if __name__ == "__main__":
    main()
