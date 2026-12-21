// Independent Node.js (BigInt) verification of the level-2 determinacy
// classification for AG(2,11): keys B (k,M,childM-multiset), C (+ profile),
// D (child (k,M)-signature multiset), computed for ALL cone positions with an
// independent profile routine (direct increasing-order DFS), then compared
// with the Python analysis JSONs.
// Usage: node level2_node_verify.js <level2_q11.json> [out]
"use strict";
const fs = require("fs");

function gfOps(q) {
  if (q === 9) {
    const dec = (e) => [Math.floor(e / 3), e % 3];
    return {
      sub: (a, b) => {
        const [a1, b1] = dec(a), [a2, b2] = dec(b);
        return (((a1 - a2) % 3 + 3) % 3) * 3 + (((b1 - b2) % 3 + 3) % 3);
      },
      mulAdd: (t, d, base) => {
        const [t1, t2] = dec(t), [d1, d2] = dec(d), [b1, b2] = dec(base);
        // t*d + base in GF(3)[i]
        const r1 = (t1 * d1 + 2 * t2 * d2 + b1) % 3;
        const r2 = (t1 * d2 + t2 * d1 + b2) % 3;
        return (((r1 % 3) + 3) % 3) * 3 + (((r2 % 3) + 3) % 3);
      },
    };
  }
  return {
    sub: (a, b) => (a - b + q) % q,
    mulAdd: (t, d, base) => (t * d + base) % q,
  };
}

function build(q) {
  const n = q * q;
  const { sub, mulAdd } = gfOps(q);
  const pts = [];
  for (let x = 0; x < q; x++) for (let y = 0; y < q; y++) pts.push([x, y]);
  const pl = Array.from({ length: n }, () => new Array(n).fill(0n));
  for (let i = 0; i < n; i++) {
    const [x1, y1] = pts[i];
    for (let j = i + 1; j < n; j++) {
      const [x2, y2] = pts[j];
      const dx = sub(x2, x1), dy = sub(y2, y1);
      let m = 0n;
      for (let t = 0; t < q; t++) {
        const X = mulAdd(t, dx, x1), Y = mulAdd(t, dy, y1);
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

function msStr(M, n) {
  const s = [];
  for (let t = 0; t <= n; t++) if ((M >> BigInt(t)) & 1n) s.push(t);
  return s.join(".");
}

function main() {
  const py = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
  const q = parseInt(process.argv[4] || "11", 10);
  const F = [0, 1, q];
  const { n, pl } = build(q);
  const Fmask = (1n << BigInt(F[0])) | (1n << BigInt(F[1])) | (1n << BigInt(F[2]));
  const FULL = (1n << BigInt(n)) - 1n;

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
  if (memo.size !== py.cone_size) throw new Error("cone_size mismatch " + memo.size);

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
      let c = cand & ~((1n << BigInt(last + 1)) - 1n);
      while (c) {
        const lb = c & -c;
        c ^= lb;
        dfs(m | lb, Number(lb.toString(2).length - 1));
      }
    }
    dfs(mask, -1);
    return cnt;
  }

  const kB = new Map(), kC = new Map(), kD = new Map();
  for (const [m, r] of memo) {
    const k = pcnt(m);
    // children
    const pts_l = [];
    for (let p = 0; p < n; p++) if ((m >> BigInt(p)) & 1n) pts_l.push(p);
    let cand = FULL & ~m;
    for (let a = 0; a < pts_l.length; a++) {
      const row = pl[pts_l[a]];
      for (let b = a + 1; b < pts_l.length; b++) cand &= ~row[pts_l[b]];
    }
    const childMs = [], childSigs = [];
    let c = cand;
    while (c) {
      const lb = c & -c;
      c ^= lb;
      const cm = m | lb;
      const cr = memo.get(cm);
      childMs.push(cr.M);
      childSigs.push([pcnt(cm), cr.M]);
    }
    childMs.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
    childSigs.sort((a, b) => a[0] - b[0] || (a[1] < b[1] ? -1 : a[1] > b[1] ? 1 : 0));
    const Ms = msStr(r.M, n);
    const childMsS = childMs.map((x) => msStr(x, n)).join(",");
    const childSigsS = childSigs.map(([ck, cM]) => ck + "|" + msStr(cM, n)).join(",");
    const keyB = `${k}|${Ms}|${childMsS}`;
    if (!kB.has(keyB)) kB.set(keyB, new Map());
    const h = kB.get(keyB);
    h.set(r.g, (h.get(r.g) || 0) + 1);
    const keyD = childSigsS;
    if (!kD.has(keyD)) kD.set(keyD, new Map());
    const hd = kD.get(keyD);
    hd.set(r.g, (hd.get(r.g) || 0) + 1);
    // C: profile via direct DFS (independent method)
    const pr = [...directProfile(m).entries()].sort((a, b) => a[0] - b[0])
      .map(([t, cc]) => `${t}:${cc}`).join(".");
    const keyC = `${k}|${Ms}|${pr}|${childMsS}`;
    if (!kC.has(keyC)) kC.set(keyC, new Map());
    const hc = kC.get(keyC);
    hc.set(r.g, (hc.get(r.g) || 0) + 1);
  }

  function summarize(km, pydetail) {
    const mixed = [...km.entries()].filter(([, h]) => h.size > 1)
      .map(([key, h]) => ({
        key,
        g: [...h.keys()].sort((a, b) => a - b),
        n: [...h.values()].reduce((a, b) => a + b, 0),
      })).sort((a, b) => a.key < b.key ? -1 : 1);
    const pyMixed = Object.entries(pydetail).map(([key, v]) => ({
      key, g: Object.keys(v).map(Number).sort((a, b) => a - b),
      n: Object.values(v).reduce((a, b) => a + b, 0),
    })).sort((a, b) => a.key < b.key ? -1 : 1);
    const identical = JSON.stringify(mixed) === JSON.stringify(pyMixed);
    return { classes: km.size, mixed: mixed, identical };
  }

  const out = {
    impl: "node-level2-verify",
    cone_size: memo.size,
    B: summarize(kB, py.results.B_kM_childM.mixed_detail),
    C: summarize(kC, py.results.C_kM_profile_childM.mixed_detail),
    D: summarize(kD, py.results.D_childMsig.mixed_detail),
  };
  const ok = out.B.identical && out.C.identical && out.D.identical;
  console.log(`B: classes=${out.B.classes} mixed=${out.B.mixed.length} identical=${out.B.identical}`);
  console.log(`C: classes=${out.C.classes} mixed=${out.C.mixed.length} identical=${out.C.identical}`);
  console.log(`D: classes=${out.D.classes} mixed=${out.D.mixed.length} identical=${out.D.identical}`);
  if (process.argv[3]) fs.writeFileSync(process.argv[3], JSON.stringify(out, null, 1));
  if (!ok) { console.log("NODE LEVEL2 VERIFY FAIL"); process.exit(1); }
  console.log("NODE LEVEL2 VERIFY PASS");
}

main();
