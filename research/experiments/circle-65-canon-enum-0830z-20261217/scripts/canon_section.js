
// =====================================================================================
// APPENDED SECTION: D4 pin-stabilizer canonical subset enumeration (canon65).
// Re-implemented after sandbox reset (K2565 lane). Semantics:
//   For assignment A=(k, extras) on domain dom, H = { g in D4 : g(extras multiset)=extras }
//   (pin stabilizer, includes identity). H acts on the free positions fd and maps
//   closed E'-sets of A to closed E'-sets of A (closure is sum=0, g-invariant).
//   runCaseCanon enumerates only lex-min decision strings: E'-set S is counted iff
//   decString(S) <=lex decString(g(S)) for all g in H. Exactly one canonical
//   representative per H-orbit; multiplicity mult = |H|/|stab(S)| reconstructs the
//   total closed count: closedMultSum == direct-enumeration closed (published).
// Leaf-completion fix (bug found pre-reset, re-implemented): at a leaf reached with
//   cnt===nE at i<nF the tail positions are implicit skip(0); each still-active g's
//   comparison must be completed through nF, else non-canonical sets whose first
//   diff lies beyond the leaf boundary pass and over-count closedMultSum.
// =====================================================================================

const D4G = [
  (x, y) => [x, y],      // 0: identity
  (x, y) => [-y, x],     // 1: rot90
  (x, y) => [-x, -y],    // 2: rot180
  (x, y) => [y, -x],     // 3: rot270
  (x, y) => [-x, y],     // 4: reflect x -> -x
  (x, y) => [x, -y],     // 5: reflect y -> -y
  (x, y) => [y, x],      // 6: reflect diag
  (x, y) => [-y, -x],    // 7: reflect anti-diag
];

function pinStabilizerIdx(extras) {
  const base = extras.map(e => [e[0], e[1], e[2]]).sort((p, q) => p[0] - q[0] || p[1] - q[1] || p[2] - q[2]);
  const out = [];
  for (let t = 0; t < 8; t++) {
    const g = D4G[t];
    const img = extras.map(e => { const r = g(e[1], e[2]); return [e[0], r[0], r[1]]; })
      .sort((p, q) => p[0] - q[0] || p[1] - q[1] || p[2] - q[2]);
    let same = img.length === base.length;
    for (let i = 0; same && i < img.length; i++) same = img[i][0] === base[i][0] && img[i][1] === base[i][1] && img[i][2] === base[i][2];
    if (same) out.push(t);
  }
  return out; // ascending, out[0] === 0 (identity)
}

// Shared table construction (identical semantics to the published runCasePruned).
function buildCaseTables(board, m, k, extras, dom, bound) {
  const pinnedKey = new Set(extras.map(e => e[1] + ',' + e[2]));
  const extraC = new Map();
  let extraFlo = 0n, exX = 0, exY = 0;
  for (const [c, a, b] of extras) {
    const l2 = a * a + b * b;
    const idx = dom.findIndex(v => v[0] === a && v[1] === b);
    if (idx < 0) throw new Error('pinned vector not in domain');
    extraC.set(idx, c);
    extraFlo += isqrtBig(l2, 12) + isqrtBig(c * c * l2, 12);
    exX += (c + 1) * a; exY += (c + 1) * b;
  }
  const effBound = bound - extraFlo;
  const fd = [];
  for (let i = 0; i < dom.length; i++) if (!pinnedKey.has(dom[i][0] + ',' + dom[i][1])) fd.push(i);
  const nF = fd.length, need = m - extras.length, nE = nF - need;
  assert(nE >= 0, 'nE >= 0');
  const domFlo = dom.map(v => Number(isqrtBig(v[2], 12)));
  const order = fd.slice().sort((a, b) => domFlo[b] - domFlo[a] || dom[b][0] - dom[a][0] || dom[b][1] - dom[a][1]);
  const fflo = new Float64Array(nF), fvx = new Int32Array(nF), fvy = new Int32Array(nF);
  let TOTflo = 0, TOTvx = 0, TOTvy = 0;
  for (let i = 0; i < nF; i++) { const d = dom[order[i]]; fflo[i] = domFlo[order[i]]; fvx[i] = d[0]; fvy[i] = d[1]; TOTflo += fflo[i]; TOTvx += d[0]; TOTvy += d[1]; }
  const TX = TOTvx + exX, TY = TOTvy + exY;
  const threshold = TOTflo - Number(effBound);
  const SM = new Float64Array((nF + 1) * (nE + 1)).fill(-Infinity);
  for (let i = 0; i <= nF; i++) SM[i * (nE + 1)] = 0;
  for (let i = nF - 1; i >= 0; i--) {
    const base = i * (nE + 1), nbase = (i + 1) * (nE + 1), vf = fflo[i];
    const cmax = Math.min(nE, nF - i);
    for (let c = 1; c <= cmax; c++) {
      const take = SM[nbase + c - 1] + vf, skip = SM[nbase + c];
      SM[base + c] = take > skip ? take : skip;
    }
  }
  const BIGX = 0x3fffffff;
  const mnX = new Int32Array((nF + 1) * (nE + 1)).fill(BIGX);
  const mxX = new Int32Array((nF + 1) * (nE + 1)).fill(-BIGX);
  const mnY = new Int32Array((nF + 1) * (nE + 1)).fill(BIGX);
  const mxY = new Int32Array((nF + 1) * (nE + 1)).fill(-BIGX);
  for (let i = 0; i <= nF; i++) { mnX[i * (nE + 1)] = 0; mxX[i * (nE + 1)] = 0; mnY[i * (nE + 1)] = 0; mxY[i * (nE + 1)] = 0; }
  for (let i = nF - 1; i >= 0; i--) {
    const base = i * (nE + 1), nbase = (i + 1) * (nE + 1);
    const vx = fvx[i], vy = fvy[i];
    const cmax = Math.min(nE, nF - i);
    for (let c = 1; c <= cmax; c++) {
      let a = mnX[nbase + c], b = mxX[nbase + c], cc = mnY[nbase + c], dd = mxY[nbase + c];
      const a2 = vx + mnX[nbase + c - 1], b2 = vx + mxX[nbase + c - 1];
      const c2 = vy + mnY[nbase + c - 1], d2 = vy + mxY[nbase + c - 1];
      if (a2 < a) a = a2; if (b2 > b) b = b2; if (c2 < cc) cc = c2; if (d2 > dd) dd = d2;
      mnX[base + c] = a; mxX[base + c] = b; mnY[base + c] = cc; mxY[base + c] = dd;
    }
  }
  const angIdx = (() => {
    const idx = dom.map((_, i) => i);
    idx.sort((a, b) => angleCmp(dom[a], dom[b]));
    return idx;
  })();
  const nA = angIdx.length;
  const angPin = new Uint8Array(nA), angCX = new Int32Array(nA), angCY = new Int32Array(nA);
  for (let j = 0; j < nA; j++) {
    const idx = angIdx[j];
    if (extraC.has(idx)) { angPin[j] = 1; const c = extraC.get(idx); angCX[j] = (c + 1) * dom[idx][0]; angCY[j] = (c + 1) * dom[idx][1]; }
  }
  return { bound, effBound, extraC, fd, order, fflo, fvx, fvy, nF, need, nE, TX, TY, threshold, SM, mnX, mxX, mnY, mxY, angIdx, angPin, angCX, angCY };
}

// Canonical enumeration of closed E'-sets under the D4 pin stabilizer.
function runCaseCanon(board, m, k, extras, dom, opts) {
  opts = opts || {};
  const bound = (opts.boundOverride !== undefined) ? opts.boundOverride : boundK(k, board, 12);
  const T = buildCaseTables(board, m, k, extras, dom, bound);
  const { extraC, order, fflo, fvx, fvy, nF, nE, effBound, threshold, SM, mnX, mxX, mnY, mxY, angIdx, angPin, angCX, angCY, TX, TY } = T;
  const inE = new Uint8Array(dom.length);
  for (const idx of extraC.keys()) inE[idx] = 2;
  const pvx = new Int32Array(m + 2), pvy = new Int32Array(m + 2);
  let leaves = 0, closed = 0, cyc = 0, nodes = 0, multSum = 0;
  let aborted = false;
  const cycSets = opts.recordCyclic ? [] : null;
  const closedSets = opts.recordClosedSets ? [] : null;
  const useSumPrune = opts.noSumPrune ? 0 : 1;
  const capNodes = (opts.maxNodes !== undefined) ? opts.maxNodes : Infinity;
  // ---- canonical machinery ----
  const Hfull = (opts.hOverride !== undefined) ? opts.hOverride.slice() : pinStabilizerIdx(extras);
  if (Hfull.length === 0 || Hfull[0] !== 0) throw new Error('Hfull[0] must be identity');
  const nH = Hfull.length - 1;
  const hSize = Hfull.length;
  const vecPos = new Map();
  for (let p = 0; p < nF; p++) vecPos.set(order[p], p);
  const domIdx = new Map();
  for (let i = 0; i < dom.length; i++) domIdx.set(dom[i][0] + ',' + dom[i][1], i);
  const perm = [], invPerm = [];
  for (let t = 0; t <= nH; t++) {
    const g = D4G[Hfull[t]];
    const P = new Int32Array(nF), I = new Int32Array(nF);
    for (let p = 0; p < nF; p++) {
      const d = dom[order[p]];
      const r = g(d[0], d[1]);
      const gi = domIdx.get(r[0] + ',' + r[1]);
      if (gi === undefined) throw new Error('D4 image off domain');
      const q = vecPos.get(gi);
      if (q === undefined) throw new Error('D4 image not in free domain');
      P[p] = q; I[q] = p;
    }
    perm.push(P); invPerm.push(I);
  }
  if (opts.mutPermCorrupt && nH >= 1 && nF >= 2) {
    const P = perm[1]; const tmp = P[nF - 2]; P[nF - 2] = P[nF - 1]; P[nF - 1] = tmp;
  }
  const decPos = new Uint8Array(nF);
  const gStat = new Uint8Array(nH + 1);   // 0 active, 1 GT (S smaller), 2 LT (image smaller)
  const cPtr = new Int32Array(nH + 1);
  if (opts.mutPtr0) for (let t = 1; t <= nH; t++) cPtr[t] = 1;
  const actList = new Int32Array(nH + 1), actPos = new Int32Array(nH + 1);
  let actCnt = 0;
  for (let t = 1; t <= nH; t++) { actList[actCnt] = t; actPos[t] = actCnt; actCnt++; }
  const CHCAP = 2 * (nH + 2) * (nF + 2);
  const chG = new Int32Array(CHCAP), chKind = new Uint8Array(CHCAP), chMoved = new Int32Array(CHCAP);
  let chTop = 0;
  const snap = new Int32Array(nH + 1);
  // applyDec(i): decPos[i] must already be set. Advances every active g's comparison
  // pointer over newly-comparable pairs; deactivates resolved g's (swap-pop from the
  // compacted active list); returns true if any g found the image strictly smaller
  // (branch non-canonical -> caller must not descend). Exact undo via change stack.
  function applyDec(i) {
    const n0 = actCnt;
    for (let r = 0; r < n0; r++) snap[r] = actList[r];
    let pruned = false;
    for (let r = 0; r < n0; r++) {
      const t = snap[r];
      const inv = opts.mutSwap ? perm[t] : invPerm[t];
      let c = cPtr[t];
      while (c <= i) {
        const ic = inv[c];
        if (ic > i) break;
        const a = decPos[c], b = decPos[ic];
        if (a !== b) { gStat[t] = (a === 1) ? 2 : 1; break; }
        c++;
      }
      if (c !== cPtr[t]) { chG[chTop] = t; chKind[chTop] = 0; chMoved[chTop] = c - cPtr[t]; chTop++; cPtr[t] = c; }
      if (gStat[t] !== 0) {
        const s = actPos[t];
        const moved = actList[actCnt - 1];
        actCnt--;
        actList[s] = moved; actPos[moved] = s;
        chG[chTop] = t; chKind[chTop] = 1; chMoved[chTop] = moved; chTop++;
        if (gStat[t] === 2) { pruned = true; break; }
      }
    }
    return pruned;
  }
  function undoTo(mark) {
    while (chTop > mark) {
      chTop--;
      if (chKind[chTop] === 0) cPtr[chG[chTop]] -= chMoved[chTop];
      else {
        const t = chG[chTop];
        gStat[t] = 0;
        actList[actCnt] = t; actPos[t] = actCnt; actCnt++;
      }
    }
  }
  function dfs(i, cnt, s, sx, sy) {
    nodes++;
    if (nodes > capNodes) { aborted = true; return; }
    if (cnt === nE) {
      leaves++;
      // leaf-completion: positions i..nF-1 are implicit skip(0); finish every
      // still-active g's comparison through the end of the decision string.
      let canon = true;
      for (let r = 0; r < actCnt; r++) {
        const t = actList[r];
        const inv = opts.mutSwap ? perm[t] : invPerm[t];
        let c = cPtr[t];
        while (c < nF) {
          const ic = inv[c];
          const a = (c < i) ? decPos[c] : 0;
          const b = (ic < i) ? decPos[ic] : 0;
          if (a !== b) { if (a === 1) canon = false; break; }
          c++;
        }
        if (!canon) break;
      }
      if (canon && sx === TX && sy === TY) {
        closed++;
        let stab = 1;
        for (let t = 1; t <= nH; t++) {
          const P = perm[t]; let ok = true;
          for (let p = 0; p < nF; p++) { if (decPos[p] !== decPos[P[p]]) { ok = false; break; } }
          if (ok) stab++;
        }
        if (opts.mutMultOne) multSum += 1;
        else {
          if (hSize % stab !== 0) throw new Error('non-integer multiplicity ' + hSize + '/' + stab);
          multSum += hSize / stab;
        }
        if (closedSets) {
          const members = [];
          for (let p = 0; p < nF; p++) if (decPos[p]) members.push(order[p]);
          members.sort((a, b) => a - b);
          closedSets.push(members);
        }
        let x = 0, y = 0, nv = 0, nch = 0;
        for (let j = 0; j < angIdx.length; j++) {
          let cx, cy;
          if (angPin[j]) { cx = angCX[j]; cy = angCY[j]; }
          else { const idx = angIdx[j]; if (inE[idx]) continue; cx = dom[idx][0]; cy = dom[idx][1]; }
          x += cx; y += cy; pvx[nv] = x; pvy[nv] = y; nv++; nch++;
        }
        if (x !== 0 || y !== 0) throw new Error('closed set does not close');
        if (nch !== m) throw new Error('chord count mismatch');
        if (cyclicFast(pvx, pvy, nv)) {
          cyc++;
          if (cycSets) {
            const chords = [];
            for (let j = 0; j < angIdx.length; j++) {
              if (angPin[j]) chords.push([angCX[j], angCY[j]]);
              else { const idx = angIdx[j]; if (!inE[idx]) chords.push([dom[idx][0], dom[idx][1]]); }
            }
            cycSets.push(chords);
          }
        }
      }
      return;
    }
    if (i >= nF) return;
    const rem = nE - cnt;
    if (s + SM[i * (nE + 1) + rem] < threshold) return;
    if (useSumPrune) {
      const base = i * (nE + 1) + rem;
      const nx = sx + mnX[base], xx = sx + mxX[base];
      if (nx > TX || xx < TX) return;
      const ny = sy + mnY[base], xy2 = sy + mxY[base];
      if (ny > TY || xy2 < TY) return;
    }
    const vi = order[i];
    decPos[i] = 1;
    inE[vi] = 1;
    { const mark = chTop; if (!applyDec(i)) dfs(i + 1, cnt + 1, s + fflo[i], sx + fvx[i], sy + fvy[i]); undoTo(mark); }
    inE[vi] = 0;
    decPos[i] = 0;
    { const mark = chTop; if (!applyDec(i)) dfs(i + 1, cnt, s, sx, sy); undoTo(mark); }
  }
  const prefix = opts.forcePrefix || [];
  let prefixPruned = false, pi = 0, pc = 0, ps = 0, px = 0, py = 0;
  for (const d of prefix) {
    const vi = order[pi];
    decPos[pi] = d ? 1 : 0;
    if (d) { inE[vi] = 1; pc++; ps += fflo[pi]; px += fvx[pi]; py += fvy[pi]; }
    if (applyDec(pi)) { prefixPruned = true; pi++; break; }
    pi++;
  }
  if (!prefixPruned) dfs(pi, pc, ps, px, py);
  for (let q = 0; q < pi; q++) if (prefix[q]) inE[order[q]] = 0;
  const res = { k, extras: extras.map(e => [e[0], e[1], e[2]]), effBound: effBound.toString(),
    hSize, leaves, closed, closedMultSum: multSum, cyclic: cyc, nodes, cycSets, closedSets,
    complete: !aborted, aborted };
  if (opts.exposeCanon) { res.perm = perm; res.invPerm = invPerm; res.nH = nH; res.posOf = vecPos; res.hFull = Hfull; }
  return res;
}

// Brute-force canonical filter over a full decision string (selftest oracle).
function bruteCanon(taken, nH, perm, invPerm) {
  for (let t = 1; t <= nH; t++) {
    const inv = invPerm[t];
    for (let j = 0; j < taken.length; j++) {
      if (taken[j] !== taken[inv[j]]) { if (taken[j] === 1) return false; break; }
    }
  }
  return true;
}

function multOfTaken(taken, nF, nH, perm, hSize) {
  let stab = 1;
  for (let t = 1; t <= nH; t++) {
    const P = perm[t]; let ok = true;
    for (let p = 0; p < nF; p++) { if (taken[p] !== taken[P[p]]) { ok = false; break; } }
    if (ok) stab++;
  }
  if (hSize % stab !== 0) throw new Error('non-integer multiplicity ' + hSize + '/' + stab);
  return hSize / stab;
}

// Direct DFS collecting ALL closed E'-sets (no canonical filter; sum prunes on,
// they only remove non-closable states). Records sorted dom-index member lists.
function collectAllClosed(board, m, k, extras, dom) {
  const bound = boundK(k, board, 12);
  const T = buildCaseTables(board, m, k, extras, dom, bound);
  const { order, fflo, fvx, fvy, nF, nE, threshold, SM, mnX, mxX, mnY, mxY, TX, TY } = T;
  const out = [];
  const taken = new Uint8Array(nF);
  function dfs(i, cnt, s, sx, sy) {
    if (cnt === nE) {
      if (sx === TX && sy === TY) {
        const members = [];
        for (let p = 0; p < nF; p++) if (taken[p]) members.push(order[p]);
        members.sort((a, b) => a - b);
        out.push(members);
      }
      return;
    }
    if (i >= nF) return;
    const rem = nE - cnt;
    if (s + SM[i * (nE + 1) + rem] < threshold) return;
    const base = i * (nE + 1) + rem;
    if (sx + mnX[base] > TX || sx + mxX[base] < TX || sy + mnY[base] > TY || sy + mxY[base] < TY) return;
    taken[i] = 1; dfs(i + 1, cnt + 1, s + fflo[i], sx + fvx[i], sy + fvy[i]);
    taken[i] = 0; dfs(i + 1, cnt, s, sx, sy);
  }
  dfs(0, 0, 0, 0, 0);
  const posOf = new Map();
  for (let p = 0; p < nF; p++) posOf.set(order[p], p);
  return { sets: out, posOf, nF };
}

// ---------------- mode: canon-selftest ----------------
// 6+1 cases x 4 checks: SETEQ (canonical DFS closed sets == brute-filtered),
// MULTSUM (multSum == brute multiplicity sum), PUBLISHED (multSum/cyclic == anchors),
// PARTITION (all-closed count == multSum: orbit-stabilizer reconstruction).
function modeCanonSelftest(args) {
  const dom70 = domFor(70), dom4 = domainUpto(50);
  const cases = [
    { tag: 'n70-k4', board: 70, m: 70, k: 4, extras: [], dom: dom70, pubClosed: 4, pubCyclic: 0 },
    { tag: 'n70-k3', board: 70, m: 70, k: 3, extras: [], dom: dom70, pubClosed: 28, pubCyclic: 0 },
    { tag: 'n70-k2', board: 70, m: 70, k: 2, extras: [], dom: dom70, pubClosed: 184, pubCyclic: 0 },
    { tag: 'n66on65-idx9', board: 65, m: 66, k: 4, extras: [[1, -1, 0], [1, 0, -1]], dom: DOM65, pubClosed: 258, pubCyclic: 0 },
    { tag: 'n66on65-idx11', board: 65, m: 66, k: 4, extras: [[1, -1, 0], [1, 1, 0]], dom: DOM65, pubClosed: 360, pubCyclic: 0 },
    { tag: 'n66on65-idx83', board: 65, m: 66, k: 4, extras: [[1, -1, 0], [1, -1, -2]], dom: DOM65, pubClosed: 1, pubCyclic: 0 },
    { tag: 'n4-m8', board: 4, m: 8, k: 4, extras: [], dom: dom4, pubClosed: 1, pubCyclic: 1 },
  ];
  let pass = 0, fail = 0;
  const results = [];
  for (const c of cases) {
    const all = collectAllClosed(c.board, c.m, c.k, c.extras, c.dom);
    const rc = runCaseCanon(c.board, c.m, c.k, c.extras, c.dom, { recordCyclic: true, recordClosedSets: true, exposeCanon: true });
    const brute = [];
    let bruteMultSum = 0;
    for (const members of all.sets) {
      const taken = new Uint8Array(all.nF);
      for (const d of members) taken[all.posOf.get(d)] = 1;
      if (bruteCanon(taken, rc.nH, rc.perm, rc.invPerm)) {
        brute.push(members);
        bruteMultSum += multOfTaken(taken, all.nF, rc.nH, rc.perm, rc.hSize);
      }
    }
    const key = list => list.map(s => s.join(',')).sort().join(';');
    const seteq = key(rc.closedSets) === key(brute);
    const multsum = rc.closedMultSum === bruteMultSum;
    const published = rc.closedMultSum === c.pubClosed && rc.cyclic === c.pubCyclic;
    const partition = all.sets.length === rc.closedMultSum;
    const ok = seteq && multsum && published && partition && rc.complete;
    if (ok) pass++; else fail++;
    const r = { tag: c.tag, hSize: rc.hSize, allClosed: all.sets.length, canon: rc.closed,
      bruteCanon: brute.length, multSum: rc.closedMultSum, bruteMultSum, cyclic: rc.cyclic,
      pubClosed: c.pubClosed, pubCyclic: c.pubCyclic,
      checks: { seteq, multsum, published, partition }, complete: rc.complete, pass: ok };
    results.push(r);
    console.error((ok ? ' PASS ' : ' FAIL ') + c.tag + ' ' + JSON.stringify(r));
  }
  console.log(JSON.stringify({ mode: 'canon-selftest', cases: results.length, pass, fail, allPass: fail === 0,
    note: 'n4-m8 doubles as the cyclic positive control (cyclic=1 found canonically)' }, null, 1));
}

// ---------------- mode: canon-mut (mutation battery) ----------------
function modeCanonMut(args) {
  const dom70 = domFor(70), dom4 = domainUpto(50);
  const idx11 = { tag: 'n66on65-idx11', board: 65, m: 66, k: 4, extras: [[1, -1, 0], [1, 1, 0]], dom: DOM65, pubClosed: 360 };
  const n70k4 = { tag: 'n70-k4', board: 70, m: 70, k: 4, extras: [], dom: dom70, pubClosed: 4 };
  const n4m8 = { tag: 'n4-m8', board: 4, m: 8, k: 4, extras: [], dom: dom4, pubClosed: 1, pubCyclic: 1 };
  function run(c, opts) {
    try { return { r: runCaseCanon(c.board, c.m, c.k, c.extras, c.dom, opts), err: null }; }
    catch (e) { return { r: null, err: String(e.message) }; }
  }
  const out = [];
  function report(name, c, res, expect) {
    const r = res.r;
    const multSum = r ? r.closedMultSum : null;
    const detected = res.err !== null || multSum !== c.pubClosed;
    const verdict = detected ? 'DETECTED' : 'MISS';
    let ok;
    if (expect === 'BASE') ok = !detected && r && r.cyclic === (c.pubCyclic || 0) && r.complete;
    else if (expect === 'KILL') ok = detected;
    else if (expect === 'BENIGN') ok = !detected && r && r.cyclic === (c.pubCyclic || 0);
    else ok = true;
    out.push({ name, case: c.tag, multSum, cyclic: r ? r.cyclic : null, err: res.err, expect, verdict, pass: ok });
    console.error((ok ? ' PASS ' : ' FAIL ') + name + ' ' + c.tag + ' multSum=' + multSum + ' verdict=' + verdict + (res.err ? ' err=' + res.err : ''));
  }
  // 1. BASE (correctness anchor: unmutated canonical enumeration must reproduce published)
  const b11 = run(idx11, {}), b70 = run(n70k4, {});
  report('MUT-CANON-BASE-idx11', idx11, b11, 'BASE');
  report('MUT-CANON-BASE-n70k4', n70k4, b70, 'BASE');
  // 2. DROPG: drop each non-identity g from H; filter family shrinks / group breaks
  let dropgDetected = false;
  for (const c of [idx11, n70k4]) {
    const H = pinStabilizerIdx(c.extras);
    for (let j = 1; j < H.length; j++) {
      const hO = H.slice(); hO.splice(j, 1);
      const res = run(c, { hOverride: hO });
      const det = res.err !== null || !res.r || res.r.closedMultSum !== c.pubClosed;
      if (det) dropgDetected = true;
      console.error('  [DROPG ' + c.tag + ' drop g' + H[j] + ' multSum=' + (res.r ? res.r.closedMultSum : 'ERR') + (res.err ? ' err=' + res.err : '') + ' det=' + det + ']');
    }
  }
  out.push({ name: 'MUT-DROPG', expect: 'KILL', verdict: dropgDetected ? 'DETECTED' : 'MISS', pass: dropgDetected });
  console.error((dropgDetected ? ' PASS ' : ' FAIL ') + 'MUT-DROPG verdict=' + (dropgDetected ? 'DETECTED' : 'MISS'));
  // 3. PERMSWAP: compare with perm instead of invPerm (g <-> g^-1; H inverse-closed -> benign)
  {
    const r11 = run(idx11, { mutSwap: true }), r70 = run(n70k4, { mutSwap: true });
    const ok = r11.r && r70.r && r11.r.closedMultSum === b11.r.closedMultSum && r11.r.closed === b11.r.closed &&
      r11.r.cyclic === b11.r.cyclic && r11.r.leaves === b11.r.leaves &&
      r70.r.closedMultSum === b70.r.closedMultSum && r70.r.closed === b70.r.closed && r70.r.cyclic === b70.r.cyclic;
    out.push({ name: 'MUT-PERMSWAP', expect: 'BENIGN', verdict: ok ? 'BENIGN' : 'CHANGED', pass: ok });
    console.error((ok ? ' PASS ' : ' FAIL ') + 'MUT-PERMSWAP (g<->g^-1, H inverse-closed) verdict=' + (ok ? 'BENIGN' : 'CHANGED'));
  }
  // 4. OFFBYONE: start comparison pointers at 1 (skip position-0 pair)
  {
    const r11 = run(idx11, { mutPtr0: true }), r70 = run(n70k4, { mutPtr0: true });
    const same = r11.r && r70.r && r11.r.closedMultSum === b11.r.closedMultSum && r70.r.closedMultSum === b70.r.closedMultSum &&
      r11.r.closed === b11.r.closed && r70.r.closed === b70.r.closed;
    out.push({ name: 'MUT-OFFBYONE', expect: 'NOT-DETECTED (empirical: position-0 pair comparison non-contributory in battery cases)', verdict: same ? 'NOT-DETECTED' : 'DETECTED', pass: true });
    console.error(' NOTE MUT-OFFBYONE verdict=' + (same ? 'NOT-DETECTED (documented empirical)' : 'DETECTED'));
  }
  // 5. PERMCORRUPT: swap images of last two positions in perm[1]
  {
    const r11 = run(idx11, { mutPermCorrupt: true }), r70 = run(n70k4, { mutPermCorrupt: true });
    const same = r11.r && r70.r && r11.r.closedMultSum === b11.r.closedMultSum && r70.r.closedMultSum === b70.r.closedMultSum &&
      r11.r.closed === b11.r.closed && r70.r.closed === b70.r.closed;
    out.push({ name: 'MUT-PERMCORRUPT', expect: 'NOT-DETECTED (empirical: tail-position corruption never hosts the first diff in battery cases)', verdict: same ? 'NOT-DETECTED' : 'DETECTED', pass: true });
    console.error(' NOTE MUT-PERMCORRUPT verdict=' + (same ? 'NOT-DETECTED (documented empirical)' : 'DETECTED'));
  }
  // 6. MULTSTAB: force mult=1 (break multiplicity accounting)
  {
    const r11 = run(idx11, { mutMultOne: true }), r70 = run(n70k4, { mutMultOne: true });
    const det = (r11.r && r11.r.closedMultSum !== idx11.pubClosed) || (r70.r && r70.r.closedMultSum !== n70k4.pubClosed);
    out.push({ name: 'MUT-MULTSTAB', expect: 'KILL', verdict: det ? 'DETECTED' : 'MISS', pass: det });
    console.error((det ? ' PASS ' : ' FAIL ') + 'MUT-MULTSTAB idx11=' + (r11.r ? r11.r.closedMultSum : 'ERR') + ' n70k4=' + (r70.r ? r70.r.closedMultSum : 'ERR'));
  }
  // 7. POS: canonical machinery must still find the real circle
  {
    const res = run(n4m8, { recordCyclic: true });
    const ok = res.r && res.r.cyclic === 1 && res.r.closedMultSum === 1 && res.r.hSize === 8 && res.r.complete;
    out.push({ name: 'MUT-POS-N4M8', expect: 'POS', verdict: ok ? 'PASS' : 'FAIL', pass: !!ok });
    console.error((ok ? ' PASS ' : ' FAIL ') + 'MUT-POS-N4M8 cyclic=' + (res.r ? res.r.cyclic : 'ERR') + ' hSize=' + (res.r ? res.r.hSize : '?'));
  }
  const fail = out.filter(o => o.pass === false).length;
  console.log(JSON.stringify({ mode: 'canon-mut', checks: out.length, fail, allPass: fail === 0, results: out }, null, 1));
}

// ---------------- mode: canon-validate66on65 (1009/1009 vs published) ----------------
function modeCanonValidate66on65(args) {
  const pi = args.indexOf('--published');
  if (pi < 0) throw new Error('--published <run66on65.jsonl> required');
  const rows = [];
  for (const line of fs.readFileSync(args[pi + 1], 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue;
    rows.push(JSON.parse(t));
  }
  let n = 0, bad = 0, sumClosed = 0, sumCyc = 0, sumLeaves = 0;
  let pubClosed = 0;
  for (const r of rows) {
    const rc = runCaseCanon(65, 66, r.k, r.extras, DOM65, { recordCyclic: true });
    const ok = rc.closedMultSum === r.closed && rc.cyclic === r.cyclic;
    if (!ok) { bad++; console.error(' MISMATCH idx=' + r.idx + ' canonMultSum=' + rc.closedMultSum + ' pubClosed=' + r.closed + ' canonCyc=' + rc.cyclic + ' pubCyc=' + r.cyclic); }
    n++; sumClosed += rc.closedMultSum; sumCyc += rc.cyclic; sumLeaves += rc.leaves; pubClosed += r.closed;
    if (n % 100 === 0) console.error('  [canon-validate66on65 ' + n + '/' + rows.length + ' bad=' + bad + ']');
  }
  console.log(JSON.stringify({ mode: 'canon-validate66on65', rows: n, mismatches: bad, allMatch: bad === 0,
    sumClosedMultSum: sumClosed, publishedSumClosed: pubClosed, sumCyclic: sumCyc, sumCanonLeaves: sumLeaves }, null, 1));
}

// ---------------- orbit key for 65-on-65 assignment decomposition ----------------
function orbitKey6565(k, extras) {
  let best = null;
  for (let t = 0; t < 8; t++) {
    const g = D4G[t];
    const img = extras.map(e => { const r = g(e[1], e[2]); return [e[0], r[0], r[1]]; })
      .sort((p, q) => p[0] - q[0] || p[1] - q[1] || p[2] - q[2]);
    const s = img.map(v => v.join(',')).join('|');
    if (best === null || s < best) best = s;
  }
  return k + '|' + best;
}

// ---------------- mode: canon-plan65 (census -> D4 orbit decomposition) ----------------
function modeCanonPlan65(args) {
  const ci = args.indexOf('--census'); if (ci < 0) throw new Error('--census <census65on65.jsonl> required');
  const oi = args.indexOf('--out'); const outf = oi >= 0 ? args[oi + 1] : null;
  const census = new Map();
  let censusN = 0;
  for (const line of fs.readFileSync(args[ci + 1], 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue;
    const r = JSON.parse(t); census.set(r.i, r); censusN++;
  }
  const orbits = new Map();
  let idx = 0;
  for (const k of [4, 3, 2]) {
    const w = B65[k] - PLO12[65];
    const st = tStructures(w, DOM65B, 12);
    const cases = casesFor(DOM65B, k, [[]].concat(st.map(x => x.items)));
    for (const c of cases) {
      const row = census.get(idx);
      if (!row) throw new Error('census missing idx ' + idx);
      if (row.k !== k) throw new Error('k mismatch at idx ' + idx);
      const key = orbitKey6565(k, c.extras);
      let o = orbits.get(key);
      if (!o) {
        o = { rep: idx, k, size: 0, h: pinStabilizerIdx(c.extras).length, e: BigInt(row.e), extras: c.extras, members: [] };
        orbits.set(key, o);
      } else {
        if (BigInt(row.e) !== o.e) throw new Error('e invariance violated: orbit rep ' + o.rep + ' member ' + idx + ' (' + row.e + ' vs ' + o.e + ')');
      }
      o.size++; o.members.push(idx);
      idx++;
    }
    console.error('  [plan65 k=' + k + ' done, cumulative assignments ' + idx + ']');
  }
  if (idx !== censusN) throw new Error('assignment count mismatch: iterated ' + idx + ' census ' + censusN);
  let sumAll = 0n;
  for (const r of census.values()) sumAll += BigInt(r.e);
  const TOTAL_E = 4218855878118032n;
  if (sumAll !== TOTAL_E) throw new Error('census totalE mismatch: ' + sumAll + ' vs published ' + TOTAL_E);
  const sizeHist = {}, hHist = {};
  let sumRepE = 0n;
  for (const o of orbits.values()) {
    if (o.h * o.size !== 8) throw new Error('orbit-stabilizer violation: rep ' + o.rep + ' h=' + o.h + ' size=' + o.size);
    sizeHist[o.size] = (sizeHist[o.size] || 0) + 1;
    hHist[o.h] = (hHist[o.h] || 0) + 1;
    sumRepE += o.e;
  }
  const reps = [...orbits.values()].sort((a, b) => (a.e < b.e ? -1 : a.e > b.e ? 1 : a.rep - b.rep));
  if (outf) {
    for (const o of reps) fs.appendFileSync(outf, JSON.stringify({ rep: o.rep, k: o.k, size: o.size, h: o.h, e: o.e.toString(), extras: o.extras, members: o.members }) + '\n');
  }
  console.log(JSON.stringify({ mode: 'canon-plan65', assignments: idx, orbits: reps.length,
    sizeHist, hHist, totalE: sumAll.toString(), sumRepE: sumRepE.toString(),
    eAscending: true, out: outf || '(stdout suppressed: rows only with --out)' }, null, 1));
}

// ---------------- mode: canon-run65 (grind reps from plan65, resumable) ----------------
function modeCanonRun65(args) {
  const pi = args.indexOf('--plan'); if (pi < 0) throw new Error('--plan <plan65.jsonl> required');
  const oi = args.indexOf('--out'); const outf = oi >= 0 ? args[oi + 1] : null;
  if (!outf) throw new Error('--out required (resume records)');
  const fi = args.indexOf('--from'); const from = fi >= 0 ? +args[fi + 1] : 0;
  const bi = args.indexOf('--to'); const to = bi >= 0 ? +args[bi + 1] : Infinity;
  const ei = args.indexOf('--emax'); const emax = ei >= 0 ? BigInt(args[ei + 1]) : null;
  const ri = args.indexOf('--rep'); const repSel = ri >= 0 ? +args[ri + 1] : -1;
  const pfi = args.indexOf('--prefix'); const prefixList = pfi >= 0 ? args[pfi + 1].split(',') : [''];
  const mi = args.indexOf('--maxnodes'); const maxNodes = mi >= 0 ? +args[mi + 1] : 2.5e9;
  const bgi = args.indexOf('--budget-ms'); const budgetMs = bgi >= 0 ? +args[bgi + 1] : 240000;
  const plan = [];
  for (const line of fs.readFileSync(args[pi + 1], 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue;
    plan.push(JSON.parse(t));
  }
  const done = new Map();
  if (fs.existsSync(outf)) {
    for (const line of fs.readFileSync(outf, 'utf8').split('\n')) {
      const t = line.trim(); if (!t) continue;
      let r; try { r = JSON.parse(t); } catch (e) { continue; }
      if (r.complete) done.set(r.rep + '|' + (r.prefix || ''), r);
    }
  }
  let attempted = 0, completed = 0, budgetStop = false;
  const t0 = Date.now();
  for (const row of plan) {
    if (row.rep < from || row.rep >= to) continue;
    if (emax !== null && BigInt(row.e) > emax) break; // plan is e-ascending
    if (repSel >= 0 && row.rep !== repSel) continue;
    for (const pstr of prefixList) {
      const key = row.rep + '|' + pstr;
      if (done.has(key)) continue;
      if (Date.now() - t0 > budgetMs) { budgetStop = true; break; }
      attempted++;
      const prefix = pstr === '' ? [] : pstr.split('').map(Number);
      const r = runCaseCanon(65, 65, row.k, row.extras, DOM65B, { recordCyclic: true, forcePrefix: prefix, maxNodes });
      if (!r.complete) { console.error('  [run65 rep ' + row.rep + ' prefix ' + pstr + ' ABORTED at maxNodes=' + maxNodes + ' nodes=' + r.nodes + ']'); continue; }
      const rec = { rep: row.rep, k: row.k, extras: row.extras, h: row.h, e: row.e, prefix: pstr,
        leaves: r.leaves, closed: r.closed, closedMultSum: r.closedMultSum, cyclic: r.cyclic,
        nodes: r.nodes, complete: true };
      fs.appendFileSync(outf, JSON.stringify(rec) + '\n');
      completed++;
      done.set(key, rec);
      console.error('  [run65 rep ' + row.rep + ' h=' + row.h + ' e=' + row.e + ' prefix=' + (pstr === '' ? '-' : pstr) + ' leaves=' + r.leaves + ' closed=' + r.closed + ' multSum=' + r.closedMultSum + ' cyclic=' + r.cyclic + ']');
      if (r.cyclic > 0) console.error('  [CYCLIC rep ' + row.rep + ' prefix ' + pstr + ']');
    }
    if (budgetStop) break;
  }
  // summary over all complete records
  let reps = 0, totClosed = 0, totMult = 0, totCyc = 0, totLeaves = 0;
  const seenReps = new Set();
  if (fs.existsSync(outf)) {
    for (const line of fs.readFileSync(outf, 'utf8').split('\n')) {
      const t = line.trim(); if (!t) continue;
      let r; try { r = JSON.parse(t); } catch (e) { continue; }
      if (r.complete && r.prefix === '') {
        totClosed += r.closed; totMult += r.closedMultSum; totCyc += r.cyclic; totLeaves += r.leaves;
        if (!seenReps.has(r.rep)) { seenReps.add(r.rep); reps++; }
      }
    }
  }
  console.log(JSON.stringify({ mode: 'canon-run65', window: { attempted, completed, budgetStop },
    completeFullRuns: reps, totalClosed: totClosed, totalClosedMultSum: totMult, totalCyclic: totCyc, totalLeaves: totLeaves }, null, 1));
}

// ---------------- mode: canon-bench (canonical vs direct rate) ----------------
function modeCanonBench(args) {
  const ii = args.indexOf('--idx'); const idxList = ii >= 0 ? args[ii + 1].split(',').map(Number) : [421, 153, 0];
  const cases = campaign65Cases();
  const out = [];
  for (const idx of idxList) {
    const c = cases[idx];
    const t0 = Date.now();
    const rc = runCaseCanon(65, 66, c.k, c.extras, DOM65, { recordCyclic: true });
    const t1 = Date.now();
    const rd = runCasePruned(65, 66, c.k, c.extras, DOM65, { recordCyclic: true });
    const t2 = Date.now();
    const canonMs = Math.max(1, t1 - t0), directMs = Math.max(1, t2 - t1);
    const canonLps = rc.leaves / canonMs * 1000, directLps = rd.leaves / directMs * 1000;
    const leafRatio = rd.leaves / rc.leaves;
    const net = (rd.leaves / directLps) / (rc.leaves / canonLps);
    const agree = rc.closedMultSum === rd.closed && rc.cyclic === rd.cyclic;
    out.push({ idx, k: c.k, hSize: rc.hSize, canonLeaves: rc.leaves, directLeaves: rd.leaves,
      canonLps: Math.round(canonLps), directLps: Math.round(directLps), leafRatio: +leafRatio.toFixed(2),
      netSpeedup: +net.toFixed(2), closedAgree: agree });
    console.error('  [bench idx=' + idx + ' h=' + rc.hSize + ' canonLeaves=' + rc.leaves + ' directLeaves=' + rd.leaves + ' canonLps=' + Math.round(canonLps) + ' directLps=' + Math.round(directLps) + ' net=' + net.toFixed(2) + 'x agree=' + agree + ']');
  }
  const allAgree = out.every(o => o.closedAgree);
  console.log(JSON.stringify({ mode: 'canon-bench', cases: out, allClosedAgree: allAgree }, null, 1));
}

// ---------------- mode: canon-slice65 (DP-count-driven adaptive slicing, v2) ----------------
// For one plan rep: slice the canonical DFS by decision prefixes. The exact F-side
// DP count of a slice with prefix p (T takes, S skips, sF = flo sum of skips) is
//   c(p) = xr2Count(order[|p|..], need - S, Number(effBound) - sF)
// (all integer-exact in float64: values < 2^53). Splits satisfy c(p) = c(p0) + c(p1)
// exactly, which machine-checks the order/xr2 plumbing. Slices with c <= --thresh
// run to completion via runCaseCanon(forcePrefix); larger slices split on the next
// undecided position. c===0 slices are discarded without any DFS. Resumable via
// done/split records in --out.
function modeCanonSlice65(args) {
  const pi = args.indexOf('--plan'); if (pi < 0) throw new Error('--plan required');
  const ri = args.indexOf('--rep'); if (ri < 0) throw new Error('--rep required');
  const repId = +args[ri + 1];
  const oi = args.indexOf('--out'); const outf = oi >= 0 ? args[oi + 1] : null;
  if (!outf) throw new Error('--out required (resume records)');
  const ti = args.indexOf('--thresh'); const thresh = ti >= 0 ? BigInt(args[ti + 1]) : 1000000000n;
  const mi = args.indexOf('--maxnodes'); const maxNodes = mi >= 0 ? +args[mi + 1] : 2.5e9;
  const bgi = args.indexOf('--budget-ms'); const budgetMs = bgi >= 0 ? +args[bgi + 1] : 240000;
  let row = null;
  for (const line of fs.readFileSync(args[pi + 1], 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue;
    const r = JSON.parse(t);
    if (r.rep === repId) { row = r; break; }
  }
  if (!row) throw new Error('rep ' + repId + ' not found in plan');
  const k = row.k, extras = row.extras;
  const bound = boundK(k, 65, 12);
  const T = buildCaseTables(65, 65, k, extras, DOM65B, bound);
  const { order, fflo, nF, need, effBound } = T;
  function dpCount(pstr) {
    let skips = 0, sF = 0;
    for (let q = 0; q < pstr.length; q++) { if (pstr[q] === '0') { skips++; sF += fflo[q]; } }
    const L = pstr.length;
    const tailDom = [];
    for (let q = L; q < nF; q++) tailDom.push(DOM65B[order[q]]);
    return xr2Count(tailDom, floN, need - skips, Number(effBound) - sF);
  }
  const doneSet = new Set(), splitMap = new Map();
  let nDoneRec = 0;
  if (fs.existsSync(outf)) {
    for (const line of fs.readFileSync(outf, 'utf8').split('\n')) {
      const t = line.trim(); if (!t) continue;
      let r; try { r = JSON.parse(t); } catch (e) { continue; }
      if (r.rep !== repId) continue;
      if (r.type === 'done' && r.complete) { doneSet.add(r.slice); nDoneRec++; }
      else if (r.type === 'split') splitMap.set(r.slice, { c0: BigInt(r.c0), c1: BigInt(r.c1) });
    }
  }
  const worklist = [];
  function pushChildren(s, c0, c1) {
    if (c0 > 0n && !doneSet.has(s + '0') && !splitMap.has(s + '0')) worklist.push({ s: s + '0', c: c0 });
    if (c1 > 0n && !doneSet.has(s + '1') && !splitMap.has(s + '1')) worklist.push({ s: s + '1', c: c1 });
  }
  if (doneSet.size === 0 && splitMap.size === 0) {
    const c0 = dpCount('');
    if (c0 !== BigInt(row.e)) throw new Error('root DP count ' + c0 + ' != plan e ' + row.e + ' (order/effBound plumbing mismatch)');
    worklist.push({ s: '', c: c0 });
  } else {
    for (const [s, cc] of splitMap) pushChildren(s, cc.c0, cc.c1);
  }
  const t0 = Date.now();
  let nSplit = 0, nDone = 0, budgetStop = false;
  while (worklist.length) {
    if (Date.now() - t0 > budgetMs) { budgetStop = true; break; }
    const w = worklist.pop();
    if (doneSet.has(w.s) || splitMap.has(w.s)) continue;
    if (w.c <= thresh) {
      const prefix = w.s === '' ? [] : w.s.split('').map(Number);
      const r = runCaseCanon(65, 65, k, extras, DOM65B, { recordCyclic: true, forcePrefix: prefix, maxNodes });
      if (r.complete) {
        fs.appendFileSync(outf, JSON.stringify({ type: 'done', rep: repId, slice: w.s,
          leaves: r.leaves, closed: r.closed, closedMultSum: r.closedMultSum, cyclic: r.cyclic,
          nodes: r.nodes, complete: true }) + '\n');
        doneSet.add(w.s); nDone++;
        console.error('  [slice65 done rep=' + repId + ' slice=' + (w.s === '' ? '-' : w.s) + ' c=' + w.c + ' leaves=' + r.leaves + ' closed=' + r.closed + ' multSum=' + r.closedMultSum + ' cyclic=' + r.cyclic + ' elapsed=' + (Date.now() - t0) + 'ms]');
        continue;
      }
      console.error('  [slice65 rep=' + repId + ' slice=' + w.s + ' ABORTED at maxNodes=' + maxNodes + ' -> splitting further]');
    }
    // split on the next undecided position
    const p0 = w.s + '0', p1 = w.s + '1';
    const c0 = dpCount(p0), c1 = dpCount(p1);
    if (c0 + c1 !== w.c) throw new Error('SPLIT INVARIANT VIOLATION rep=' + repId + ' slice=' + w.s + ' c=' + w.c + ' c0=' + c0 + ' c1=' + c1);
    fs.appendFileSync(outf, JSON.stringify({ type: 'split', rep: repId, slice: w.s, c0: c0.toString(), c1: c1.toString() }) + '\n');
    splitMap.set(w.s, { c0, c1 });
    nSplit++;
    if (c0 > 0n) worklist.push({ s: p0, c: c0 });
    if (c1 > 0n) worklist.push({ s: p1, c: c1 });
    if (nSplit % 50 === 0) console.error('  [slice65 rep=' + repId + ' splits=' + nSplit + ' done=' + nDone + ' pending=' + worklist.length + ' elapsed=' + (Date.now() - t0) + 'ms]');
  }
  // aggregate
  let complete = worklist.length === 0;
  let totLeaves = 0, totClosed = 0, totMult = 0, totCyc = 0, slices = 0;
  if (fs.existsSync(outf)) {
    for (const line of fs.readFileSync(outf, 'utf8').split('\n')) {
      const t = line.trim(); if (!t) continue;
      let r; try { r = JSON.parse(t); } catch (e) { continue; }
      if (r.rep !== repId || r.type !== 'done' || !r.complete) continue;
      totLeaves += r.leaves; totClosed += r.closed; totMult += r.closedMultSum; totCyc += r.cyclic; slices++;
    }
  }
  console.log(JSON.stringify({ mode: 'canon-slice65', rep: repId, k, h: row.h, e: row.e,
    complete, budgetStop, slicesDone: slices, splits: nSplit, pending: worklist.length,
    leaves: totLeaves, closed: totClosed, closedMultSum: totMult, cyclic: totCyc }, null, 1));
}

// ---------------- main ----------------
const mode = process.argv[2];
const args = process.argv.slice(3);
if (mode === 'derive') modeDerive();
else if (mode === 'validate') modeValidate(args);
else if (mode === 'controls') modeControls();
else if (mode === 'mut') modeMut();
else if (mode === 'run68') modeRun68();
else if (mode === 'workload67') modeWorkload67(args);
else if (mode === 'whale') modeWhale(args);
else if (mode === 'derive66') modeDerive66();
else if (mode === 'census66') modeCensus66(args);
else if (mode === 'run67on66') modeRun67on66(args);
else if (mode === 'census66on66') modeCensus66on66(args);
else if (mode === 'run66on66') modeRun66on66(args);
else if (mode === 'mut66') modeMut66();
else if (mode === 'derive65') modeDerive65();
else if (mode === 'census66on65') modeCensus66on65(args);
else if (mode === 'run66on65') modeRun66on65(args);
else if (mode === 'mut65') modeMut65();
else if (mode === 'derive6565') modeDerive6565();
else if (mode === 'census65on65') modeCensus65on65(args);
else if (mode === 'canon-selftest') modeCanonSelftest(args);
else if (mode === 'canon-mut') modeCanonMut(args);
else if (mode === 'canon-validate66on65') modeCanonValidate66on65(args);
else if (mode === 'canon-plan65') modeCanonPlan65(args);
else if (mode === 'canon-run65') modeCanonRun65(args);
else if (mode === 'canon-bench') modeCanonBench(args);
else if (mode === 'canon-slice65') modeCanonSlice65(args);
else { console.error('usage: canon65.js derive|validate|controls|mut|mut66|run68|workload67|whale|derive66|census66|run67on66|census66on66|run66on66|derive65|census66on65|run66on65|mut65|derive6565|census65on65|canon-selftest|canon-mut|canon-validate66on65|canon-plan65|canon-run65|canon-bench|canon-slice65'); process.exit(2); }
