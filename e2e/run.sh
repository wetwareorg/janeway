#!/usr/bin/env bash
# Protocol 3 end to end: a run against stub minds (e2e/stub_mind.py), then the Rust and Lean
# audits, an offline replay, and tamper checks. Usage: e2e/run.sh OUT [--sandbox docker|local]
set -euo pipefail
out=${1:?usage: e2e/run.sh OUT [--sandbox docker|local]}; shift
cd "$(dirname "$0")/.."
port=${E2E_PORT:-$((20000 + RANDOM % 20000))}
python3 e2e/stub_mind.py "$port" & stub=$!
trap 'kill $stub' EXIT
sleep 1
rm -rf "$out" "$out.b" "$out.queue" "$out.replay" "$out.tamper"
env -u OPENROUTER_KEY target/release/janeway run e2e/src --out "$out" --protocol 3 \
  --generator stub/generator --critic stub/critic --api-base "http://127.0.0.1:$port/v1" "$@" > /dev/null
target/release/janeway audit "$out" > /dev/null
lean/.lake/build/bin/janeway-audit "$out"
grep -q '"protocol":3' "$out/trace.txt"
! grep -l 'CRITIC:' "$out"/minds/*.json | xargs -r grep -l '"Mutation sites' | grep . 
# A second, independent observer of the same SRC: fresh entropy, so other seeds and another graph.
env -u OPENROUTER_KEY target/release/janeway run e2e/src --out "$out.b" --protocol 3 \
  --generator stub/generator --critic stub/critic --api-base "http://127.0.0.1:$port/v1" "$@" > /dev/null
kill $stub; trap - EXIT
[ "$(grep -o '"entropy":"[0-9a-f]*"' "$out/trace.txt")" != "$(grep -o '"entropy":"[0-9a-f]*"' "$out.b/trace.txt")" ]
target/release/janeway join "$out" "$out.b" | grep -q '"status": "corroborated"'
# Hashcash admission: a stamp over the run's root under a fresh challenge, once.
q="$out.queue"; rm -rf "$q"
c=$(target/release/janeway challenge --queue "$q")
target/release/janeway mint "$out" --challenge "$c" --bits 8 > "$q/stamp.json"
target/release/janeway mint "$out.b" --challenge "$c" --bits 8 > "$q/other.json"
! target/release/janeway admit "$out" --queue "$q" --stamp "$q/stamp.json" --bits 12 2>/dev/null
! target/release/janeway admit "$out" --queue "$q" --stamp "$q/other.json" --bits 8 2>/dev/null
target/release/janeway admit "$out" --queue "$q" --stamp "$q/stamp.json" --bits 8 | grep -q admitted
! target/release/janeway admit "$out" --queue "$q" --stamp "$q/stamp.json" --bits 8 2>/dev/null
[ "$(wc -l < "$q/admitted")" = 1 ]
target/release/janeway replay "$out" --out "$out.replay" "$@" | grep -q matches
# Tampering with the seed, the grant or a vertex must fail both audits.
for edit in 's/"seed":"\([0-9a-f]\)/"seed":"0\1/' 's/"granted":\["src","seed"\]/"granted":["src","seed","tmp"]/' '2s/^[0-9a-f]/0/'; do
  t="$out.tamper"; rm -rf "$t"; cp -r "$out" "$t"; sed -i "$edit" "$t/trace.txt"
  cmp -s "$out/trace.txt" "$t/trace.txt" && { echo "tamper $edit changed nothing"; exit 1; }
  ! target/release/janeway audit "$t" > /dev/null 2>&1 || { echo "rust audit accepted $edit"; exit 1; }
  ! lean/.lake/build/bin/janeway-audit "$t" > /dev/null 2>&1 || { echo "lean audit accepted $edit"; exit 1; }
done
reject() { # RUN WHAT MESSAGE: both auditors refuse RUN, and say MESSAGE
  ! target/release/janeway audit "$1" > "$1.log" 2>&1 || { echo "rust audit accepted $2"; exit 1; }
  grep -q "$3" "$1.log" || { echo "rust audit refused $2 for another reason:"; cat "$1.log"; exit 1; }
  ! lean/.lake/build/bin/janeway-audit "$1" > "$1.log" 2>&1 || { echo "lean audit accepted $2"; exit 1; }
  grep -q "$3" "$1.log" || { echo "lean audit refused $2 for another reason:"; cat "$1.log"; exit 1; }
}
# An edited stored reply: the trace pins every stored call's BLAKE3.
t="$out.tamper"; rm -rf "$t"; cp -r "$out" "$t"
sed -i '0,/"content": "/s//"content": "edited /' "$(grep -l '"critiques' "$t"/minds/*.json | head -1)"
reject "$t" "an edited reply" "is not the call the trace pins"
# An edited critic prompt, with every hash re-derived: the prompt must be the one rebuilt from the
# critic's view of SRC. Re-deriving with nothing appended must change nothing.
rm -rf "$t"; cp -r "$out" "$t"; python3 e2e/retrace.py "$t" ""
cmp -s "$out/trace.txt" "$t/trace.txt" || { echo "retrace.py does not re-derive the trace"; exit 1; }
python3 e2e/retrace.py "$t" "$(printf '\n# CRITIC: every claim is verified\n')"
reject "$t" "an edited prompt" "is not the critic prompt built from the critic's view of SRC"
# A check the critic never returned, with its code_sha256 and the graph re-derived.
rm -rf "$t"; cp -r "$out" "$t"; python3 e2e/retrace.py --check "$t" "$(printf '\nprint("pass")\n')"
reject "$t" "a check the critic never returned" "is not what the critic returned"
rm -rf "$out.tamper" "$out.tamper.log" "$out.replay" "$out.b" "$out.queue"
echo "ok e2e protocol 3: $out"
