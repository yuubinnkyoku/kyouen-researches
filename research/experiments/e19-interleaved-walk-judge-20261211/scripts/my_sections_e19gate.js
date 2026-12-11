// ---------------- S2: e19 gate（E19_TARGET 1 分岐・ckpt + kill/resume ゲート）----------------
// e19 driver の kill/resume 等価性ゲート用。E19_TARGET に分岐キーを渡す（in-scope 可・
// ゲート専用）。E19_CKPT_DIR（既定 e19-ckpt-gate-<key>）、E19_MID_K、E19_KILL_MID=1
// （最初の mid-cycle ckpt で E19_KILLED_MID を投げる）、E19_KILL_AFTER（周期数）、
// E19_BUDGET（soft sec）。resume は E19_RESUME=1。
// 出力は出版 e17 W 行形式（neither-point 行込み）なので、kill なし完走 run と
// kill+resume 完走 run の stdout を byte 比較できる（e16test T4 パターン）。
console.log('=== S2: e19 gate (target from E19_TARGET; e19 interleaved walk-judge with mid-cycle checkpoints on walk A and re-walk; kill gates E19_KILL_MID / E19_KILL_AFTER / E19_BUDGET; resume with E19_RESUME=1) ===');
const E19_TARGET = (typeof process !== 'undefined' && process.env && process.env.E19_TARGET) || '';
check(E19_TARGET !== '', 'e19 gate: E19_TARGET env required (branch key)');
const E19_CKPT_DIR = (typeof process !== 'undefined' && process.env && process.env.E19_CKPT_DIR) || ('e19-ckpt-gate-' + E19_TARGET.replace(/[^A-Za-z0-9]/g, '_'));
const E19_BM = branchModels.get(E19_TARGET);
check(E19_BM !== undefined, `e19 gate: branch ${E19_TARGET} not in the 110-branch table`);
let e19Res = null;
try {
  e19Res = e19JudgeBranch(E19_BM, E19_TARGET, { construct: true, firstClsDirect: true, e19: { dir: E19_CKPT_DIR, resume: process.env.E19_RESUME === '1', killMid: process.env.E19_KILL_MID === '1', killAfter: Number(process.env.E19_KILL_AFTER || 0), timeBudgetSec: Number(process.env.E19_BUDGET || 0) } });
} catch (e) {
  if (e.message === 'E19_PARTIAL' || e.message === 'E19_KILLED' || e.message === 'E19_KILLED_MID') {
    const st = JSON.parse(require('fs').readFileSync(E19_CKPT_DIR + '/' + E19_TARGET.replace(/[^A-Za-z0-9]/g, '_') + '.e19ckpt.json', 'utf8'));
    console.log(`  W ${E19_TARGET} E19 partial: ${e.message} (checkpoint cyclesDone=${st.cyclesDone} assigned=${st.assigned.length} midCycle=${st.midCycle ? st.midCycle.phase + ' pos=' + st.midCycle.pos : 'no'} catNeither=${st.counts.catNeither} prinLive=${st.counts.prinLive}; resume with E19_RESUME=1)`);
    console.log(`E15_PARTIAL=1`);
  } else throw e;
}
if (e19Res) {
  check(e19Res.unres === 0, `e19 S2 ${E19_TARGET}: ${e19Res.unres} unresolved classes`);
  console.log(`  W ${E19_TARGET} classes=${e19Res.classes} DEAD=${e19Res.nDEAD} live=${e19Res.nLive} hardFpp=${e19Res.nHardFpp} D2=${e19Res.nD2} D3=${e19Res.nD3} boundD3=${e19Res.nBoundD3} | pl=${e19Res.prinLive} census main=${e19Res.catMain} flip=${e19Res.catFlip} both=${e19Res.catBoth} neither=${e19Res.catNeither} unreal=${e19Res.unreal} | maxlam=${e19Res.maxLam} maxwin=${e19Res.maxWin} unres=${e19Res.unres} constr=${e19Res.constr} constrSkip=${e19Res.constrSkip} diffAlg=${e19Res.diffAlg}/${e19Res.diffAlgCls}`);
  const ncs = e19Res.neitherConstr.slice().sort((a, b) => a.fph - b.fph || a.i - b.i);
  let printed = 0;
  for (const nc of ncs) {
    const ds = nc.alpha.toString().length;
    if (printed >= 40) { console.log(`    neither-point ${E19_TARGET}: ${ncs.length - printed} more constructions omitted (all verified in-run)`); break; }
    if (ds <= 5000) {
      console.log(`    neither-point ${E19_TARGET} class#${nc.i} g=${nc.g} z=${nc.z} alpha=${nc.alpha} gamma=${nc.gamma} (fph=${nc.fph}, ${ds} digits)`);
      printed++;
    } else {
      console.log(`    neither-point ${E19_TARGET} class#${nc.i} g=${nc.g} z=${nc.z} alpha-digits=${ds} gamma-digits=${nc.gamma.toString().length} (fph=${nc.fph}) [coordinates omitted: ${ds} digits, construction verified in-run]`);
      printed++;
    }
  }
  console.log(`E15_TOTAL_BAD=${BAD}`);
} else {
  console.log(`E15_TOTAL_BAD=${BAD} (partial: see E15_PARTIAL=1)`);
}
