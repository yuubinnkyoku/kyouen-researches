// ---------------- S1: 検証（57 in-scope 分岐の全列再現）----------------
console.log('=== S1: e15 machine validation vs e12 (57 in-scope branches, full class-level reproduction) ===');
let e15SumNeither57 = 0, e15SumBound57 = 0, e15V1ok = 0;
for (const [key, row12] of e13E12Rows) {
  const bm = branchModels.get(key);
  check(4n * bm.D < E15_NUMMAX, `e15 S1 ${key}: not in-scope`);
  const res = e15JudgeBranch(bm, key, { firstClsDirect: true });
  const ok = res.classes === row12.classes && res.nDEAD === row12.DEAD && res.nLive === row12.live &&
    res.nHardFpp === row12.hardFpp && res.nD2 === row12.D2 && res.nD3 === row12.D3 && res.nBoundD3 === row12.boundD3 &&
    res.prinLive === row12.pl && res.catMain === row12.main && res.catFlip === row12.flip && res.catBoth === row12.both &&
    res.catNeither === row12.neither && res.unreal === row12.unreal && res.unres === 0;
  check(ok, `e15 S1 ${key}: mismatch vs e12 row`);
  e15SumNeither57 += res.catNeither; e15SumBound57 += res.nBoundD3;
  if (ok) e15V1ok++;
  console.log(`  V1 ${key} classes=${res.classes} pl=${res.prinLive} census ${res.catMain}/${res.catFlip}/${res.catBoth}/${res.catNeither} unreal=${res.unreal} maxlam=${res.maxLam} diffAlg=${res.diffAlg}/${res.diffAlgCls} ${ok ? 'MATCH' : 'MISMATCH'}`);
}
console.log(`S1: ${e15V1ok}/57 branches reproduced e12 machine columns exactly (cycle column not compared; e12 cycle is not maxlam, see README)`);
check(e15SumNeither57 === 412, `e15 S1: neither sum ${e15SumNeither57} != 412`);
check(e15SumBound57 === 5032, `e15 S1: boundD3 sum ${e15SumBound57} != 5032`);
console.log(`S1: judged-57 exact neither = ${e15SumNeither57} (e12: 412), boundD3 sum = ${e15SumBound57} (e12: 5032)`);

// ---------------- S2: wave-1 out-of-scope 判定 ----------------
console.log('=== S2: wave-1 out-of-scope judgment (13 branches, session-measured lambda <= 1.5M) ===');
const E15_WAVE1 = ['neg(33973,17876)', 'neg(46804,28013)', 'pos(21865,3074)', 'neg(13108,9113)', 'neg(10996,7877)', 'neg(24373,12356)', 'pos(28225,1261)', 'neg(8465,8356)', 'pos(53954,5017)', 'neg(67076,46693)', 'pos(53353,1405)', 'neg(36037,18721)', 'pos(10933,3265)'];
let e15WNeither = 0, e15WBound = 0, e15WClasses = 0, e15WConstr = 0, e15WConstrSkip = 0;
for (const key of E15_WAVE1) {
  const bm = branchModels.get(key);
  check(4n * bm.D >= E15_NUMMAX, `e15 S2 ${key}: in-scope?!`);
  const res = e15JudgeBranch(bm, key, { construct: true, firstClsDirect: true });
  check(res.nBoundD3 === branchBoundD3.get(key), `e15 S2 ${key}: boundD3 ${res.nBoundD3} != e11 ${branchBoundD3.get(key)}`);
  e15WNeither += res.catNeither; e15WBound += res.nBoundD3; e15WClasses += res.classes;
  e15WConstr += res.constr; e15WConstrSkip += res.constrSkip;
  console.log(`  W ${key} classes=${res.classes} DEAD=${res.nDEAD} live=${res.nLive} hardFpp=${res.nHardFpp} D2=${res.nD2} D3=${res.nD3} boundD3=${res.nBoundD3} | pl=${res.prinLive} census main=${res.catMain} flip=${res.catFlip} both=${res.catBoth} neither=${res.catNeither} unreal=${res.unreal} | maxlam=${res.maxLam} maxwin=${res.maxWin} unres=${res.unres} constr=${res.constr} constrSkip=${res.constrSkip} diffAlg=${res.diffAlg}/${res.diffAlgCls}`);
  const ncs = res.neitherConstr.slice().sort((a, b) => a.fph - b.fph || a.i - b.i);
  let printed = 0;
  for (const nc of ncs) {
    const ds = nc.alpha.toString().length;
    if (printed >= 40) { console.log(`    neither-point ${key}: ${ncs.length - printed} more constructions omitted (all verified in-run)`); break; }
    if (ds <= 5000) {
      console.log(`    neither-point ${key} class#${nc.i} g=${nc.g} z=${nc.z} alpha=${nc.alpha} gamma=${nc.gamma} (fph=${nc.fph}, ${ds} digits)`);
      printed++;
    } else {
      console.log(`    neither-point ${key} class#${nc.i} g=${nc.g} z=${nc.z} alpha-digits=${ds} gamma-digits=${nc.gamma.toString().length} (fph=${nc.fph}) [coordinates omitted: ${ds} digits, construction verified in-run]`);
      printed++;
    }
  }
}

// ---------------- S3: 上界算術 ----------------
console.log('=== S3: neither-orbit bound arithmetic ===');
{
  const totalOos = 20020; // e12 published: kept boundD3 on 38 out-of-scope branches
  const remaining = totalOos - e15WBound;
  const newBound = 412 + e15WNeither + remaining;
  check(remaining === 17580, `e15 S3: remaining boundD3 ${remaining} != 17580`);
  console.log(`wave-1: ${E15_WAVE1.length} branches judged (${e15WClasses} classes), boundD3 ${e15WBound} -> exact neither ${e15WNeither}, constructions ${e15WConstr} (skip ${e15WConstrSkip})`);
  console.log(`neither-orbit (class-level) bound: 20432 -> ${newBound} (e12 judged-57 exact neither 412 + wave-1 exact neither ${e15WNeither} + kept boundD3 ${remaining} on ${38 - E15_WAVE1.length} unjudged out-of-scope branches)`);
  console.log(`E15_TOTAL_BAD=${BAD}`);
}
