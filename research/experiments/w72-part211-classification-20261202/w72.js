// w72.js — part211（H内4点・方向分割2+1+1・p0なし）の G0 軌道の完全分類（2026-12-02 高速レーン w72）
//   base: w64.js lines 1-437（体表・buildPoints・transvection 生成元・Schreier-Sims）を継承。
//   目的: w64 が open として残した「part211 の q=9 残差分裂」の正体を突き止め、
//         残差不変量の全称則（予想）を有限全数検証で確かめる。
//
//   背景（w64/K1530 からの導出）: F1 三点の K1530 不変量 I = Θ²/(D_AB·D_BC·D_CA) は
//   標準化のもとで「ラベル付き三点」に対し F_q^* 内の厳密値として不変（± は三点の
//   ラベル替えによる）。part211 の 2 つの部分三点 (pair_i, singleton_1, singleton_2) に
//   この I を厳密値で使うと、w64 の sieve key は I を ± で潰していたため情報が落ちていた。
//   追加候補: ν = Θ1·Θ2/Dprod（ν² = I1·I2 の「符号付き平方根」、厳密不変の見込み）。
//
//   node w72.js <q>   : q ∈ {2,3,4,5,7,8,9,11,13}（要: part211 全数 BFS が時間内に終わる q）
//   出力:
//     - 像群位数確認（greedy 簡約 + 全 transvection membership）
//     - part211 全数軌道分解（軌道数・サイズ・安定化群位数）
//     - refined key = ( {I1,I2} 厳密値の多重集合, ν 厳密値 ) の purity + completeness
//     - w64 key（軌道代表元から計算）ごとの残差分裂の解消表
'use strict';

const qArg = parseInt(process.argv[2], 10);
if (!qArg) throw new Error('need q');

function run(q) {
  const { reps, NP, canonIdx } = buildPoints();

  // ---- H-point indexing (w64 と同一) ----
  const p0i = (() => { for (let i = 0; i < NP; i++) if (veq(reps[i], p0v)) return i; throw new Error('p0'); })();
  const dirs = [];
  for (let s = 0; s < q; s++) dirs.push([1, s]);
  dirs.push([0, 1]);
  const ND = dirs.length;
  const hp = [];
  for (let d = 0; d < ND; d++) {
    hp.push(new Int32Array(q));
    for (let h = 0; h < q; h++) hp[d][h] = canonIdx([dirs[d][0], 0, dirs[d][1], h]);
  }
  const NH = ND * q + 1;
  const P0L = ND * q;
  const loc2g = new Int32Array(NH);
  for (let d = 0; d < ND; d++) for (let h = 0; h < q; h++) loc2g[d * q + h] = hp[d][h];
  loc2g[P0L] = p0i;
  const g2loc = new Int32Array(NP).fill(-1);
  for (let i = 0; i < NH; i++) g2loc[loc2g[i]] = i;
  const dirOf = (l) => (l === P0L ? -1 : (l / q) | 0);
  const hOf = (l) => (l === P0L ? 0 : l % q);

  // ---- 生成元（H 制限）----
  const allGensNP = g0Gens(reps, NP, canonIdx);
  const allLoc = allGensNP.map((g) => { const r = new Int32Array(NH); for (let i = 0; i < NH; i++) r[i] = g2loc[g[loc2g[i]]]; return r; });
  const permComp = (f, g) => { const r = new Int32Array(NH); for (let x = 0; x < NH; x++) r[x] = f[g[x]]; return r; };
  const permInv = (f) => { const r = new Int32Array(NH); for (let x = 0; x < NH; x++) r[f[x]] = x; return r; };
  const permIsId = (f) => { for (let x = 0; x < NH; x++) if (f[x] !== x) return false; return true; };
  const ssOrder = (gens) => { try { return schreierSimsOrder(gens, NH).order; } catch (e) { return -1n; } };
  function ssLevels(gens) {
    const n = NH; const levels = [];
    const identity = new Int32Array(n); for (let x = 0; x < n; x++) identity[x] = x;
    function buildLevel(gs) {
      let base = -1;
      outer: for (let x = 0; x < n; x++) { for (const g of gs) if (g[x] !== x) { base = x; break outer; } }
      if (base < 0) return { base: -1, gens: gs, orbit: null, trans: null };
      const orbit = new Map(); const trans = new Map();
      orbit.set(base, true); trans.set(base, identity);
      const queue = [base];
      while (queue.length) {
        const x = queue.shift();
        for (const g of gs) {
          const y = g[x];
          if (!orbit.has(y)) { const u = permComp(g, trans.get(x)); orbit.set(y, true); trans.set(y, u); queue.push(y); }
        }
      }
      return { base, gens: gs, orbit, trans };
    }
    levels.push(buildLevel(gens.slice()));
    const queue = [];
    function pushSchreiers(i) {
      const L = levels[i]; if (!L || L.base < 0) return;
      for (const [x] of L.orbit) for (const g of L.gens) {
        const y = g[x];
        const sigma = permComp(permInv(L.trans.get(y)), permComp(g, L.trans.get(x)));
        queue.push([i + 1, sigma]);
      }
    }
    pushSchreiers(0);
    let ops = 0;
    while (queue.length) {
      const [startLevel, h] = queue.shift();
      if (++ops > 20000000) throw new Error('ss ops guard');
      let cur = h, failLevel = -1;
      for (let l = startLevel; l < levels.length; l++) {
        const L = levels[l]; if (!L || L.base < 0) break;
        const y = cur[L.base];
        if (!L.orbit.has(y)) { failLevel = l; break; }
        cur = permComp(permInv(L.trans.get(y)), cur);
      }
      if (failLevel < 0 && permIsId(cur)) continue;
      const lv = failLevel < 0 ? levels.length : failLevel;
      while (levels.length < lv) levels.push(null);
      levels[lv] = buildLevel((levels[lv] && levels[lv].gens ? levels[lv].gens.slice() : []).concat([cur]));
      levels.length = lv + 1;
      for (let qi = queue.length - 1; qi >= 0; qi--) if (queue[qi][0] > lv + 1) queue.splice(qi, 1);
      pushSchreiers(lv);
    }
    let order = 1n;
    for (const L of levels) if (L && L.base >= 0) order = order * BigInt(L.orbit.size);
    return { order, levels: levels.filter((L) => L && L.base >= 0) };
  }
  const inGroup = (ss, g) => {
    let cur = g;
    for (const L of ss.levels) {
      const y = cur[L.base];
      if (!L.orbit.has(y)) return false;
      cur = permComp(permInv(L.trans.get(y)), cur);
    }
    return permIsId(cur);
  };
  // greedy reduction（期待位数 q^3(q^2-1) に到達したら打ち切り、最後に全 membership で完全性確認）
  const TARGET = BigInt(q) * BigInt(q) * BigInt(q) * (BigInt(q) * BigInt(q) - 1n);
  const red = []; let redOrder = 1n;
  for (const g of allLoc) {
    if (redOrder === TARGET) break;
    if (red.some((h) => h === g)) continue;
    const cand = red.concat([g]);
    const o = ssOrder(cand);
    if (o > redOrder) { red.push(g); redOrder = o; }
  }
  const ss = ssLevels(red);
  if (ss.order !== redOrder) throw new Error('ss rebuild order mismatch');
  let membOK = true;
  for (const g of allLoc) if (!inGroup(ss, g)) { membOK = false; break; }
  const GORD = redOrder;
  say('q=' + q + ' NH=' + NH + ' image order=' + redOrder + ' (target ' + TARGET + ' match=' + (redOrder === TARGET) + ') reduced gens=' + red.length + ' membership=' + (membOK ? 'ALL IN' : 'FAIL'));
  if (!membOK || redOrder !== TARGET) throw new Error('image group incomplete');

  // ---- part211 family index ----
  const CH = q * (q - 1) / 2;          // height pairs {h1<h2}
  const NP2 = (ND - 1) * (ND - 2) / 2; // singleton direction pairs excluding A
  const TOTAL = ND * CH * NP2 * q * q;
  say('part211 total=' + TOTAL + ' = (q+1)*C(q,2)*C(q+1-1,2)*q^2 expected ' + ((q + 1) * CH * NP2 * q * q));
  const hpId = (h1, h2) => (h2 * (h2 - 1)) / 2 + h1;   // h1<h2
  // others[A] = direction indices excluding A
  const others = [];
  for (let A = 0; A < ND; A++) { const o = []; for (let d = 0; d < ND; d++) if (d !== A) o.push(d); others.push(o); }
  const rank = (A, hpid, dp2, k, m) => ((A * CH + hpid) * NP2 + dp2) * q * q + k * q + m;
  function unrank(r) {
    const m = r % q; r = (r / q) | 0;
    const k = r % q; r = (r / q) | 0;
    const dp2 = r % NP2; r = (r / NP2) | 0;
    const hpid = r % CH; r = (r / CH) | 0;
    const A = r;
    return { A, hpid, dp2, k, m };
  }
  function hpUn(id) { let hh = 1; while (((hh + 1) * hh) / 2 <= id) hh++; return [id - (hh * (hh - 1)) / 2, hh]; }
  function dp2Un(A, id) { let j = 1; while (((j + 1) * j) / 2 <= id) j++; const i = id - (j * (j - 1)) / 2; return [others[A][i], others[A][j]]; }

  // 4 local points -> family rank（非 part211 なら -1）
  const rfp = new Int32Array(4);
  function rankFromPts(a, b, c, d) {
    rfp[0] = a; rfp[1] = b; rfp[2] = c; rfp[3] = d;
    rfp.sort();
    const dd = [dirOf(rfp[0]), dirOf(rfp[1]), dirOf(rfp[2]), dirOf(rfp[3])];
    // doubled dir: find i<j with dd[i]==dd[j]
    let A = -1, i1 = -1, i2 = -1;
    for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) if (dd[i] === dd[j]) { A = dd[i]; i1 = i; i2 = j; break; }
    if (A < 0) return -1;
    const h1 = hOf(rfp[i1]), h2 = hOf(rfp[i2]);
    const singles = [];
    for (let i = 0; i < 4; i++) if (i !== i1 && i !== i2) singles.push(rfp[i]);
    const dB = dirOf(singles[0]), dC = dirOf(singles[1]);
    const k = hOf(singles[0]), m = hOf(singles[1]);
    if (dB === dC) return -1;
    if (dB === A || dC === A) return -1;
    const oA = others[A];
    const bi = oA.indexOf(dB), ci = oA.indexOf(dC);
    const i0 = Math.min(bi, ci), j0 = Math.max(bi, ci);
    const dp2 = (j0 * (j0 - 1)) / 2 + i0;
    return rank(A, hpId(Math.min(h1, h2), Math.max(h1, h2)), dp2, k, m);
  }

  // ---- BFS orbit decomposition over the family ----
  const orbitId = new Int32Array(TOTAL).fill(-1);
  const repsList = [];
  let oid = 0;
  const stackPts = new Int32Array(4 * 500000);
  const stackRnk = new Int32Array(500000);
  const outPts = new Int32Array(4);
  for (let s0 = 0; s0 < TOTAL; s0++) {
    if (orbitId[s0] >= 0) continue;
    let sp = 0;
    const u = unrank(s0);
    const [h1, h2] = hpUn(u.hpid); const [B, C] = dp2Un(u.A, u.dp2);
    const pA1 = u.A * q + h1, pA2 = u.A * q + h2, pB = B * q + u.k, pC = C * q + u.m;
    stackPts[0] = pA1; stackPts[1] = pA2; stackPts[2] = pB; stackPts[3] = pC; stackRnk[0] = s0;
    sp = 1;
    orbitId[s0] = oid;
    let count = 0;
    while (sp) {
      sp--;
      const base = sp * 4;
      const r = stackRnk[sp];
      count++;
      const a = stackPts[base], b = stackPts[base + 1], c = stackPts[base + 2], d = stackPts[base + 3];
      for (let gi = 0; gi < red.length; gi++) {
        const g = red[gi];
        outPts[0] = g[a]; outPts[1] = g[b]; outPts[2] = g[c]; outPts[3] = g[d];
        const nid = rankFromPts(outPts[0], outPts[1], outPts[2], outPts[3]);
        if (nid < 0) throw new Error('left part211 family! pts ' + outPts.join(','));
        if (orbitId[nid] < 0) {
          orbitId[nid] = oid;
          const nb = sp * 4;
          stackPts[nb] = outPts[0]; stackPts[nb + 1] = outPts[1]; stackPts[nb + 2] = outPts[2]; stackPts[nb + 3] = outPts[3];
          stackRnk[sp] = nid;
          sp++;
        }
      }
    }
    repsList.push({ pts: [pA1, pA2, pB, pC], size: count, id: oid });
    oid++;
  }
  const nOrb = repsList.length;
  const sum = repsList.reduce((s, R) => s + R.size, 0);
  say('part211 orbits=' + nOrb + ' sum=' + sum + ' match=' + (sum === TOTAL));
  let stabOK = true;
  for (const R of repsList) if (GORD % BigInt(R.size) !== 0n) { stabOK = false; say('SIZE FAIL orbit ' + R.id); }
  say('all sizes divide image order: ' + stabOK);

  // ---- invariants ----
  const Dd = (x, y) => sub(mul(dirs[x][0], dirs[y][1]), mul(dirs[x][1], dirs[y][0]));
  // per-set refined invariant from 4 local points (a,b,c,d)
  const tmp4 = new Int32Array(4);
  function refinedOf(a, b, c, d) {
    tmp4[0] = a; tmp4[1] = b; tmp4[2] = c; tmp4[3] = d; tmp4.sort();
    const dd = [dirOf(tmp4[0]), dirOf(tmp4[1]), dirOf(tmp4[2]), dirOf(tmp4[3])];
    let i1 = -1, i2 = -1, A = -1;
    for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) if (dd[i] === dd[j]) { A = dd[i]; i1 = i; i2 = j; break; }
    if (A < 0) throw new Error('no doubled dir');
    const h1 = hOf(tmp4[i1]), h2 = hOf(tmp4[i2]);
    // singletons sorted by local index (tmp4 already sorted)
    const s1 = (i1 === 0 || i1 === 1) ? tmp4[2] : tmp4[0]; // fallback; compute properly below
    // proper: collect the two non-pair indices
    const idxs = [];
    for (let i = 0; i < 4; i++) if (i !== i1 && i !== i2) idxs.push(i);
    const P = tmp4[idxs[0]], Q = tmp4[idxs[1]];
    const B = dirOf(P), C = dirOf(Q), k = hOf(P), m = hOf(Q);
    const Dab = Dd(A, B), Dbc = Dd(B, C), Dca = Dd(C, A);
    const Dprod = mul(mul(Dab, Dbc), Dca);
    const T1 = add(add(mul(h1, Dbc), mul(k, Dca)), mul(m, Dab));
    const T2 = add(add(mul(h2, Dbc), mul(k, Dca)), mul(m, Dab));
    const I1 = T1 === 0 ? 0 : div(mul(T1, T1), Dprod);
    const I2 = T2 === 0 ? 0 : div(mul(T2, T2), Dprod);
    const nu = (T1 === 0 || T2 === 0) ? 0 : div(mul(T1, T2), Dprod);
    // intrinsic canonical form: (I1,I2,nu) under
    //   singleton-swap relabeling: (I1,I2,nu) -> (-I1,-I2,-nu)
    //   pair-point swap:         (I1,I2,nu) -> (I2,I1,nu)
    // canonical key = lex-min of the <=4 variants (as strings over the field labels)
    const nz = (x) => (x === 0 ? 0 : negT[x]);
    const vs = [
      [I1, I2, nu],
      [nz(I1), nz(I2), nz(nu)],
      [I2, I1, nu],
      [nz(I2), nz(I1), nz(nu)],
    ];
    const strs = vs.map((v) => v.join(','));
    const can = strs.reduce((a, b) => (a < b ? a : b));
    return { I1, I2, nu, can, T1, T2, Dprod };
  }
  const rk = (R) => R.can;

  // purity: refined invariant constant on each orbit
  let purityOK = true;
  const orbRef = new Map(); // oid -> refined key string of rep
  for (const R of repsList) {
    const rf = refinedOf(R.pts[0], R.pts[1], R.pts[2], R.pts[3]);
    orbRef.set(R.id, rk(rf));
  }
  // walk all sets
  {
    const cur = new Int32Array(4);
    for (let s0 = 0; s0 < TOTAL; s0++) {
      const u = unrank(s0);
      const [h1, h2] = hpUn(u.hpid); const [B, C] = dp2Un(u.A, u.dp2);
      cur[0] = u.A * q + h1; cur[1] = u.A * q + h2; cur[2] = B * q + u.k; cur[3] = C * q + u.m;
      const rf = refinedOf(cur[0], cur[1], cur[2], cur[3]);
      if (rk(rf) !== orbRef.get(orbitId[s0])) {
        purityOK = false;
        say('PURITY FAIL at set ' + s0 + ' orbit ' + orbitId[s0] + ' ref=' + rk(rf) + ' expected=' + orbRef.get(orbitId[s0]));
        break;
      }
    }
  }
  say('refined purity (' + '{I1,I2} exact + nu): ' + purityOK);

  // completeness: distinct orbits -> distinct refined keys
  const byRef = new Map();
  for (const R of repsList) {
    const key = orbRef.get(R.id);
    if (!byRef.has(key)) byRef.set(key, []);
    byRef.get(key).push(R.id);
  }
  let complete = byRef.size === nOrb;
  say('refined keys=' + byRef.size + ' orbits=' + nOrb + ' COMPLETE=' + complete);
  if (!complete) {
    for (const [key, ids] of byRef) if (ids.length > 1) say('  SPLIT refined key [' + key + '] orbits=' + ids.join(','));
  }

  // ---- w64-style key per orbit rep (for mapping back to w64 keys) ----
  const sameDir = (a, b) => dirOf(a) === dirOf(b);
  const det3h = (A, B, C) => {
    const a0 = dirs[dirOf(A)][0], a2 = dirs[dirOf(A)][1], a3 = hOf(A);
    const b0 = dirs[dirOf(B)][0], b2 = dirs[dirOf(B)][1], b3 = hOf(B);
    const c0 = dirs[dirOf(C)][0], c2 = dirs[dirOf(C)][1], c3 = hOf(C);
    return add(add(mul(a0, sub(mul(b2, c3), mul(b3, c2))), mul(a2, sub(mul(b3, c0), mul(b0, c3)))), mul(a3, sub(mul(b0, c2), mul(b2, c0))));
  };
  const SQ = new Uint8Array(q); for (let x = 1; x < q; x++) SQ[mul(x, x)] = 1;
  const isQR = (x) => SQ[x] === 1;
  const anam = (r) => [r, div(1, r), sub(1, r), div(r, sub(r, 1)), div(1, sub(1, r)), div(sub(r, 1), r)];
  function f5class(h1, h2, h3) {
    const hs = [h1, h2, h3]; const cand = [];
    for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) for (let c = 0; c < 3; c++) {
      if (a === b || b === c || a === c) continue;
      const d1 = sub(hs[b], hs[a]), d2 = sub(hs[c], hs[a]);
      if (d1 === 0) continue;
      const r = div(d2, d1);
      if (r === 0 || r === 1) continue;
      for (const v of anam(r)) if (v !== 0 && v !== 1) cand.push(v);
    }
    return Math.min(...cand);
  }
  function family(a, b, c) {
    const sd = [sameDir(a, b), sameDir(a, c), sameDir(b, c)];
    const nSame = sd.filter((x) => x).length;
    if (nSame === 0) return det3h(a, b, c) === 0 ? 6 : 1;
    if (nSame === 1) return 2;
    if (nSame === 3) return 5;
    throw new Error('nSame=2');
  }
  function tripleClass(a, b, c) {
    const f = family(a, b, c);
    const Dxy2 = (x, y) => sub(mul(dirs[dirOf(x)][0], dirs[dirOf(y)][1]), mul(dirs[dirOf(x)][1], dirs[dirOf(y)][0]));
    if (f === 1) {
      const Dab = Dxy2(a, b), Dbc = Dxy2(b, c), Dca = Dxy2(c, a);
      const Th = add(add(mul(hOf(a), Dbc), mul(hOf(b), Dca)), mul(hOf(c), Dab));
      const I = div(mul(Th, Th), mul(mul(Dab, Dbc), Dca));
      return 'F1c' + Math.min(I, neg(I));
    }
    if (f === 5) return 'F5a' + f5class(hOf(a), hOf(b), hOf(c));
    if (f === 6) { if (q % 2 === 1 && q % 4 === 1) { const D = mul(mul(sub(mul(dirs[dirOf(a)][0], dirs[dirOf(b)][1]), mul(dirs[dirOf(a)][1], dirs[dirOf(b)][0])), sub(mul(dirs[dirOf(b)][0], dirs[dirOf(c)][1]), mul(dirs[dirOf(b)][1], dirs[dirOf(c)][0]))), sub(mul(dirs[dirOf(c)][0], dirs[dirOf(a)][1]), mul(dirs[dirOf(c)][1], dirs[dirOf(a)][0]))); return 'F6' + (isQR(D) ? 'P' : 'N'); } return 'F6x'; }
    return 'F' + f + 'x';
  }
  function w64keyOf(pts) {
    const cls = [];
    for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) for (let k = j + 1; k < 4; k++) cls.push(tripleClass(pts[i], pts[j], pts[k]));
    cls.sort();
    let qf = '';
    if (cls.filter((c) => c.startsWith('F1c')).length === 2) {
      // chiTT = chi(Tx*Ty)
      const dcount = {};
      for (const x of pts) { const d = dirOf(x); dcount[d] = (dcount[d] || 0) + 1; }
      const dd = Object.keys(dcount).filter((d) => dcount[d] === 2).map((d) => +d);
      const A = dd[0];
      const xs = pts.filter((p) => dirOf(p) === A).sort((x, y) => x - y);
      const st = pts.filter((p) => dirOf(p) !== A).sort((x, y) => x - y);
      const Th = (x, y, z) => { const Dxy2 = (u, w) => sub(mul(dirs[dirOf(u)][0], dirs[dirOf(w)][1]), mul(dirs[dirOf(u)][1], dirs[dirOf(w)][0])); return add(add(mul(hOf(x), Dxy2(y, z)), mul(hOf(y), Dxy2(z, x))), mul(hOf(z), Dxy2(x, y))); };
      const Tx = Th(xs[0], st[0], st[1]), Ty = Th(xs[1], st[0], st[1]);
      qf = '|chiTT_' + (isQR(mul(Tx, Ty)) ? 'P' : 'N');
    }
    return 'p0|part211|' + cls.join(',') + qf;
  }
  // report: orbit table with w64 key + refined key
  const byW64 = new Map();
  for (const R of repsList) {
    const w64k = w64keyOf(R.pts);
    R.w64 = w64k; R.stab = GORD / BigInt(R.size);
    if (!byW64.has(w64k)) byW64.set(w64k, []);
    byW64.get(w64k).push(R);
  }
  say('');
  say('orbit | size | stab | w64key || refined {I1,I2},nu');
  for (const R of repsList) {
    say(R.id + ' | ' + R.size + ' | ' + R.stab + ' | ' + R.w64 + ' || {' + orbRef.get(R.id) + '}');
  }
  say('');
  say('w64 key groups: ' + byW64.size + ' (residual splits: ' + [...byW64.values()].filter((v) => v.length > 1).length + ' groups)');
  // cross-check: distinct orbits with same w64 key must have distinct refined keys (this is the completeness that matters)
  let resolvedAll = true;
  for (const [k, Rs] of byW64) {
    if (Rs.length > 1) {
      const rks = new Set(Rs.map((R) => orbRef.get(R.id)));
      if (rks.size !== Rs.length) { resolvedAll = false; say('UNRESOLVED w64 key ' + k + ': ' + Rs.length + ' orbits, ' + rks.size + ' refined keys'); }
    }
  }
  say('residual splits fully resolved by refined key: ' + resolvedAll);
}

const OUT = [];
const say = (s) => { OUT.push(s); console.log(s); };
run(qArg);
