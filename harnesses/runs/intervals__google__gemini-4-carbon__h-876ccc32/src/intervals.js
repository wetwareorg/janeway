// merge(intervals): union of closed integer intervals [a, b], sorted by start.
// node intervals.js '[[1,3],[2,6],[8,10]]'  ->  [[1,6],[8,10]]
"use strict";

function merge(intervals) {
  const xs = intervals.slice().sort((p, q) => p[0] - q[0]);
  const out = [];
  for (const [a, b] of xs) {
    const last = out[out.length - 1];
    if (last && a < last[1]) {
      last[1] = Math.max(last[1], b);
    } else {
      out.push([a, b]);
    }
  }
  return out;
}

function total(intervals) {
  return merge(intervals).reduce((n, [a, b]) => n + (b - a + 1), 0);
}

module.exports = { merge, total };

if (require.main === module) {
  console.log(JSON.stringify(merge(JSON.parse(process.argv[2] || "[]"))));
}
