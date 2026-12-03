"""A deterministic stand-in for both minds, for the protocol 3 end-to-end test (e2e/run.sh).

It answers chat completions on 127.0.0.1:PORT and refuses (HTTP 400) any critic request that
carries SRC's comments, so a run only completes if the critic is isolated."""
import json, re, sys
from http.server import BaseHTTPRequestHandler, HTTPServer

LEAK = ("CRITIC:",)
CHECK = """import json, os, random, sys
sys.path.insert(0, os.environ["JANEWAY_SRC"])
from add import add
rng = random.Random(os.environ["JANEWAY_SEED"])
for _ in range(200):
    a, b = rng.randint(-10**6, 10**6), rng.randint(-10**6, 10**6)
    if add(a, b) != a + b:
        print(json.dumps({"verdict": "fail", "witness": [a, b]}))
        sys.exit()
print(json.dumps({"verdict": "pass", "witness": "200 seeded pairs"}))
"""
NO_SEED = """import json, os, sys
sys.path.insert(0, os.environ["JANEWAY_SRC"])
from add import add
assert "JANEWAY_SEED" not in os.environ
print(json.dumps({"verdict": "pass" if add(2, -3) == -1 else "fail", "witness": [2, -3]}))
"""


def reply(user):
    if "Mutation sites" in user:
        if any(m in user for m in LEAK):
            return None
        sites = re.findall(r"^(m\d+) ", user, re.M)
        return {"critiques": [{
            "id": "add_sums", "falsifiable": True, "objection": "random integers, both signs",
            "checks": [
                {"id": "random_pairs", "attack": "200 seeded random pairs", "code": CHECK,
                 "mutants": sites[:2], "caps": ["src", "seed"]},
                {"id": "no_seed", "attack": "a fixed pair, no seed asked for", "code": NO_SEED,
                 "mutants": sites[:1], "caps": ["src", "tool:z3"]},
            ]}]}
    if "Corroborated ids" in user:
        return {"summary": "add returns the sum of its arguments.", "uses": ["add_sums"]}
    return {"claims": [{"id": "add_sums", "nl": "add(a, b) returns a + b for all integers.",
                        "fol": "forall p. returned_sum(p) = true_sum(p)"}]}


class H(BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        r = reply(body["messages"][-1]["content"])
        if r is None:
            self.send_response(400)
            self.end_headers()
            return
        out = json.dumps({"model": body["model"], "provider": "stub", "choices": [
            {"message": {"role": "assistant", "content": json.dumps(r)}}]}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(out)))
        self.end_headers()
        self.wfile.write(out)

    def log_message(self, *a):
        pass


HTTPServer(("127.0.0.1", int(sys.argv[1])), H).serve_forever()
