#!/usr/bin/env python3
"""Appends TEXT to a protocol 3 run's critic prompt, then re-derives every hash that pins it (the
request's name, the stored call's BLAKE3, the git/1 vertices), so only the auditors' rebuild of the
prompt from the critic's view of SRC can tell. Usage: retrace.py RUN TEXT"""
import hashlib, json, pathlib, sys
from b3 import b3

run, text = pathlib.Path(sys.argv[1]), sys.argv[2]
lines = (run / "trace.txt").read_text().splitlines()
old = next(json.loads(l.split(" ", 3)[3])["request"] for l in lines if '"e":"critique"' in l)
f = run / "minds" / f"{old}.json"
rec = json.loads(f.read_text())
rec["request"]["messages"][1]["content"] += text
req = hashlib.sha256(json.dumps(rec["request"], separators=(",", ":"), sort_keys=True, ensure_ascii=False).encode()).hexdigest()
stored = (json.dumps(rec, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()
pin = b3(f.read_bytes()).hex()
f.unlink()
(run / "minds" / f"{req}.json").write_bytes(stored)
lp = lambda b: len(b).to_bytes(4, "big") + b
vids, out = {}, []
for l in lines:
    vid, rank, ps, payload = l.split(" ", 3)
    payload = payload.replace(old, req).replace(pin, b3(stored).hex())
    kind = json.loads(payload).get("e", "event").encode()
    new = b3(b"git-v/1\0" + lp(kind) + int(rank).to_bytes(8, "big") + b3(payload.encode())).hex()
    vids[vid] = new
    ps = "-" if ps == "-" else ",".join(sorted(vids[p] for p in ps.split(",")))
    out.append(f"{new} {rank} {ps} {payload}")
(run / "trace.txt").write_text("\n".join(out) + "\n")
