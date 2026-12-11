// ---------------- S2: wave-6i out-of-scope 判定（e19 interleaved walk-judge・G1 ゲート）----------------
// G1 ゲート: e19JudgeBranch（walk A + events=0 短絡 + events>0 re-walk・O(1) メモリ・
// mid-cycle ckpt）で pos(639097,575521) を再判定し、出版 e17w6i run2 の stdout
// （w6i-run2.log, sha 8c5140f3...）と byte 比較する。
// 意図する stdout 差分は「S2 バナー行 1 行のみ」（バナーはドライバ記述であり判定
// 結果ではないため）。W 行・neither-point 行・S3 は出版版と逐語同一でなければならない。
// REFRESH NOTE: S3 constants assert the wave-6f-landed baseline exactly as the published
// w6i run did (kept boundD3 6494, e15WBound 152). Do NOT refresh them for the G1 byte
// comparison; a refresh would change S3 and break the gate.
console.log('=== S2: wave-6i out-of-scope judgment, e19 G1 gate (1 branch: pos(639097,575521); e19 interleaved walk-judge: pure-CF walk A with mid-cycle checkpoints every E19_MID_K steps, events=0 cycles judged free via the probe-verified short-circuit, the single eventful cycle judged via one targeted re-walk collecting T/CPev/CPpi; O(1) walk memory, no stride storage; target: byte-identical stdout vs the published e17w6i run2 (w6i-run2.log) except this S2 banner line; resume with E19_RESUME=1) ===');
const E15_WAVE1 = ['pos(639097,575521)'];
const E19_CKPT_DIR = 'e19-ckpt-w6i-g1';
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
