// ---------------- S2: wave-6d out-of-scope 判定（streaming）----------------
console.log('=== S2: wave-6d out-of-scope judgment (1 branch: pos(2026009,53353), the largest remaining kept-boundD3 branch; session lean census (my_e15census2.js = base_head.js + my_tail2.js) measured 8 cycles {858519286, 858546724, 429266101, 429230829, 858595550, 858563786, 429279165, 429266745}, sum-lambda 5151268186, all 7191 groups assigned, unresReduce=0, MY_TOTAL_BAD=0; run with E15_WALK_CAP=900000000 >= maxlam 858595550, streaming per-cycle judgment) ===');
const E15_WAVE1 = ['pos(2026009,53353)'];
let e15WNeither = 0, e15WBound = 0, e15WClasses = 0, e15WConstr = 0, e15WConstrSkip = 0;
for (const key of E15_WAVE1) {
  const bm = branchModels.get(key);
  check(4n * bm.D >= E15_NUMMAX, `e15 S2 ${key}: in-scope?!`);
  const res = e15JudgeBranch(bm, key, { construct: true, firstClsDirect: true });
  check(res.unres === 0, `e15 S2 ${key}: ${res.unres} unresolved classes`);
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
  const prevJudged = 8398; // waves 1-4 (published run7/run8): 28 branches, boundD3 sum
  const w6aBound = 2144, w6bBound = 688; // published wave-6a/6b (run9-12)
  const w6aNeither = 346, w6bNeither = 48; // published wave-6a/6b exact neither (pinned constants)
  const remaining = totalOos - prevJudged - w6aBound - w6bBound - e15WBound;
  const newBound = 412 + 730 + w6aNeither + w6bNeither + e15WNeither + remaining;
  check(e15WBound === 3216, `e15 S3: wave-6d boundD3 ${e15WBound} != 3216`);
  check(remaining === 5574, `e15 S3: remaining boundD3 ${remaining} != 5574`);
  console.log(`wave-6d: ${E15_WAVE1.length} branch judged (${e15WClasses} classes), boundD3 ${e15WBound} -> exact neither ${e15WNeither}, constructions ${e15WConstr} (skip ${e15WConstrSkip})`);
  console.log(`neither-orbit (class-level) bound: 20432 -> 18060 (wave-1) -> 14788 (wave-2) -> 13368 (wave-3) -> 12764 (wave-4, published) -> 10966 (wave-6a) -> 10326 (wave-6b, published) -> ${newBound} (wave-6d: pos(2026009,53353) judged; = 412 + 730 published exact neither + 346 (w6a) + 48 (w6b) + wave-6d exact neither ${e15WNeither} + kept boundD3 ${remaining} = pos(471745,99793) 2144 + neg(1338397,1020548) 1770 + pos(301729,60817) 896 + neg(2992580,1533781) 474 + pos(639097,575521) 152 + neg(17305348,12046613) 114 + pos(8875105,825266) 24)`);
  console.log(`E15_TOTAL_BAD=${BAD}`);
}
