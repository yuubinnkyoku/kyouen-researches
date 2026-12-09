// families_census.ts — no-disjoint-pair blocking family census (K1928)
// TS独立実装。実行環境のbash障害のためサンドボックスで実行したものの移植。
// 入力: research/experiments/maximal-exhaustive-validation-20261208/output/maximal_n{N}_k{K}.json
// 大きな行はLO/HIでwitness範囲を分割して複数回実行し集計をマージする。
// 整数曲線判定は guard_analysis.py（既存）と同一式。正準形はS_n全置換のmin
// （先頭辺012制限: 大域minの先頭辺は012であることの証明は実験README参照）。
// 6x8/6x10/7x8では不変量グループ化+30サンプル検証を行う高速版を使用した。

type Witness = number[];

function analyze(N: number, K: number, witnesses: Witness[], LO: number, HI: number) {
  const NP = N * N;
  const xs: number[] = [], ys: number[] = [], sq: number[] = [];
  for (let i = 0; i < NP; i++) { const x = i % N, y = (i / N) | 0; xs.push(x); ys.push(y); sq.push(x * x + y * y); }
  function curveThrough(a: number, b: number, c: number) {
    const x1 = xs[a], y1 = ys[a], x2 = xs[b], y2 = ys[b], x3 = xs[c], y3 = ys[c];
    const d = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1);
    if (d === 0) return { line: true, A: y2 - y1, B: x1 - x2, C: x2 * y1 - x1 * y2 };
    const t = x2 * x2 + y2 * y2 - (x1 * x1 + y1 * y1);
    const u = x3 * x3 + y3 * y3 - (x1 * x1 + y1 * y1);
    const Bc = -t * (y3 - y1) + u * (y2 - y1);
    const Cc = -(x2 - x1) * u + (x3 - x1) * t;
    const E = -d * (x1 * x1 + y1 * y1) - Bc * x1 - Cc * y1;
    return { line: false, d, Bc, Cc, E };
  }
  function onCurve(cur: any, pt: number) {
    const x = xs[pt], y = ys[pt];
    if (cur.line) return cur.A * x + cur.B * y + cur.C === 0;
    return cur.d * sq[pt] + cur.Bc * x + cur.Cc * y + cur.E === 0;
  }
  function fullCanon(fam: number[][]): string {
    const union = [...new Set(fam.flat())].sort((a, b) => a - b);
    const n = union.length;
    const idx = new Map(union.map((s, i) => [s, i]));
    const famIdx = fam.map(t => t.map(s => idx.get(s)!));
    let best: string | null = null;
    const perm = new Array(n).fill(0);
    const serialize = () => {
      const s = famIdx.map(t => t.map(st => perm[st]).sort((a, b) => a - b).map(String).join('')).sort().join('|');
      if (best === null || s < best) best = s;
    };
    const orders = [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]];
    for (let e = 0; e < famIdx.length; e++) {
      const t0 = famIdx[e];
      const rem: number[] = [];
      for (let i = 0; i < n; i++) if (i !== t0[0] && i !== t0[1] && i !== t0[2]) rem.push(i);
      const m = rem.length;
      for (const o of orders) {
        perm[t0[0]] = o[0]; perm[t0[1]] = o[1]; perm[t0[2]] = o[2];
        const p = Array.from({ length: m }, (_, i) => i);
        const assign = () => { for (let i = 0; i < m; i++) perm[rem[i]] = 3 + p[i]; };
        assign(); serialize();
        if (m >= 2) {
          const c = new Array(m).fill(0);
          let i = 0;
          while (i < m) {
            if (c[i] < i) {
              if (i % 2 === 0) { const tmp = p[0]; p[0] = p[i]; p[i] = tmp; }
              else { const tmp = p[c[i]]; p[c[i]] = p[i]; p[i] = tmp; }
              assign(); serialize();
              c[i]++; i = 0;
            } else { c[i] = 0; i++; }
          }
        }
      }
    }
    return best!;
  }
  const typeAgg: Record<string, { count: number; inNoTau1: number }> = {};
  let noTau1 = 0;
  for (let wi = LO; wi < HI; wi++) {
    const stones = witnesses[wi].slice().sort((a, b) => a - b);
    const S = new Set(stones);
    const empty: number[] = [];
    for (let q = 0; q < NP; q++) if (!S.has(q)) empty.push(q);
    const blockers = new Map<number, number[][]>();
    for (let i = 0; i < K; i++) for (let j = i + 1; j < K; j++) for (let k2 = j + 1; k2 < K; k2++) {
      const cur = curveThrough(stones[i], stones[j], stones[k2]);
      for (const pt of empty) if (onCurve(cur, pt)) {
        if (!blockers.has(pt)) blockers.set(pt, []);
        blockers.get(pt)!.push([stones[i], stones[j], stones[k2]]);
      }
    }
    let anyTau1 = false;
    for (const pt of empty) {
      const fam = blockers.get(pt) || [];
      let guard: Set<number> | null = null;
      for (const t of fam) {
        if (guard === null) guard = new Set(t);
        else guard = new Set([...guard].filter(x => t.includes(x)));
      }
      if (guard !== null && guard.size > 0) anyTau1 = true;
    }
    if (!anyTau1) noTau1++;
    for (const pt of empty) {
      const fam = blockers.get(pt) || [];
      if (fam.length < 2) continue;
      let hasDisjoint = false;
      outer: for (let i2 = 0; i2 < fam.length; i2++) for (let j2 = i2 + 1; j2 < fam.length; j2++) {
        const sa = new Set(fam[i2]);
        if (!fam[j2].some(x => sa.has(x))) { hasDisjoint = true; break outer; }
      }
      if (hasDisjoint) continue;
      const key = fullCanon(fam);
      if (!typeAgg[key]) typeAgg[key] = { count: 0, inNoTau1: 0 };
      typeAgg[key].count++;
      if (!anyTau1) typeAgg[key].inNoTau1++;
    }
  }
  return { noTau1, typeAgg };
}
export { analyze };
