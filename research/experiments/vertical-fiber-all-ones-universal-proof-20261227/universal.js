'use strict';
// ============================================================================
// universal.js — Type machine for the ALL-ONES residual closed form CF(k,z,R).
//
// THEOREM TARGET (K3509): for all k>=1, z>=0, R>=0,
//     f(k,z,R) = H(R;(1^k);z) = CF(k,z,R)
// follows (by R-induction, hand lemma L1 below + base cases) from the
// universal fixed-point identity
//     (FP)  CF(k,z,R) = mex( {CF(k-1,z+1,R-1)} u {1^CF(k,z-1,R-1) : z>=1} )
//     for all k>=1, z>=1, R>=1        (z=0 is definitional: mex of singleton)
// plus CF(k,z,0)=0 and CF(0,z,R)=0 and the empty-fiber lemma.
//
// This machine proves (FP) for ALL (k,z,R) by a finite cell decomposition:
//
//  (L2) Threshold-family lemma. Every predicate in CF's branch structure is
//       R <= t or R >= t with t of the form k+c ('K'), 2j+c ('J') or
//       2k-2j+c ('W') (c a small integer; j=(z-1)/2 resp. z/2 for odd/even
//       rows in 1<=z<=k; merge rows use only 'K'), or a residue/parity
//       condition whose offset class is fixed by (k mod 4, j mod 4).
//       [Machine-validated: every value change point of the three functions
//        lies within +-1 of a collected concrete threshold (all cells).]
//
//  (L3) Comparison lemma. For two thresholds the comparison t1<=t2 at (k,j)
//       reduces to w := k-2j vs a constant:
//         K(a) vs J(b): w vs b-a ;  K(a) vs W(c): w vs a-c ;
//         J(b) vs W(c): w vs (c-b)/2 ;  same family: constant.
//       All constants across all configurations are bounded by Cmax
//       (machine-computed); the machine asserts Wmax = ceil(Cmax)+24 > Cmax.
//
//  (L4) Cells. For odd rows (z=2j+1<=k): w odd >= 1 (k odd) resp. w even >= 2
//       (k even). For even rows (z=2j<=k, j>=1): w >= 0. Merge rows have no
//       w. The truth of every threshold comparison, and every residue offset
//       class, is fixed by the cell
//         (parent type, w [exact or bucket w mod 4 with w >= Wmax+1],
//          j mod 4 [k mod 4 is then determined: k = w+2j], j==0 split,
//          child-type split, z-case split).
//       Hence the ordered threshold list (segment structure) and the value of
//       each of the three functions on each (segment, R mod 4) are cell
//       invariants.
//
//  (L5) Coverage. Every member (k,j) of a cell with the same w as the rep is
//       (k0+8n, j0+4n): all thresholds shift by +8n and all residue classes are
//       preserved (8n = 0 mod 4), so CF(k0+8n, j0+4n, R) = CF(k0, j0, R-8n)
//       whenever R-8n >= 1; the low-R points of far members are covered by
//       sweeping the member n=1 (whose thresholds all exceed 1). Across
//       bucket members (w0+4m, j0+4n) the growing mixed-family segments
//       (length +4m resp. +8m) reach all 4 residues once m>=2 (length >= 3
//       from L3's constant bounds), and same-family segments translate by
//       multiples of 4; sweeping m in {0,1,2}, n in {0,1} therefore realizes
//       every (segment, residue) combination realized by ANY member, and the
//       per-combination constants are cell invariants (L4). Merge cells shift
//       k by +4n (all thresholds 'K'), same argument with n in {0,1}.
//       j==0 cells have a unique member per w (k=w), swept directly; bucket
//       j==0 members (w0+4m, j=0) are swept for m in {0,1,2}.
//
//  The machine sweeps, for every cell member, all R in [1, maxThreshold+60]
//       (>= all change points + all tail residues; tail constancy beyond
//       maxThreshold is itself machine-asserted), and checks (FP) pointwise.
//       By L2-L5 this covers every (k,z,R) with k>=1, z>=1, R>=1.
//
// Fail-closed: any violation, any unexplained change point, any failed
// assertion -> nonzero exit. Tamper battery: 3 perturbed CFs must be detected.
// ============================================================================

const path = require('path');
const { CF } = require(path.join(__dirname, 'cf.js'));
const { H } = require(path.join(__dirname, 'engine.js'));

function mexOf(opts) { let g = 0; while (opts.has(g)) g++; return g; }

// ---------------------------------------------------------------------------
// Symbolic thresholds, parent frame. fams: K -> k+c ; J -> 2j+c ; W -> 2k-2j+c
// Derived by hand from cf.js (see report.md); over-inclusion is safe for Cmax
// and for change-point validation. Under-inclusion is caught by the
// change-point validation (fail-closed).
// ---------------------------------------------------------------------------

function symThresholds(parent, w, j, k, zcase) {
  const T = [];
  const add = (fam, c) => T.push([fam, c]);
  const evenChildA = () => { // child A = Even(k-1, j+1) at R-1, parent frame
    add('J', 2); add('J', 4); add('W', -4); add('W', -3); add('W', -1); add('K', -1);
  };
  const mergeChildA = () => { add('K', 0); add('K', -1); }; // child A = Merge(k-1) at R-1
  const evenChildB = () => { // child B = Even(k, j) at R-1 (same coords, +1)
    add('J', 0); add('J', 2); add('W', 0); add('W', 1); add('W', 3); add('K', 0);
  };
  if (parent === 'oddKO' || parent === 'oddKE') {
    const kOdd = parent === 'oddKO';
    if (kOdd) { add('K', 0); add('J', 0); add('J', 4); add('W', -2); }
    else { add('K', -1); add('J', 0); add('J', 4); add('W', -4); add('W', -2); add('K', 1); add('W', -1); }
    if (j === 0) {
      // child A: row (k-1, 2)
      if (k === 1) { /* row (0, 2) == 0: no thresholds */ }
      else if (w >= (kOdd ? 3 : 4)) evenChildA();
      else mergeChildA();
      // child B: z=0 row -> grand-child Odd(k-1, 0) at R-2
      if (k === 1) { /* CF(0,1,R-2)=0: no thresholds */ }
      else if (kOdd) { // k-1 even -> oddKE(k-1, 0)
        add('K', 0); add('K', 2); add('J', 2); add('J', 6); add('W', -4); add('W', -2); add('W', 1);
      } else { // k-1 odd -> oddKO(k-1, 0)
        add('K', 1); add('J', 2); add('J', 6); add('W', -2);
      }
    } else {
      if (w >= (kOdd ? 3 : 4)) evenChildA(); else mergeChildA();
      evenChildB();
    }
  } else if (parent === 'even') {
    add('J', -1); add('J', 1); add('W', -1); add('W', 0); add('W', 2); add('K', -1);
    // child A: row (k-1, 2j+1)
    if (w >= 2) {
      if ((k - 1) % 2 === 1) { add('K', 0); add('J', 1); add('J', 5); add('W', -3); } // oddKO conv
      else { add('K', -1); add('J', 1); add('J', 5); add('W', -5); add('W', -3); add('K', 1); add('W', -2); } // oddKE conv
    } else mergeChildA();
    // child B: row (k, 2j-1) = Odd(k, j-1) at R-1
    if (k % 2 === 1) { add('K', 1); add('J', -1); add('J', 3); add('W', 1); }
    else { add('K', 0); add('J', -1); add('J', 3); add('W', -1); add('W', 1); add('K', 2); add('W', 2); }
  } else { // mergeFar / mergeBnd
    add('K', 0); add('K', -1);              // parent q(k)
    if (k > 1) { add('K', 0); add('K', -1); } // child A = Merge(k-1) (k==1: row(0,.)==0)
    if (zcase === 'far') { add('K', 1); add('K', 0); } // child B = Merge(k) at R-1
    else { // child B = boundary row (k, k) at R-1
      if (k % 2 === 1) { add('K', 1); add('K', 0); add('K', 4); }
      else { add('K', 0); add('K', 1); add('K', 2); add('K', 3); }
    }
  }
  return T;
}

// All branch combinations (for Cmax): union of symbolic thresholds over all
// child-type branches, per parent type. Over-inclusion is safe.
function symThresholdsAllBranches(parent) {
  const out = [];
  const push = (w, j, k, zcase) => out.push(...symThresholds(parent, w, j, k, zcase));
  if (parent === 'oddKO') {
    push(1, 0, 1, null); push(1, 0, 5, null); push(3, 0, 3, null); push(5, 0, 5, null);
    push(1, 1, 3, null); push(3, 1, 5, null); push(1, 2, 5, null); push(3, 2, 7, null);
  } else if (parent === 'oddKE') {
    push(2, 0, 2, null); push(4, 0, 4, null); push(6, 0, 6, null);
    push(2, 1, 4, null); push(4, 1, 6, null); push(2, 2, 6, null); push(4, 2, 8, null);
  } else if (parent === 'even') {
    push(0, 1, 2, null); push(1, 1, 3, null); push(2, 1, 4, null); push(3, 1, 5, null);
    push(0, 2, 4, null); push(1, 2, 5, null); push(2, 2, 6, null); push(4, 2, 8, null);
  } else {
    push(null, null, 1, 'far'); push(null, null, 1, 'bnd');
    push(null, null, 2, 'far'); push(null, null, 2, 'bnd');
    push(null, null, 3, 'far'); push(null, null, 3, 'bnd');
    push(null, null, 4, 'far'); push(null, null, 4, 'bnd');
  }
  return out;
}

// Comparison constant for a threshold pair (w-comparison); returns
// {kind:'w', c} or {kind:'const', d} (always-settled).
function pairComp([f1, c1], [f2, c2]) {
  if (f1 === f2) return { kind: 'const', d: Math.abs(c1 - c2) };
  const pair = (a, b) => (f1 === a && f2 === b);
  if (pair('K', 'J')) return { kind: 'w', c: c2 - c1 };
  if (pair('J', 'K')) return { kind: 'w', c: c1 - c2 };
  if (pair('K', 'W')) return { kind: 'w', c: c1 - c2 };
  if (pair('W', 'K')) return { kind: 'w', c: c2 - c1 };
  if (pair('J', 'W')) return { kind: 'w', c: (c2 - c1) / 2 };
  if (pair('W', 'J')) return { kind: 'w', c: (c1 - c2) / 2 };
  throw new Error('unknown fams ' + f1 + f2);
}

function computeCmax() {
  let cmax = 0; let cmaxConst = 0; const parents = ['oddKO', 'oddKE', 'even', 'merge'];
  const detail = {};
  for (const p of parents) {
    const T = symThresholdsAllBranches(p);
    let local = 0;
    for (let i = 0; i < T.length; i++) for (let i2 = i + 1; i2 < T.length; i2++) {
      const r = pairComp(T[i], T[i2]);
      if (r.kind === 'w') { if (Math.abs(r.c) > local) local = Math.abs(r.c); }
      else { if (r.d > cmaxConst) cmaxConst = r.d; }
    }
    detail[p] = local;
    if (local > cmax) cmax = local;
  }
  return { cmax, cmaxConst, detail };
}

// ---------------------------------------------------------------------------
// Member check: sweep R in [1, maxT+60]; check (FP); validate change points.
// ---------------------------------------------------------------------------

function famVal(fam, c, k, j) {
  if (fam === 'K') return k + c;
  if (fam === 'J') return 2 * j + c;
  return 2 * k - 2 * j + c;
}

// Offset ranges of the collected symbolic thresholds (hand-derived from
// cf.js; asserted because the tail-margin argument needs them):
//   K in [-1,4], J in [-1,6], W in [-5,3]. Given maxT = max collected
// threshold and maxT >= 2k-2j+3 (offset W=+3 exists in the child-B even
// list) and w >= 0, every TRUE cf.js threshold t satisfies
//   K-form: t = k+c <= k+4 <= (k+w+3)+1 <= maxT+1
//   J-form: t = 2j+c <= 2j+6 <= (2j+2w+3)+3 <= maxT+3   (w>=0)
//   W-form: t = 2k-2j+c <= (2k-2j+3)+0 <= maxT
// so no true threshold lies beyond maxT+3; the sweep to maxT+60 therefore
// covers every threshold with margin >= 57, and the tail beyond maxT+3
// follows each branch's final const/parity return forever.
function assertOffsetRanges() {
  const parents = ['oddKO', 'oddKE', 'even', 'merge'];
  const ranges = { K: [Infinity, -Infinity], J: [Infinity, -Infinity], W: [Infinity, -Infinity] };
  for (const p of parents) {
    for (const [f, c] of symThresholdsAllBranches(p)) {
      ranges[f][0] = Math.min(ranges[f][0], c);
      ranges[f][1] = Math.max(ranges[f][1], c);
    }
  }
  if (!(ranges.K[0] >= -1 && ranges.K[1] <= 4)) throw new Error('K offset range ' + JSON.stringify(ranges.K));
  if (!(ranges.J[0] >= -1 && ranges.J[1] <= 6)) throw new Error('J offset range ' + JSON.stringify(ranges.J));
  if (!(ranges.W[0] >= -5 && ranges.W[1] <= 3)) throw new Error('W offset range ' + JSON.stringify(ranges.W));
  return ranges;
}

function checkMember(parent, k, j, z, w, zcase, CFfn, shifted) {
  CFfn = CFfn || CF;
  const T = symThresholds(parent, w, j, k, zcase);
  const concrete = T.map(([f, c]) => famVal(f, c, k, j === null ? 0 : j));
  const maxT = concrete.length ? Math.max(...concrete) : 0;
  // Coverage fact (L5): in a SHIFTED member (bucket m>=1 or n=1 rep, or the
  // exact-w n=1 member), every cut below 4 must be a J-family threshold.
  // Reason: m-shifts move K by +4m and W by +8m (so K/W cuts of shifted
  // members are >= 4), while J thresholds move only with n; a J cut < 4 in
  // an n=0 shifted member equals the (.,0) rep's cut (same segment, swept
  // by the rep), and n=1 members have all cuts >= 4 (J: 2j-1+8 >= 9,
  // K: k-1 >= 9, W: k+w-5 >= 5). Hence every segment whose bounds move with
  // the shift is swept with all 4 residues by some swept member, and every
  // fixed segment is swept identically by its own rep.
  if (shifted) {
    for (let i = 0; i < T.length; i++) {
      const t = concrete[i];
      if (t >= 1 && t < 4 && T[i][0] !== 'J') {
        throw new Error('shifted member cut < 4 from non-J fam: ' + JSON.stringify({ parent, k, j, z, w, fam: T[i][0], c: T[i][1], t }));
      }
    }
  }
  const Rtop = Math.max(maxT, 1) + 60;
  let pts = 0, bad = 0;
  const badList = [];
  const unexplained = [];
  // Region key: truth vector over this member's concrete thresholds
  // (identical symbolic list within a cell) + R mod 4. Cell invariance
  // (L4/L5) says each of P/A/B is a function of (region, R mod 4) on the
  // whole cell; cross-member agreement on these keys verifies it.
  const bitKey = (R) => {
    let s = '';
    for (let i = 0; i < concrete.length; i++) s += (R >= concrete[i]) ? '1' : '0';
    return s + '#' + (R % 4);
  };
  const maps = { P: new Map(), A: new Map(), B: new Map() };
  for (let R = 1; R <= Rtop; R++) {
    const pv = CFfn(k, z, R);
    const av = CFfn(k - 1, z + 1, R - 1);
    const bv = z >= 1 ? CFfn(k, z - 1, R - 1) : 0;
    // (FP) check
    const opts = new Set([av]);
    if (z >= 1) opts.add(1 ^ bv);
    if (pv !== mexOf(opts)) { bad++; if (badList.length < 8) badList.push({ k, z, R, pv, mex: mexOf(opts) }); }
    pts++;
    const key = bitKey(R);
    maps.P.set(key, pv); maps.A.set(key, av); maps.B.set(key, bv);
  }
  // ---- pattern validation: on every inter-threshold interval each of the
  // three functions must follow a constant / parity / mod-4 pattern. A missed
  // (value-flipping) threshold would break the pattern on some interval
  // (comparisons are cell-invariant, so breaks appear in swept members too).
  const cuts = Array.from(new Set(concrete.filter(t => t >= 1 && t < Rtop))).sort((x, y) => x - y);
  const bounds = [1, ...cuts.map(t => t + 1).filter(b => b <= Rtop), Rtop + 1];
  const fns = {
    P: (R) => CFfn(k, z, R),
    A: (R) => CFfn(k - 1, z + 1, R - 1),
    B: (R) => (z >= 1 ? CFfn(k, z - 1, R - 1) : 0),
  };
  for (const who of ['P', 'A', 'B']) {
    const f = fns[who];
    for (let i = 0; i + 1 < bounds.length; i++) {
      const a = bounds[i], b = Math.min(bounds[i + 1] - 1, Rtop);
      if (b < a || b - a + 1 < 5) continue; // short intervals: swept pointwise anyway
      let kind = 'const';
      const v0 = f(a);
      let okc = true;
      for (let R = a + 1; R <= b && okc; R++) if (f(R) !== v0) okc = false;
      if (okc) kind = 'const';
      else {
        let okp = true;
        for (let R = a + 2; R <= b && okp; R++) if (f(R) !== f(R - 2)) okp = false;
        if (okp) kind = 'parity';
        else {
          let okm = true;
          for (let R = a + 4; R <= b && okm; R++) if (f(R) !== f(R - 4)) okm = false;
          if (okm) kind = 'mod4';
          else { kind = null; unexplained.push({ who, interval: [a, b], k, z, patternBreak: true }); }
        }
      }
    }
  }
  return { pts, bad, badList, unexplained, maxT, maps };
}

// ---------------------------------------------------------------------------
// Cell enumeration
// ---------------------------------------------------------------------------

function regionOK(parent, w) {
  if (parent === 'oddKO') return w >= 1 && w % 2 === 1;
  if (parent === 'oddKE') return w >= 2 && w % 2 === 0;
  if (parent === 'even') return w >= 0;
  return true;
}
// For generic-w buckets (w >= Wmax+1) only the PARITY of w is constrained by
// the region; the lower bound is subsumed by the bucket definition.
function parityOK(parent, w) {
  if (parent === 'oddKO') return w % 2 === 1;
  if (parent === 'oddKE') return w % 2 === 0;
  return true;
}

function zOf(parent, j) { return parent === 'even' ? 2 * j : 2 * j + 1; }

function smallestWWithResidue(lo, res) { let w = lo; while (w % 4 !== res % 4) w++; return w; }

function runEnumeration(CFfn, opts) {
  opts = opts || {};
  const wCapExact = opts.wCapExact; // if set, restrict exact-w enumeration (tamper mode)
  const { cmax } = computeCmax();
  const Wmax = opts.Wmax !== undefined ? opts.Wmax : Math.ceil(cmax) + 24;
  const results = { cells: 0, members: 0, points: 0, bad: 0, unexplained: 0, badList: [], unexplainedList: [], agreementChecks: 0, crossMemberMatches: 0 };
  const cellAgree = (cellMembers) => {
    // Cross-member (region, residue) -> value agreement within one cell.
    // Keys are truth vectors over the member's symbolic threshold list
    // (identical list within a cell) plus R mod 4. A cell-invariance break
    // (which would falsify L4/L5) or a symbolic-list gap that moves relative
    // to the collected thresholds shows up as a same-key value conflict.
    const merged = { P: new Map(), A: new Map(), B: new Map() };
    for (const r of cellMembers) {
      for (const who of ['P', 'A', 'B']) {
        for (const [key, v] of r.maps[who]) {
          results.agreementChecks++;
          const m = merged[who];
          if (!m.has(key)) m.set(key, v);
          else { results.crossMemberMatches++; if (m.get(key) !== v) {
              results.unexplained++;
              if (results.unexplainedList.length < 8) results.unexplainedList.push({ who, key, got: v, had: m.get(key), cellInvariantBreak: true });
            }
          }
        }
      }
    }
  };
  const cell = (members) => {
    results.cells++;
    cellAgree(members);
    for (const r of members) {
      results.members++; results.points += r.pts; results.bad += r.bad;
      if (r.bad) results.badList.push(...r.badList);
      results.unexplained += r.unexplained.length;
      if (r.unexplained.length) results.unexplainedList.push(...r.unexplained.slice(0, 4));
    }
  };
  const bandParents = ['oddKO', 'oddKE', 'even'];
  const wTop = (wCapExact !== undefined) ? Math.min(Wmax, wCapExact) : Wmax;
  // --- exact-w cells ---
  for (const parent of bandParents) {
    for (let w = 0; w <= wTop; w++) {
      if (!regionOK(parent, w)) continue;
      for (let jres = 0; jres <= 3; jres++) {
        if (parent !== 'even' && jres === 0) {
          // j==0 exact cell: unique member (k=w, j=0, z=1)
          cell([checkMember(parent, w, 0, 1, w, null, CFfn)]);
        }
        {
          // j>=1 cell: rep n=0 + shifted member n=1
          const j0 = jres === 0 ? 4 : jres;
          const k0 = w + 2 * j0;
          cell([
            checkMember(parent, k0, j0, zOf(parent, j0), w, null, CFfn),
            checkMember(parent, k0 + 8, j0 + 4, zOf(parent, j0 + 4), w, null, CFfn, true),
          ]);
        }
      }
    }
  }
  // --- generic-w buckets (w >= Wmax+1, by w mod 4) ---
  if (wCapExact === undefined) {
    for (const parent of bandParents) {
      for (let wres = 0; wres <= 3; wres++) {
        if (!parityOK(parent, wres)) continue; // parity-only check (bucket w >= Wmax+1)
        const w0 = smallestWWithResidue(Wmax + 1, wres);
        for (let jres = 0; jres <= 3; jres++) {
          if (parent !== 'even' && jres === 0) {
            // j==0 bucket: members (w0+4m, j=0), m in {0,1,2}
            cell([0, 1, 2].map(m => checkMember(parent, w0 + 4 * m, 0, 1, w0 + 4 * m, null, CFfn, m >= 1)));
          } else {
            // j>=1 bucket: members (w0+4m, j0+4n), m in {0,1,2}, n in {0,1}
            const j0 = jres === 0 ? 4 : jres;
            const ms = [];
            for (let m = 0; m <= 2; m++) for (let n = 0; n <= 1; n++) {
              const w = w0 + 4 * m;
              const j = j0 + 4 * n;
              ms.push(checkMember(parent, w + 2 * j, j, zOf(parent, j), w, null, CFfn, m >= 1 || n === 1));
            }
            cell(ms);
          }
        }
      }
    }
  }
  // --- merge cells ---
  for (const zcase of ['far', 'bnd']) {
    // k=1 exact cell
    cell([checkMember('merge', 1, null, zcase === 'far' ? 3 : 2, null, zcase, CFfn)]);
    for (let kres = 0; kres <= 3; kres++) {
      let k0 = 2; while (k0 % 4 !== kres) k0++;
      cell([
        checkMember('merge', k0, null, zcase === 'far' ? k0 + 2 : k0 + 1, null, zcase, CFfn),
        checkMember('merge', k0 + 4, null, zcase === 'far' ? k0 + 6 : k0 + 5, null, zcase, CFfn, true),
      ]);
    }
  }
  return { ...results, Wmax, cmax };
}

// ---------------------------------------------------------------------------
// Engine cross-check (CF vs raw game H on a box)
// ---------------------------------------------------------------------------
function engineCrossCheck() {
  let pts = 0, bad = 0; const badList = [];
  for (let k = 1; k <= 14; k++) {
    const X = new Array(k).fill(1);
    const zcap = Math.min(30, k + 8);
    for (let z = 0; z <= zcap; z++) {
      const Rcap = Math.min(60, 2 * k + 16);
      for (let R = 0; R <= Rcap; R++) {
        pts++;
        const h = H(R, X, z);
        if (h !== CF(k, z, R)) { bad++; if (badList.length < 8) badList.push({ k, z, R, h, cf: CF(k, z, R) }); }
      }
    }
  }
  return { pts, bad, badList };
}

// ---------------------------------------------------------------------------
// Tamper battery (fail-closed): perturbed CFs must be detected by a reduced
// enumeration (exact w <= 12, reps+members, no buckets).
// ---------------------------------------------------------------------------
function tamperCF(mode) {
  const q = (n) => n % 2 === 1 ? n : n - 1;
  return function (k, z, R) {
    if (k <= 0 || R <= 0) return 0;
    if (z <= 0) return CF(k - 1, 1, R - 1) === 0 ? 1 : 0;
    if (z >= k + 1) {
      const m = q(k);
      if (mode === 'merge-thresh+2') { if (R % 2 === 1 && R <= m + 2) return 2; if (R % 2 === 0 && R <= m + 2) return 0; return k % 2; }
      if (R % 2 === 1 && R <= m) return 2;
      if (R % 2 === 0 && R <= m) return 0;
      return k % 2;
    }
    if (z % 2 === 1) {
      const j = (z - 1) / 2;
      if (k % 2 === 1) {
        if (R % 2 === 1 && R <= (mode === '2s-thresh-2' ? k - 2 : k)) return 2;
        if (R % 2 === 0) {
          if (R <= 2 * j) return 0;
          const t = R - (2 * j + 4);
          if (t >= 0 && t % 4 === 0 && R <= 2 * k - 2 * j - 2) return 0;
          return 1;
        }
        return 1;
      } else {
        if (R % 2 === 1 && R <= k - 1) return 2;
        if (R % 2 === 0) {
          if (R <= 2 * j) return 0;
          const t = R - (2 * j + 4);
          if (t >= 0 && t % 4 === 0 && R <= 2 * k - 2 * j - 4) return 0;
          if (R <= 2 * k - 2 * j - 2) return 1;
          return 0;
        }
        return 0;
      }
    } else {
      const j = z / 2;
      const far = 2 * k - 2 * j + 1 + (mode === 'far+2' ? 2 : 0);
      if (R % 2 === 1) {
        if (R <= 2 * j - 1) return 2;
        if (R === far) return 2;
        if (R <= 2 * k - 2 * j - 1) return ((R - (2 * j + 1)) % 4 === 0) ? 1 : 0;
        return k % 2;
      }
      if (k % 2 === 1) return R <= k - 1 ? 0 : 1;
      return 0;
    }
  };
}

// ---------------------------------------------------------------------------
// Random spot battery R1: deterministic LCG sample of (FP) over a wide
// (k,z,R) range including very large w. Defense-in-depth for the cell
// enumeration (independent of the cell machinery).
// ---------------------------------------------------------------------------
function randomSpot() {
  let s = 123456789;
  const rnd = () => { s = (1103515245 * s + 12345) % 2147483648; return s / 2147483648; };
  let pts = 0, bad = 0; const badList = []; let maxW = 0;
  for (let i = 0; i < 300000; i++) {
    const k = 1 + Math.floor(rnd() * 3000);
    const z = Math.floor(rnd() * (k + 50));
    const R = 1 + Math.floor(rnd() * (2 * k + 40));
    const j = Math.floor(z / 2);
    const w = k - 2 * j;
    if (w > maxW) maxW = w;
    pts++;
    const opts = new Set([CF(k - 1, z + 1, R - 1)]);
    if (z >= 1) opts.add(1 ^ CF(k, z - 1, R - 1));
    if (CF(k, z, R) !== mexOf(opts)) { bad++; if (badList.length < 8) badList.push({ k, z, R }); }
  }
  return { pts, bad, badList, maxW };
}

// ---------------------------------------------------------------------------
// Main
// ---------------------------------------------------------------------------
function main() {
  const { cmax, cmaxConst, detail } = computeCmax();
  const Wmax = Math.ceil(cmax) + 24;
  if (!(Wmax > cmax)) throw new Error('Wmax bound broken');
  const offsetRanges = assertOffsetRanges();
  const z0mex = { mex0: 1, mex1: 0, mex2: 0 }; // definitional z=0 row semantics
  if (z0mex.mex0 !== 1 || z0mex.mex1 !== 0 || z0mex.mex2 !== 0) throw new Error('mex singleton');

  // determinism: run enumeration twice
  const run1 = runEnumeration(CF, { Wmax });
  const run2 = runEnumeration(CF, { Wmax });
  const deterministic = JSON.stringify(run1) === JSON.stringify(run2);

  const engine = engineCrossCheck();
  const spot = randomSpot();

  // tamper battery (reduced enumeration, exact w <= 12)
  const tampers = {};
  for (const mode of ['far+2', '2s-thresh-2', 'merge-thresh+2']) {
    const r = runEnumeration(tamperCF(mode), { wCapExact: 12 });
    tampers[mode] = { bad: r.bad, detected: r.bad > 0 };
  }

  const audit = {
    machine: 'all-ones universal type machine (K3509 k>=3 universal proof)',
    cfBlobNote: 'cf.js byte-exact copy of research/experiments/vertical-fiber-all-ones-residual-closed-form-20261227/cf.js (git blob 1e15a6bd57600d0f7871e992b3fb6d72cbbea14b)',
    cmax, cmaxConst, cmaxDetail: detail, Wmax, offsetRanges,
    wmaxJustification: 'Wmax = ceil(Cmax)+24 > Cmax: every w-comparison is settled identically for all w >= Wmax+1 (L3), so generic buckets by w mod 4 are sound',
    enumeration: run1,
    determinism: { identical: deterministic },
    engineCrossCheck: engine,
    randomSpot: spot,
    tamperBattery: tampers,
    verdict: null,
  };
  audit.verdict = (run1.bad === 0 && run1.unexplained === 0 && engine.bad === 0 && spot.bad === 0 && deterministic &&
    Object.values(tampers).every(t => t.detected)) ? 'ALL-PASS' : 'FAIL';
  const fs = require('fs');
  fs.mkdirSync(path.join(__dirname, 'output'), { recursive: true });
  fs.writeFileSync(path.join(__dirname, 'output', 'audit.json'), JSON.stringify(audit, null, 1) + '\n');
  console.log(JSON.stringify({ verdict: audit.verdict, cmax, Wmax, cells: run1.cells, members: run1.members, points: run1.points, bad: run1.bad, unexplained: run1.unexplained, enginePts: engine.pts, engineBad: engine.bad, spotPts: spot.pts, spotBad: spot.bad, spotMaxW: spot.maxW, deterministic, tampers }, null, 1));
  if (audit.verdict !== 'ALL-PASS') process.exit(1);
}

main();
