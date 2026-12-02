// Links the proven Bend model (fol.bend) to the AI I/O a run recorded. For every
// claim the generator wrote, the trace holds Rust's canonical text of its "fol";
// this lexes that text, reads it with the Bend reader (proven: read_top(canon f) = f),
// prints the formula again with the Bend printer, and demands the same text.
// Then the laws in LAWS.bend hold for the text janeway actually showed.
//
//   bend bend/fol.bend -o /tmp/fol.mjs && node bend/link.mjs /tmp/fol.mjs runs/*/
import { readFileSync } from "node:fs";
import { join } from "node:path";

const [model, ...runs] = process.argv.slice(2);
if (!model || runs.length === 0) {
  console.error("usage: node bend/link.mjs <fol.mjs> <run>...");
  process.exit(2);
}
const B = (await import(new URL(model, `file://${process.cwd()}/`).href)).default;

const C = (k, o = {}) => ({ $: k, ...o });
const CMP = { "=": "OEq", "!=": "ONe", "<": "OLt", "<=": "OLe", ">": "OGt", ">=": "OGe" };
const BIN = { "&": "CAnd", "|": "COr", "->": "CImp", "<->": "CIff" };
const Q = { forall: "QAll", exists: "QEx" };
const has = (o, k) => Object.hasOwn(o, k);
const SYM = ["<->", "->", "!=", "<=", ">=", "=", "<", ">", "(", ")", ",", ".", "~", "&", "|"];

// Canonical text to Bend tokens. A quantifier's binder fixes the variable prefix
// (x, x_, ...); Rust's binder() guarantees no constant has the shape <prefix><digits>.
function lex(s) {
  const out = [];
  let i = 0, prefix = null;
  const operand = () => {
    const t = out[out.length - 1];
    return t && ["KSym", "KVar", "KNum", "KStr", "KRp"].includes(t.$);
  };
  while (i < s.length) {
    if (s[i] === " ") { i++; continue; }
    let m;
    if ((m = /^"(?:[^"\\]|\\.)*"/.exec(s.slice(i)))) {
      out.push(C("KStr", { s: JSON.parse(m[0]) }));
    } else if ((m = /^(?:-(?=\d))?\d+(?:\.\d+)?/.exec(s.slice(i))) && (m[0][0] !== "-" || !operand())) {
      out.push(C("KNum", { s: m[0] }));
    } else if ((m = /^[A-Za-z_][A-Za-z0-9_']*/.exec(s.slice(i)))) {
      const w = m[0];
      const prev = out[out.length - 1];
      if (prev && prev.$ === "KQ") prefix = w.replace(/\d+$/, "");
      const v = prefix !== null && w.startsWith(prefix) && /^\d+$/.test(w.slice(prefix.length));
      if (has(Q, w)) out.push(C("KQ", { q: C(Q[w]) }));
      else if (w === "true") out.push(C("KTrue"));
      else if (w === "false") out.push(C("KFalse"));
      else if (v) out.push(C("KVar", { d: Number(w.slice(prefix.length)) }));
      else out.push(C("KSym", { s: w }));
    } else if ((m = SYM.find((o) => s.startsWith(o, i)))) {
      m = [m];
      if (has(CMP, m[0])) out.push(C("KCmp", { o: C(CMP[m[0]]) }));
      else if (has(BIN, m[0])) out.push(C("KBin", { c: C(BIN[m[0]]) }));
      else out.push(C({ "(": "KLp", ")": "KRp", ",": "KCom", ".": "KDot", "~": "KNot" }[m[0]]));
    } else throw new Error(`unexpected ${JSON.stringify(s.slice(i, i + 10))}`);
    i += m[0].length;
  }
  return out;
}

const list = (xs) => xs.reduceRight((tail, head) => C("Con", { head, tail }), C("Nil"));
const unlist = (l) => { const xs = []; for (; l.$ === "Con"; l = l.tail) xs.push(l.head); return xs; };
const inv = (o) => Object.fromEntries(Object.entries(o).map(([k, v]) => [v, k]));
const [CMPi, BINi, Qi] = [inv(CMP), inv(BIN), inv(Q)];

// Bend tokens to text, with Rust's spacing.
function show(ts, prefix) {
  let s = "";
  for (const t of ts) {
    s += {
      KSym: () => t.s, KNum: () => t.s, KStr: () => JSON.stringify(t.s), KVar: () => `${prefix}${t.d}`,
      KLp: () => "(", KRp: () => ")", KCom: () => ", ", KDot: () => ". ", KNot: () => "~",
      KTrue: () => "true", KFalse: () => "false", KQ: () => `${Qi[t.q.$]} `,
      KCmp: () => ` ${CMPi[t.o.$]} `, KBin: () => ` ${BINi[t.c.$]} `,
    }[t.$]();
  }
  return s;
}

let n = 0, bad = 0;
for (const r of runs) {
  for (const line of readFileSync(join(r, "trace.txt"), "utf8").split("\n")) {
    const j = line.indexOf("{");
    if (j < 0) continue;
    const e = JSON.parse(line.slice(j));
    if (e.e !== "claim" || e.canon == null) continue;
    n++;
    const ts = lex(e.canon);
    const fuel = 2 * ts.length + 2;
    const got = B.read_top(fuel, list(ts));
    const prefix = (/(?:forall|exists) ([A-Za-z_]*?)\d+\./.exec(e.canon) || [, "x"])[1];
    const again = got.$ === "Some" ? show(unlist(B.canon(got.value)), prefix) : null;
    if (got.$ !== "Some" || !B.le(B.cF(got.value), fuel) || again !== e.canon) {
      bad++;
      console.log(`MISMATCH ${r} ${e.id}\n  rust: ${e.canon}\n  bend: ${again}`);
    }
  }
}
console.log(`${n - bad}/${n} canonical claims agree with the Bend model`);
process.exit(bad ? 1 : 0);
