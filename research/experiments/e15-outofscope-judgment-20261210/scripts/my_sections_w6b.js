// ---------------- S2: wave-6b out-of-scope 判定（streaming）----------------
console.log('=== S2: wave-6b out-of-scope judgment (1 branch: pos(313921,113797); session lean census measured 6 cycles, all lam in [154345498, 154371836], sum-lambda 926137584, all 1746 groups assigned, unresReduce=0; run with E15_WALK_CAP=900000000 >= maxlam 154371836, streaming per-cycle judgment) ===');
const E15_WAVE1 = ['pos(313921,113797)'];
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
  const wave6aBound = 2144; // wave-6a (this amendment, run pair): pos(2062141,205)
  const NEITHER_A = /*W6A-NEITHER*/346; // wave-6a exact neither, pinned from its published run pair (same amendment)
  const remaining = totalOos - prevJudged - wave6aBound - e15WBound;
  const newBound = 412 + 730 + NEITHER_A + e15WNeither + remaining;
  check(e15WBound === 688, `e15 S3: wave-6b boundD3 ${e15WBound} != 688`);
  check(remaining === 8790, `e15 S3: remaining boundD3 ${remaining} != 8790`);
  console.log(`wave-6b: ${E15_WAVE1.length} branch judged (${e15WClasses} classes), boundD3 ${e15WBound} -> exact neither ${e15WNeither}, constructions ${e15WConstr} (skip ${e15WConstrSkip})`);
  console.log(`neither-orbit (class-level) bound: 20432 -> 18060 (wave-1) -> 14788 (wave-2) -> 13368 (wave-3) -> 12764 (wave-4, published) -> [wave-6a] -> ${newBound} (wave-6b: pos(313921,113797) judged; = 412 + 730 published exact neither + wave-6a exact neither ${NEITHER_A} + wave-6b exact neither ${e15WNeither} + kept boundD3 ${remaining} = 5360 wave-5 pending (pos(2026009,53353)/pos(471745,99793), not judged in this run) + 3430 five smaller unjudged)`);
  console.log(`E15_TOTAL_BAD=${BAD}`);
}
