#!/usr/bin/env python3
"""Appends TEXT to a protocol 3 run's critic prompt, then re-derives every hash that pins it (the
request's name, the stored call's BLAKE3, the git/1 vertices), so only the auditors' rebuild of the
prompt from the critic's view of SRC can tell. With --check, appends TEXT to a check's code and
re-pins it instead, so only the check against the critic's stored reply can tell.
Usage: retrace.py [--check] RUN TEXT"""
import hashlib, json, pathlib, sys
from b3 import b3

check = sys.argv[1] == "--check"
run, text = pathlib.Path(sys.argv[1 + check]), sys.argv[2 + check]
lines = (run / "trace.txt").read_text().splitlines()
sha = lambda b: hashlib.sha256(b).hexdigest()
if check:  # append TEXT to the first check's code instead, re-pinning its code_sha256
    k = next(json.loads(l.split(" ", 3)[3])["id"] for l in lines if '"e":"check"' in l)
    f = run / "checks" / f"{k}.py"
    code = f.read_bytes()
    old, req = sha(code), sha(code + text.encode())
    pin = stored = None
    f.write_bytes(code + text.encode())
else:
    old = next(json.loads(l.split(" ", 3)[3])["request"] for l in lines if '"e":"critique"' in l)
    f = run / "minds" / f"{old}.json"
    rec = json.loads(f.read_text())
    rec["request"]["messages"][1]["content"] += text
    req = sha(json.dumps(rec["request"], separators=(",", ":"), sort_keys=True, ensure_ascii=False).encode())
    stored = (json.dumps(rec, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()
    pin = b3(f.read_bytes()).hex()
    f.unlink()
    (run / "minds" / f"{req}.json").write_bytes(stored)
lp = lambda b: len(b).to_bytes(4, "big") + b
vids, out = {}, []
for l in lines:
    vid, rank, ps, payload = l.split(" ", 3)
    payload = payload.replace(old, req)
    if pin:
        payload = payload.replace(pin, b3(stored).hex())
    kind = json.loads(payload).get("e", "event").encode()
    new = b3(b"git-v/1\0" + lp(kind) + int(rank).to_bytes(8, "big") + b3(payload.encode())).hex()
    vids[vid] = new
    ps = "-" if ps == "-" else ",".join(sorted(vids[p] for p in ps.split(",")))
    out.append(f"{new} {rank} {ps} {payload}")
(run / "trace.txt").write_text("\n".join(out) + "\n")
