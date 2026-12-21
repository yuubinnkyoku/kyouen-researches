// ---------------- S2: wave-6e out-of-scope 判定（streaming + e16 checkpoint/resume）----------------
// REFRESH NOTE: baseline refreshed 2026-12-11T03:50Z with wave-6f (Amendment
// 9, commit 3cf963c3), wave-6i (Amendment 11, commit 6ddf7429c6) and wave-6c
// (Amendment 7, commit a517fd48fc) landed on main; w6g/w6h/w6j/w6k still in
// flight (w6g e16 walker ~cyclesDone=15; w6h EXCEEDED >6G e18-class; w6j
// pass-1 measure 938/1050; w6k e19 production walker cyclesDone=1).
// The S3 constants below assert the w6f+w6i+w6c-landed baseline (kept boundD3
// 5598 -> 2382 after this branch's own 3216). Before the production run, if
// the w6g amendment (neg(1338397,1020548), boundD3 1770), the w6h amendment
// (pos(8875105,825266), boundD3 24), the w6j amendment (neg(2992580,1533781),
// boundD3 474) or the w6k amendment (neg(17305348,12046613), boundD3 114)
// have landed on main, refresh S3 the same way: move each landed branch's
// boundD3 out of `remaining` (subtract from the kept sum) and add its
// published exact neither to the newBound sum; then re-derive the two check
// constants (e15WBound stays 3216; remaining changes).
// Regenerate the bundle with make_e17w6e.py after editing this file.
console.log('=== S2: wave-6e out-of-scope judgment (1 branch: pos(2026009,53353), e18-class per the e18 pass-1 measure (cycle#1 lam=858,519,286 events=1 groups=1178 classes=1200 measured, ckpt e18-ckpt-pos_2026009_53353_); this branch has NO prior period census (not in the bigd4 census, not in census-mid2), boundD3 3216 (the largest remaining unjudged branch, 57% of the kept boundD3), classes 7344 per the README NU-probe table; this judgment run is PASS 2 of the e18 two-pass design: run it ONLY after the pass-1 measure is complete (ckpt complete=true with maxLam), with E15_WALK_CAP set to the measured maxLam (stride storage at NU=5 is ~96 B/slot: memory-feasible for maxLam <= ~10G at the ~0.95GB budget, stride ladder s4096/s8192/s16384 covers <=~27G/54G/108G if needed); this run uses the e17 flat-stride driver with inter-cycle checkpoints: 1 cycle = max loss unit; resume with E16_RESUME=1 until the checkpoint reads complete=true with a W line; baseline chain at run start: waves 1-4 + 6a + 6b + 6f (Amendment 9) + 6i (Amendment 11) + 6c (Amendment 7) published, w6g/w6h/w6j/w6k in flight - see REFRESH NOTE above) ===');
const E15_WAVE1 = ['pos(2026009,53353)'];
const E16_CKPT_DIR = 'e16-ckpt-w6e-pair2';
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
  const w6iBound = 152, w6iNeither = 4; // published wave-6i (Amendment 11, commit 6ddf7429c6): pos(639097,575521) exact neither 4
  const w6cBound = 896, w6cNeither = 6; // published wave-6c (Amendment 7, commit a517fd48fc): pos(301729,60817) exact neither 6
  const remaining = totalOos - prevJudged - w6aBound - w6bBound - w6fBound - w6iBound - w6cBound - e15WBound;
  const newBound = 412 + 730 + w6aNeither + w6bNeither + w6fNeither + w6iNeither + w6cNeither + e15WNeither + remaining;
  check(e15WBound === 3216, `e15 S3: wave-6e boundD3 ${e15WBound} != 3216`);
  check(remaining === 2382, `e15 S3: remaining boundD3 ${remaining} != 2382`);
  console.log(`wave-6e: ${E15_WAVE1.length} branch judged (${e15WClasses} classes), boundD3 ${e15WBound} -> exact neither ${e15WNeither}, constructions ${e15WConstr} (skip ${e15WConstrSkip})`);
  console.log(`neither-orbit (class-level) bound, operative chain at run start (waves 1-4 + 6a + 6b + 6f + 6i + 6c published): 20432 -> 18060 (wave-1) -> 14788 (wave-2) -> 13368 (wave-3) -> 12764 (wave-4, published) -> 10966 (wave-6a) -> 10326 (wave-6b, published) -> 8528 (wave-6f, published, Amendment 9) -> 8380 (wave-6i, published, Amendment 11) -> 7490 (wave-6c, published, Amendment 7) -> ${newBound} (wave-6e: pos(2026009,53353) judged; = 412 + 730 published exact neither + 346 (w6a) + 48 (w6b) + 346 (w6f) + 4 (w6i) + 6 (w6c) + wave-6e exact neither ${e15WNeither} + kept boundD3 ${remaining} = neg(1338397,1020548) 1770 + pos(8875105,825266) 24 + neg(2992580,1533781) 474 + neg(17305348,12046613) 114)`);
  console.log(`E15_TOTAL_BAD=${BAD}`);
} else {
  console.log(`E15_TOTAL_BAD=${BAD} (partial: S3 skipped, see E15_PARTIAL=1)`);
}
