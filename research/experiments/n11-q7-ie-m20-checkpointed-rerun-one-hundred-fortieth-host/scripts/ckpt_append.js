// ==== 140th-host checkpoint append (generated; prefix is the published
// orders_allfull_repaired.js minus its trailing "main();" call) ====
// Usage:
//   node orders_allfull_ckpt.js side <m> <A|B> <stateDir> <budgetMs>
//     -> processes rows a=nextA.. while under budget, writes one partial
//        part_<side>_<NNNN>.json and updates state_<side>.json
//   node orders_allfull_ckpt.js ie <m> <stateDir>
//     -> merges all partials of both sides and runs the published IE loop,
//        printing the same JSON line as orders_allfull_repaired.js
// The per-(a,b) inner block and the final IE loop are copied verbatim from
// the published script; only the a-loop is chunked and the table is
// serialized per chunk instead of held in memory across sides.
const CKPT_fs = require('fs');
const CKPT_path = require('path');

function CKPT_main() {
  const mode = process.argv[2];
  const m = parseInt(process.argv[3]);
  const { circles, NC, outCols, inCols } = buildSplit(m);
  const POW = 2 ** NC;
  for (let t = 0; t < NC; t++) {
    const nOut = outCols[t][0].length + outCols[t][1].length;
    const nIn = inCols[t][0].length + inCols[t][1].length;
    if (nOut !== 4 || nIn !== 4 || circles[t].points.length !== 8)
      throw new Error(`circle ${t}: unexpected split ${nOut}/${nIn}`);
  }
  const rows = subsets6(m);
  const T = BigInt(rows.length) ** 4n;

  if (mode === 'side') {
    const side = process.argv[4];
    const stateDir = process.argv[5];
    const budgetMs = parseInt(process.argv[6]);
    if (side !== 'A' && side !== 'B') throw new Error('side must be A or B');
    CKPT_fs.mkdirSync(stateDir, { recursive: true });
    const cols = side === 'A' ? outCols : inCols;
    const ovA = rows.map(r => rowOverlaps(m, r, cols, 0));
    const ovB = rows.map(r => rowOverlaps(m, r, cols, 1));
    const stateFile = CKPT_path.join(stateDir, 'state_' + side + '.json');
    let nextA = 0, partIdx = 0;
    if (CKPT_fs.existsSync(stateFile)) {
      const st = JSON.parse(CKPT_fs.readFileSync(stateFile, 'utf8'));
      nextA = st.nextA; partIdx = st.partIdx;
      if (st.m !== m) throw new Error('state m mismatch');
    }
    const t0 = Date.now();
    const table = new Map();
    let a = nextA;
    for (; a < rows.length; a++) {
      if (a > nextA && Date.now() - t0 > budgetMs) break;
      const AA = ovA[a];
      for (let b = 0; b < rows.length; b++) {
        const BB = ovB[b];
        let Wmask = 0, Wlist = [];
        for (let t = 0; t < NC; t++) {
          const s = AA[t] + BB[t];
          if (s >= 3) { Wmask |= 1 << t; Wlist.push([t, s]); }
        }
        if (!Wmask) continue;
        const k = Wlist.length;
        for (let sub = 0; sub < (1 << k); sub++) {
          let Smask = 0, packed = 0;
          for (let i = 0; i < k; i++) if ((sub >> i) & 1) {
            const [t, s] = Wlist[i];
            Smask |= 1 << t;
            if (s >= 4) packed |= 1 << t;
          }
          const key = Smask * POW + packed;
          table.set(key, (table.get(key) || 0n) + 1n);
        }
      }
    }
    const entries = [];
    for (const [kk, vv] of table) entries.push([kk, vv.toString()]);
    const partFile = CKPT_path.join(stateDir,
      'part_' + side + '_' + String(partIdx).padStart(4, '0') + '.json');
    CKPT_fs.writeFileSync(partFile, JSON.stringify(
      { m, side, a0: nextA, a1: a, entries }));
    CKPT_fs.writeFileSync(stateFile, JSON.stringify(
      { m, side, nextA: a, partIdx: partIdx + 1, rows: rows.length,
        done: a >= rows.length }));
    console.log(JSON.stringify({ ckpt: 'side', m, side, a0: nextA, a1: a,
      rows: rows.length, entries: entries.length, ms: Date.now() - t0 }));
    return;
  }

  if (mode === 'ie') {
    const stateDir = process.argv[4];
    const t0 = Date.now();
    const readSide = (side) => {
      const table = new Map();
      const st = JSON.parse(CKPT_fs.readFileSync(
        CKPT_path.join(stateDir, 'state_' + side + '.json'), 'utf8'));
      if (!st.done || st.nextA !== st.rows) throw new Error('side ' + side + ' incomplete');
      if (st.m !== m) throw new Error('state m mismatch');
      let parts = 0, ents = 0;
      for (let i = 0; i < st.partIdx; i++) {
        const pf = CKPT_path.join(stateDir,
          'part_' + side + '_' + String(i).padStart(4, '0') + '.json');
        const p = JSON.parse(CKPT_fs.readFileSync(pf, 'utf8'));
        if (p.m !== m || p.side !== side) throw new Error('partial mismatch ' + pf);
        for (const [kk, cs] of p.entries) {
          const v = BigInt(cs);
          table.set(kk, (table.get(kk) || 0n) + v);
        }
        parts++; ents += p.entries.length;
      }
      return { table, parts, ents };
    };
    const RA = readSide('A');
    const RB = readSide('B');
    const A = RA.table, B = RB.table;
    const byS_A = new Map(), byS_B = new Map();
    for (const [key, cnt] of A) {
      const Smask = Math.floor(key / POW);
      if (!byS_A.has(Smask)) byS_A.set(Smask, []);
      byS_A.get(Smask).push([key % POW, cnt]);
    }
    for (const [key, cnt] of B) {
      const Smask = Math.floor(key / POW);
      if (!byS_B.has(Smask)) byS_B.set(Smask, []);
      byS_B.get(Smask).push([key % POW, cnt]);
    }
    let N = T;
    let nS = 0;
    let dropped = 0;
    const S = new Array(NC + 1).fill(0n);
    for (const [Smask, listA] of byS_A) {
      if (Smask === 0) continue;
      const listB = byS_B.get(Smask);
      if (!listB) continue;
      nS++;
      const k = popcount(Smask);
      const sign = (k & 1) ? -1n : 1n;
      let V = 0n;
      for (const [pa, ca] of listA) {
        for (const [pb, cb] of listB) {
          if ((pa | pb) !== Smask) continue;
          V += ca * cb;
        }
      }
      N += sign * V;
      if (k <= NC) S[k] += V; else dropped++;
    }
    console.log(JSON.stringify({ mode: 'orders', m, NC, rows: rows.length,
      total_tuples: T.toString(), subsets_used: nS, dropped_orders: dropped,
      N: N.toString(), S: S.map(x => x.toString()), ms: Date.now() - t0,
      ckpt_parts_A: RA.parts, ckpt_entries_A: RA.ents,
      ckpt_parts_B: RB.parts, ckpt_entries_B: RB.ents }));
    return;
  }

  throw new Error('mode must be side or ie');
}
CKPT_main();
