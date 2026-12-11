// ---------------- S2: wave-6k out-of-scope 判定（e19 interleaved walk-judge・route B 引き取り）----------------
// ROUTE B (decided 2026-12-11T03:2xZ by the long-term lane, delegated by the
// 02:52Z family entry): the e18 pass-1 measure walk of neg(17305348,12046613)
// (cycle#1 lam=18,277,526,188 events=0 groups=210/225 classes landed 03:14Z,
// M line in runs/w6k-measure1.log) is ADOPTED mid-flight by the e19 driver via
// convert_e18_to_e19.py (closedPending + walkNext): cycle#1's 210 groups are
// judged FREE at resume (events=0 short-circuit), cycle#2 resumes from the
// adopted pos (no e18 step is lost), and every subsequent cycle is judged at
// close (short-circuit when events=0, one targeted re-walk when events>0).
// Route C (finish the e18 measure, then pass-2) died by measurement: lambda_1
// = 18.3G > any session window. Route A (e17 stride pass-2 from scratch) would
// re-walk ~2*Sum(lambda). Route B preserves the 18.8G steps already walked.
// Adoption window: cyclesDone == 1 only (at cyclesDone >= 2 the e18 ckpt's
// flat assigned union loses the cycle->group split); this run starts inside
// the window. The e19m ckpt (walk + judged state) is the authoritative record;
// resume with E19_RESUME=1 across sessions until the W line lands.
// REFRESH NOTE: baseline refreshed 2026-12-11T02:31Z with wave-6f (Amendment
// 9, commit 3cf963c3), wave-6i (Amendment 11, commit 6ddf7429c6) and wave-6c
// (Amendment 7, commit a517fd48fc) landed on main; w6e/w6g/w6h/w6j still in
// flight or e18-class (w6g run8 walking from cyclesDone=11; w6h EXCEEDED >6G
// e18-class; w6j pass-1 measure ~938/1050; w6e unstarted).
// The S3 constants below assert the w6f+w6i+w6c-landed baseline (kept boundD3
// 5598 -> 5484 after this branch's own 114). Before the production run, if the
// w6e amendment (pos(2026009,53353), boundD3 3216), the w6g amendment
// (neg(1338397,1020548), boundD3 1770), the w6h amendment (pos(8875105,825266),
// boundD3 24) or the w6j amendment (neg(2992580,1533781), boundD3 474) have
// landed on main, refresh S3 the same way: move each landed branch's boundD3
// out of `remaining` (subtract from the kept sum) and add its published exact
// neither to the newBound sum; then re-derive the two check constants
// (e15WBound stays 114; remaining changes).
// Regenerate the bundle with make_e19kit.py after editing this file.
console.log('=== S2: wave-6k out-of-scope judgment (1 branch: neg(17305348,12046613), e18-class per the e18 pass-1 measure: cycle#1 lambda=18,277,526,188 events=0 groups=210/225 classes (landed 03:14Z), 18144 classes, hardFpp 4788, D2=0, D3=4674, boundD3 114, nLive 270, DEAD 6804, primUnion 5; this run is ROUTE B of the e18 two-pass design: the e19 driver ADOPTS the e18 measure walk mid-flight (convert_e18_to_e19.py, closedPending+walkNext; cycle#1 judged free via the events=0 short-circuit, cycle#2 resumed from the adopted pos), then interleaves pure-CF walk A with per-cycle judgment (mid-cycle checkpoints every E19_MID_K steps; events=0 cycles judged free, events>0 cycles judged via one targeted re-walk; O(1) walk memory, no stride storage); the e19m ckpt is the authoritative record, resume with E19_RESUME=1 until the W line lands; baseline chain at run start: waves 1-4 + 6a + 6b + 6f (Amendment 9) + 6i (Amendment 11) + 6c (Amendment 7) published, w6e/w6g/w6h/w6j in flight - see REFRESH NOTE above) ===');
const E15_WAVE1 = ['neg(17305348,12046613)'];
const E19_CKPT_DIR = 'e19-ckpt-w6k-run1';
let e15WNeither = 0, e15WBound = 0, e15WClasses = 0, e15WConstr = 0, e15WConstrSkip = 0, e15WDone = false;
for (const key of E15_WAVE1) {
  const bm = branchModels.get(key);
  check(4n * bm.D >= E15_NUMMAX, `e15 S2 ${key}: in-scope?!`);
  let res = null;
  try {
    res = e19JudgeBranch(bm, key, { construct: true, firstClsDirect: true, e19: { dir: E19_CKPT_DIR, resume: process.env.E19_RESUME === '1', killMid: process.env.E19_KILL_MID === '1', killAfter: Number(process.env.E19_KILL_AFTER || 0), timeBudgetSec: Number(process.env.E19_BUDGET || 0) } });
  } catch (e) {
    if (e.message === 'E19_PARTIAL' || e.message === 'E19_KILLED' || e.message === 'E19_KILLED_MID') {
      const st = JSON.parse(require('fs').readFileSync(E19_CKPT_DIR + '/' + key.replace(/[^A-Za-z0-9]/g, '_') + '.e19ckpt.json', 'utf8'));
      console.log(`  W ${key} E19 partial: ${e.message} (checkpoint cyclesDone=${st.cyclesDone} assigned=${st.assigned.length} midCycle=${st.midCycle ? st.midCycle.phase + ' pos=' + st.midCycle.pos : 'no'} catNeither=${st.counts.catNeither} prinLive=${st.counts.prinLive}; resume with E19_RESUME=1)`);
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
  check(e15WBound === 114, `e15 S3: wave-6k boundD3 ${e15WBound} != 114`);
  check(remaining === 5484, `e15 S3: remaining boundD3 ${remaining} != 5484`);
  console.log(`wave-6k: ${E15_WAVE1.length} branch judged (${e15WClasses} classes), boundD3 ${e15WBound} -> exact neither ${e15WNeither}, constructions ${e15WConstr} (skip ${e15WConstrSkip})`);
  console.log(`neither-orbit (class-level) bound, operative chain at run start (waves 1-4 + 6a + 6b + 6f + 6i + 6c published): 20432 -> 18060 (wave-1) -> 14788 (wave-2) -> 13368 (wave-3) -> 12764 (wave-4, published) -> 10966 (wave-6a) -> 10326 (wave-6b, published) -> 8528 (wave-6f, published, Amendment 9) -> 8380 (wave-6i, published, Amendment 11) -> 7490 (wave-6c, published, Amendment 7) -> ${newBound} (wave-6k: neg(17305348,12046613) judged; = 412 + 730 published exact neither + 346 (w6a) + 48 (w6b) + 346 (w6f) + 4 (w6i) + 6 (w6c) + wave-6k exact neither ${e15WNeither} + kept boundD3 ${remaining} = pos(2026009,53353) 3216 + neg(1338397,1020548) 1770 + pos(8875105,825266) 24 + neg(2992580,1533781) 474)`);
  console.log(`E15_TOTAL_BAD=${BAD}`);
} else {
  console.log(`E15_TOTAL_BAD=${BAD} (partial: S3 skipped, see E15_PARTIAL=1)`);
}
