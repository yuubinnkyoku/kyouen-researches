// ---------------- S2: e19 S1 交叉検証（57 in-scope 分岐を e19JudgeBranch で再判定）----------------
// e19 driver の 3 判定経路（直接 λ≤256・events=0 短絡・events>0 re-walk+CPpi）を
// 全て含む 57 分岐で e15JudgeBranch（上の S1 V1 行・出版 stride 経路）と突き合わせる。
// V2 行は V1 行と完全同一の書式で出力され、stdout 上で byte 比較できる:
//   grep '  V1 ' | sed 's/V1/X/'  vs  grep '  V2 ' | sed 's/V2/X/'
// 57 分岐中に events=1 の周期を持つ分岐が複数ある（neg(949,493), neg(377,197),
// pos(89,17), neg(5317,2965), neg(1097,593), pos(1313,521), pos(2197,1945) 等）ので
// re-walk 経路も網羅する。ckpt なし（e19 opts.dir 未指定）で判定のみを行う。
console.log('=== S2: e19 S1 cross-validation (57 in-scope branches re-judged by e19JudgeBranch: walk A + short-circuit/re-walk judgment; compare the V2 lines below against the V1 lines above byte-exactly) ===');
let e19V2ok = 0, e19V2sumNeither = 0, e19V2sumBound = 0;
for (const [key, row12] of e13E12Rows) {
  const bm = branchModels.get(key);
  check(4n * bm.D < E15_NUMMAX, `e19 S2 ${key}: not in-scope`);
  const res = e19JudgeBranch(bm, key, { firstClsDirect: true });
  const ok = res.classes === row12.classes && res.nDEAD === row12.DEAD && res.nLive === row12.live &&
    res.nHardFpp === row12.hardFpp && res.nD2 === row12.D2 && res.nD3 === row12.D3 && res.nBoundD3 === row12.boundD3 &&
    res.prinLive === row12.pl && res.catMain === row12.main && res.catFlip === row12.flip && res.catBoth === row12.both &&
    res.catNeither === row12.neither && res.unreal === row12.unreal && res.unres === 0;
  check(ok, `e19 S2 ${key}: mismatch vs e12 row`);
  e19V2sumNeither += res.catNeither; e19V2sumBound += res.nBoundD3;
  if (ok) e19V2ok++;
  console.log(`  V2 ${key} classes=${res.classes} pl=${res.prinLive} census ${res.catMain}/${res.catFlip}/${res.catBoth}/${res.catNeither} unreal=${res.unreal} maxlam=${res.maxLam} diffAlg=${res.diffAlg}/${res.diffAlgCls} ${ok ? 'MATCH' : 'MISMATCH'}`);
}
console.log(`S2: ${e19V2ok}/57 e19 branches reproduced e12 machine columns exactly`);
check(e19V2sumNeither === 412, `e19 S2: neither sum ${e19V2sumNeither} != 412`);
check(e19V2sumBound === 5032, `e19 S2: boundD3 sum ${e19V2sumBound} != 5032`);
console.log(`S2: e19 judged-57 exact neither = ${e19V2sumNeither} (e12: 412), boundD3 sum = ${e19V2sumBound} (e12: 5032)`);
console.log(`E15_TOTAL_BAD=${BAD}`);
