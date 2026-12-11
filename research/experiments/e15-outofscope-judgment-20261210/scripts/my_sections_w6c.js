// ---------------- S2: wave-6c out-of-scope 判定（streaming・e16 checkpoint/resume driver）----------------
console.log('=== S2: wave-6c out-of-scope judgment (1 branch: pos(301729,60817); session lean census measured 180 cycles, all lam in [14091095, 28216948], sum-lambda 3807232302, all 14688 groups assigned, unresReduce=0; run with E15_WALK_CAP=900000000 >= maxlam 28216948, streaming per-cycle judgment under the e16 checkpoint/resume driver: per-cycle checkpoints in E16_CKPT_DIR, resume with E16_RESUME=1, soft budget E16_TIME_BUDGET_SEC; the e16test T4 gate proved monolithic == kill+resume on all fields, so a resumed execution reproduces the monolithic log) ===');
const E15_WAVE1 = ['pos(301729,60817)'];
let e15WNeither = 0, e15WBound = 0, e15WClasses = 0, e15WConstr = 0, e15WConstrSkip = 0;
let e15Incomplete = false;
for (const key of E15_WAVE1) {
  const bm = branchModels.get(key);
  check(4n * bm.D >= E15_NUMMAX, `e15 S2 ${key}: in-scope?!`);
  let res = null;
  try {
    res = e15JudgeBranch(bm, key, { construct: true, firstClsDirect: true,
      e16: { dir: process.env.E16_CKPT_DIR || ('e16-ckpt-' + key.replace(/[^A-Za-z0-9]/g, '_')),
             resume: process.env.E16_RESUME === '1',
             timeBudgetSec: Number(process.env.E16_TIME_BUDGET_SEC || 0) } });
  } catch (e) {
    if (e.message === 'E16_KILLED' || e.message === 'E16_BUDGET') {
      console.log(`  INCOMPLETE ${key}: ${e.message} - per-cycle checkpoint written; resume the same command with E16_RESUME=1 and the same E16_CKPT_DIR`);
      e15Incomplete = true;
      continue;
    } else throw e;
  }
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

// ---------------- S3: 上界算術（完走時のみ）----------------
if (e15Incomplete) {
  console.log(`E15_TOTAL_BAD=${BAD}`);
  console.log(`S3 SKIPPED: judgment incomplete (checkpoint exists; the next resume completes S2 and then asserts S3)`);
} else {
console.log('=== S3: neither-orbit bound arithmetic ===');
{
  const totalOos = 20020; // e12 published: kept boundD3 on 38 out-of-scope branches
  const prevJudged = 8398; // waves 1-4 (published run7/run8): 28 branches, boundD3 sum
  const wave6aBound = 2144; // wave-6a (published run pair): pos(2062141,205)
  const NEITHER_A = /*W6A-NEITHER*/346; // wave-6a exact neither, pinned from its published run pair
  const wave6bBound = 688; // wave-6b (published run pair): pos(313921,113797)
  const NEITHER_B = /*W6B-NEITHER*/48; // wave-6b exact neither, pinned from its published run pair
  const remaining = totalOos - prevJudged - wave6aBound - wave6bBound - e15WBound;
  const newBound = 412 + 730 + NEITHER_A + NEITHER_B + e15WNeither + remaining;
  check(e15WBound === 896, `e15 S3: wave-6c boundD3 ${e15WBound} != 896`);
  check(remaining === 7894, `e15 S3: remaining boundD3 ${remaining} != 7894`);
  console.log(`wave-6c: ${E15_WAVE1.length} branch judged (${e15WClasses} classes), boundD3 ${e15WBound} -> exact neither ${e15WNeither}, constructions ${e15WConstr} (skip ${e15WConstrSkip})`);
  console.log(`neither-orbit (class-level) bound: 20432 -> 18060 (wave-1) -> 14788 (wave-2) -> 13368 (wave-3) -> 12764 (wave-4, published) -> 10966 (wave-6a) -> 10326 (wave-6b) -> ${newBound} (wave-6c: pos(301729,60817) judged; = 412 + 730 published exact neither + wave-6a exact neither ${NEITHER_A} + wave-6b exact neither ${NEITHER_B} + wave-6c exact neither ${e15WNeither} + kept boundD3 ${remaining} = 5360 wave-5 pending (pos(2026009,53353)/pos(471745,99793), not judged in this run) + 2534 five e16-class unjudged)`);
  console.log(`E15_TOTAL_BAD=${BAD}`);
}
}
