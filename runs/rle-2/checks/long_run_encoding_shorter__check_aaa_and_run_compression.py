import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def oracle_encode(s):
    if not s:
        return ""
    out, cur, cnt = [], s[0], 1
    for ch in s[1:]:
        if ch == cur:
            cnt += 1
        else:
            out.append(f"{cnt}{cur}")
            cur, cnt = ch, 1
    out.append(f"{cnt}{cur}")
    return "".join(out)

w = "aaa"
got_w = m.encode(w)
if got_w != "3a" or not (len(got_w) < len(w)):
    print(json.dumps({"verdict": "fail", "witness": {"input": w, "got": got_w}}))
    raise SystemExit(0)

rng = random.Random(0)
alphabet = "abcxyz!@#\u00e9\u2603"
cases = ["", "a", "aa", "aaa", "aaaa", "\u2603" * 3, "b" * 100]
for _ in range(250):
    n_runs = rng.randint(1, 8)
    cases.append("".join(rng.choice(alphabet) * rng.randint(3, 25) for _ in range(n_runs)))

for s in cases:
    got = m.encode(s)
    exp = oracle_encode(s)
    if got != exp or (len(s) >= 3 and s == s[0] * len(s) and not (len(got) < len(s))):
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "got": got, "expected": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases) + 1}))
