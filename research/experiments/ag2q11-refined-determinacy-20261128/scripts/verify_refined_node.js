// Independent Node.js (BigInt) verification of the refined-determinacy result
// for AG(2,11) s=2 cone DP. Fresh implementation: own board build, own DP,
// own profile computation (direct increasing-order DFS, NOT submask enumeration).
// Verifies, for every cone position with |S| in {5,6} (all mixed (k,M)
// signatures live there), the refined classes (k, M, profile) and their
// G-multiplicity, and compares with the Python analysis JSON.
// Usage: node verify_refined_node.js <published_py_json> <refined_q11.json> [out]
"use strict";
const fs = require("fs");

function gf(q) {
  const add = (a, b) => (a + b) % q;
  const mul = (a, b) => (a * b) % q;
  const neg = (a) => (q - a) % q;
  return { add, mul, neg };
}

function build(q) {
  const { add, mul, neg } = gf(q);
  const n = q * q;
  const pts = [];
  for (let x = 0; x < q; x++) for (let y = 0; y < q; y++) pts.push([x, y]);
  const pl = Array.from({ length: n }, () => new Array(n).fill(0n));
  for (let i = 0; i < n; i++) {
    const [x1, y1] = pts[i];
    for (let j = i + 1; j < n; j++) {
      const [x2, y2] = pts[j];
      const dx = add(x2, neg(x1)), dy = add(y2, neg(y1));
      let m = 0n;
      for (let t = 0; t < q; t++) {
        const X = add(mul(t, dx), x1), Y = add(mul(t, dy), y1);
        m |= 1n << BigInt(X * q + Y);
      }
      m &= ~((1n << BigInt(i)) | (1n << BigInt(j)));
      pl[i][j] = m;
      pl[j][i] = m;
    }
  }
  return { q, n, pl };
}

function pcnt(x) {
  let c = 0;
  while (x) { x &= x - 1n; c++; }
  return c;
}

function main() {
  const pub = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
  const ref = JSON.parse(fs.readFileSync(process.argv[3], "utf8"));
  const q = 11;
  const F = [0, 1, 11].sort((a, b) => a - b);
  const { n, pl } = build(q);
  const Fmask = (1n << BigInt(F[0])) | (1n << BigInt(F[1])) | (1n << BigInt(F[2]));
  const FULL = (1n << BigInt(n)) - 1n;

  // DP
  const memo = new Map();
  function solve(mask) {
    let r = memo.get(mask);
    if (r) return r;
    const pts_l = [];
    for (let p = 0; p < n; p++) if ((mask >> BigInt(p)) & 1n) pts_l.push(p);
    let cand = FULL & ~mask;
    for (let a = 0; a < pts_l.length; a++) {
      const row = pl[pts_l[a]];
      for (let b = a + 1; b < pts_l.length; b++) cand &= ~row[pts_l[b]];
    }
    let res;
    if (cand === 0n) {
      res = { g: 0, M: 1n << BigInt(pts_l.length), maxi: true };
    } else {
      const gs = new Set();
      let Mm = 0n;
      let c = cand;
      while (c) {
        const lb = c & -c;
        c ^= lb;
        const ch = solve(mask | lb);
        gs.add(ch.g);
        Mm |= ch.M;
      }
      let g = 0;
      while (gs.has(g)) g++;
      res = { g, M: Mm, maxi: false };
    }
    memo.set(mask, res);
    return res;
  }
  solve(Fmask);

  // calibration vs published
  if (memo.size !== pub.cone_size) throw new Error("cone_size mismatch " + memo.size);
  let maxg = 0;
  for (const r of memo.values()) maxg = Math.max(maxg, r.g);
  if (maxg !== pub.max_g) throw new Error("max_g mismatch");
  const bykg = new Map();
  for (const [m, r] of memo) {
    const k = pcnt(m);
    if (!bykg.has(k)) bykg.set(k, new Map());
    const h = bykg.get(k);
    h.set(r.g, (h.get(r.g) || 0) + 1);
  }
  for (const [k, h] of bykg) {
    const pubh = pub.positions_by_k_g[String(k)];
    if (!pubh || Object.keys(pubh).length !== h.size) throw new Error("bykg key mismatch k=" + k);
    for (const [g, c] of h) if (pubh[String(g)] !== c) throw new Error(`bykg mismatch k=${k} g=${g}: ${c} vs ${pubh[String(g)]}`);
  }
  console.log("calibration vs published cone JSON: PASS");

  // direct profile DFS for k in {5,6}
  function directProfile(mask) {
    const cnt = new Map();
    function dfs(m, last) {
      const pts_l = [];
      for (let p = 0; p < n; p++) if ((m >> BigInt(p)) & 1n) pts_l.push(p);
      let cand = FULL & ~m;
      for (let a = 0; a < pts_l.length; a++) {
        const row = pl[pts_l[a]];
        for (let b = a + 1; b < pts_l.length; b++) cand &= ~row[pts_l[b]];
      }
      if (cand === 0n) {
        cnt.set(pts_l.length, (cnt.get(pts_l.length) || 0) + 1);
        return;
      }
      let rest = cand & ~((1n << BigInt(last + 1)) - 1n);
      let c = rest;
      while (c) {
        const lb = c & -c;
        c ^= lb;
        dfs(m | lb, Number(lb.toString(2).length - 1));
      }
    }
    dfs(mask, -1);
    return cnt;
  }

  const classes = new Map(); // "k|M|profile" -> Map g->count
  let checked = 0;
  for (const [m, r] of memo) {
    const k = pcnt(m);
    if (k !== 5 && k !== 6) continue;
    checked++;
    const Ms = [];
    for (let t = 0; t <= n; t++) if ((r.M >> BigInt(t)) & 1n) Ms.push(t);
    const pr = directProfile(m);
    const prs = [...pr.entries()].filter(([, c]) => c > 0).sort((a, b) => a[0] - b[0])
      .map(([t, c]) => `${t}:${c}`).join(".");
    const key = `${k}|${Ms.join(".")}|${prs}`;
    if (!classes.has(key)) classes.set(key, new Map());
    const h = classes.get(key);
    h.set(r.g, (h.get(r.g) || 0) + 1);
  }
  console.log("positions checked (k in {5,6}): " + checked);

  const mixed = [...classes.entries()].filter(([, h]) => h.size > 1)
    .map(([key, h]) => ({
      key,
      g_values: [...h.keys()].sort((a, b) => a - b),
      positions: [...h.values()].reduce((a, b) => a + b, 0),
    })).sort((a, b) => a.key < b.key ? -1 : 1);

  // compare with python analysis
  const pyMixed = Object.entries(ref.witnesses_kM_profile).map(([key, v]) => ({
    key, g_values: v.g_values, positions: v.positions,
  })).sort((a, b) => a.key < b.key ? -1 : 1);
  const same = JSON.stringify(mixed) === JSON.stringify(pyMixed);
  console.log("mixed refined classes (k in {5,6}) = " + mixed.length +
    "; python report = " + pyMixed.length + "; IDENTICAL = " + same);
  if (!same) {
    console.log("node: " + JSON.stringify(mixed));
    console.log("py:   " + JSON.stringify(pyMixed));
    process.exit(1);
  }
  if (process.argv[4]) fs.writeFileSync(process.argv[4], JSON.stringify({
    impl: "node-refined-verify",
    checked, mixed, identical_to_py: true,
  }, null, 1));
  console.log("NODE VERIFY PASS");
}

main();
