// ---------------- S2: wave-6i out-of-scope 判定（streaming + e16 checkpoint/resume）----------------
// REFRESH NOTE: baseline written 2026-12-10T22:15Z with wave-6f landed (Amendment
// 9, commit 3cf963c3) and wave-6h in flight (this lane, e16-ckpt-w6h-run1). The
// S3 constants below assert the w6f-landed baseline (kept boundD3 6646 -> 6494
// after this branch's own 152). Before the production run, if the w6h amendment
// (pos(8875105,825266), boundD3 24), the w6g amendment (neg(1338397,1020548),
// boundD3 1770), the w6c amendment (pos(301729,60817), boundD3 896) or the w6e
// amendment (pos(2026009,53353), boundD3 3216) have landed on main, refresh S3
// the same way: move each landed branch's boundD3 out of `remaining` (subtract
// from the kept sum) and add its published exact neither to the newBound sum;
// then re-derive the two check constants (e15WBound stays 152; remaining
// changes). Regenerate the bundle with make_e17w6i.py after editing this file.
console.log('=== S2: wave-6i out-of-scope judgment (1 branch: pos(639097,575521), e16-class; the bigd4 census (data/census-bigd4-first.log) measured cycle#1 lam=484,088,358 with 38/624 groups assigned in FIRST-ONLY mode (624 classes, hardFpp 158, boundD3 152, nLive 360), so the per-cycle lambda is within the e16/e17 storage limits and the branch is judgeable end-to-end; this run uses the e17 flat-stride driver with E15_WALK_CAP=6000000000 and inter-cycle checkpoints: 1 cycle = max loss unit; resume with E16_RESUME=1 until the checkpoint reads complete=true; baseline chain at run start: waves 1-4 + 6a + 6b + 6f (Amendment 9) published, w6c/w6e/w6g/w6h in flight - see REFRESH NOTE above) ===');
const E15_WAVE1 = ['pos(639097,575521)'];
const E16_CKPT_DIR = 'e16-ckpt-w6i-pair';
let e15WNeither = 0, e15WBound = 0, e15WClasses = 0, e15WConstr = 0, e15WConstrSkip = 0, e15WDone = false;
for (const key of E15_WAVE1) {
  const bm = branchModels.get(key);
  check(4n * bm.D >= E15_NUMMAX, `e15 S2 ${key}: in-scope?!`);
  let res = null;
  try {
    res = e15JudgeBranch(bm, key, { construct: true, firstClsDirect: true, e16: { dir: E16_CKPT_DIR, resume: process.env.E16_RESUME === '1', timeBudgetSec: Number(process.env.E16_BUDGET || 0) } });
  } catch (e) {
    if (e.message === 'E16_BUDGET' || e.message === 'E16_KILLED') {
      const st = JSON.parse(require('fs').readFileSync(E16_CKPT_DIR + '/' + key.replace(/[^A-Za-z0-9]/g, '_') + '.e16ckpt.json', 'utf8'));
      console.log(`  W ${key} E16 partial: ${e.message} at a cycle boundary; checkpoint cyclesDone=${st.cyclesDone} assigned=${st.assigned.length} unresJudged=${st.unresJudged} neitherConstr=${st.neitherConstr.length} catNeither=${st.counts.catNeither} prinLive=${st.counts.prinLive} (resume with E16_RESUME=1)`);
      console.log(`E15_PARTIAL=1`);
    } else throw e;
  }
  if (!res) break;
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
  e15WDone = true;
}

// ---------------- S3: 上界算術 ----------------
if (e15WDone) {
  console.log('=== S3: neither-orbit bound arithmetic ===');
  const totalOos = 20020; // e12 published: kept boundD3 on 38 out-of-scope branches
  const prevJudged = 8398; // waves 1-4 (published run7/run8): 28 branches, boundD3 sum
  const w6aBound = 2144, w6bBound = 688; // published wave-6a/6b (run9-12)
  const w6aNeither = 346, w6bNeither = 48; // published wave-6a/6b exact neither (pinned constants)
  const w6fBound = 2144, w6fNeither = 346; // published wave-6f (Amendment 9, commit 3cf963c3): pos(471745,99793) exact neither 346
  const remaining = totalOos - prevJudged - w6aBound - w6bBound - w6fBound - e15WBound;
  const newBound = 412 + 730 + w6aNeither + w6bNeither + w6fNeither + e15WNeither + remaining;
  check(e15WBound === 152, `e15 S3: wave-6i boundD3 ${e15WBound} != 152`);
  check(remaining === 6494, `e15 S3: remaining boundD3 ${remaining} != 6494`);
  console.log(`wave-6i: ${E15_WAVE1.length} branch judged (${e15WClasses} classes), boundD3 ${e15WBound} -> exact neither ${e15WNeither}, constructions ${e15WConstr} (skip ${e15WConstrSkip})`);
  console.log(`neither-orbit (class-level) bound, operative chain at run start (waves 1-4 + 6a + 6b + 6f published): 20432 -> 18060 (wave-1) -> 14788 (wave-2) -> 13368 (wave-3) -> 12764 (wave-4, published) -> 10966 (wave-6a) -> 10326 (wave-6b, published) -> 8528 (wave-6f, published, Amendment 9) -> ${newBound} (wave-6i: pos(639097,575521) judged; = 412 + 730 published exact neither + 346 (w6a) + 48 (w6b) + 346 (w6f) + wave-6i exact neither ${e15WNeither} + kept boundD3 ${remaining} = pos(301729,60817) 896 + pos(2026009,53353) 3216 + neg(1338397,1020548) 1770 + neg(2992580,1533781) 474 + pos(8875105,825266) 24 + neg(17305348,12046613) 114)`);
  console.log(`E15_TOTAL_BAD=${BAD}`);
} else {
  console.log(`E15_TOTAL_BAD=${BAD} (partial: S3 skipped, see E15_PARTIAL=1)`);
}
