// ---------------- T: e16 checkpoint/resume 検証 ----------------
console.log('=== T: e16 checkpoint/resume validation (kill-after-cycle + resume must reproduce the monolithic result exactly; in-scope small branches, seconds per judgment) ===');
const E16T_BRANCHES = ['neg(2137,1220)', 'pos(2957,10)'];
const E16T_DIR = 'e16test-ckpt';
function e16tSan(key) { return key.replace(/[^A-Za-z0-9]/g, '_'); }
function e16tWLine(tag, key, res) {
  console.log(`  ${tag} ${key} classes=${res.classes} pl=${res.prinLive} census ${res.catMain}/${res.catFlip}/${res.catBoth}/${res.catNeither} unreal=${res.unreal} maxlam=${res.maxLam} maxwin=${res.maxWin} unres=${res.unres} constr=${res.constr} skip=${res.constrSkip} diffAlg=${res.diffAlg}/${res.diffAlgCls} nconstr=${res.neitherConstr.length}`);
}
function e16tDeepEq(a, b) {
  const fields = ['classes', 'nDEAD', 'nLive', 'nHardFpp', 'nD2', 'nD3', 'nBoundD3', 'prinLive', 'unreal', 'catMain', 'catFlip', 'catBoth', 'catNeither', 'unres', 'constr', 'constrSkip', 'maxLam', 'maxWin', 'deadPrin', 'nolockPrin', 'j2tPrin', 'diffAlg', 'diffAlgCls'];
  for (const f of fields) if (a[f] !== b[f]) { console.log(`    field ${f}: ${a[f]} != ${b[f]}`); return false; }
  if (a.neitherConstr.length !== b.neitherConstr.length) { console.log(`    nconstr ${a.neitherConstr.length} != ${b.neitherConstr.length}`); return false; }
  const sa = a.neitherConstr.slice().sort((x, y) => x.fph - y.fph || x.i - y.i);
  const sb = b.neitherConstr.slice().sort((x, y) => x.fph - y.fph || x.i - y.i);
  for (let k = 0; k < sa.length; k++) {
    if (sa[k].i !== sb[k].i || sa[k].fph !== sb[k].fph || String(sa[k].g) !== String(sb[k].g) || String(sa[k].z) !== String(sb[k].z) || String(sa[k].alpha) !== String(sb[k].alpha) || String(sa[k].gamma) !== String(sb[k].gamma)) {
      console.log(`    nconstr[${k}] differ: fph ${sa[k].fph}/${sb[k].fph} i ${sa[k].i}/${sb[k].i}`); return false;
    }
  }
  return true;
}
let e16tFail = 0, e16tKilledBranches = 0;
for (const key of E16T_BRANCHES) {
  const bm = branchModels.get(key);
  const dir = E16T_DIR + '/' + e16tSan(key);
  // T1: monolithic（checkpoint 無効・fast driver と同一コードパス）
  const r1 = e15JudgeBranch(bm, key, { construct: true, firstClsDirect: true });
  e16tWLine('T1', key, r1);
  check(r1.unres === 0, `T1 ${key}: unres ${r1.unres}`);
  // T2: checkpoint + kill after 1 cycle
  let killed = false;
  try { e15JudgeBranch(bm, key, { construct: true, firstClsDirect: true, e16: { dir, killAfter: 1 } }); }
  catch (e) { if (e.message === 'E16_KILLED') killed = true; else throw e; }
  console.log(`  T2 ${key}: killAfter=1 -> ${killed ? 'E16_KILLED as expected' : 'NO KILL (single-cycle branch; resume path not exercised)'}`);
  if (!killed) continue;
  e16tKilledBranches++;
  // T2b: resume + kill again（複数世代 checkpoint・cyclesDone 累積）
  let killed2 = false;
  try { e15JudgeBranch(bm, key, { construct: true, firstClsDirect: true, e16: { dir, resume: true, killAfter: 1 } }); }
  catch (e) { if (e.message === 'E16_KILLED') killed2 = true; else throw e; }
  console.log(`  T2b ${key}: resume + killAfter=1 -> ${killed2 ? 'E16_KILLED again (multi-generation checkpoint)' : 'completed during T2b (branch has exactly 2 cycles)'}`);
  // T3: resume to completion
  const r2 = e15JudgeBranch(bm, key, { construct: true, firstClsDirect: true, e16: { dir, resume: true } });
  e16tWLine('T3', key, r2);
  // T4: 全フィールド比較
  const eq = e16tDeepEq(r1, r2);
  console.log(`  T4 ${key}: monolithic == killed+resumed : ${eq ? 'IDENTICAL' : 'DIFFER'}`);
  if (!eq) e16tFail++;
  // T5: 完了 checkpoint の監査
  const st = JSON.parse(require('fs').readFileSync(dir + '/' + e16tSan(key) + '.e16ckpt.json', 'utf8'));
  console.log(`  T5 ${key}: final checkpoint complete=${st.complete} assigned=${st.assigned.length} cyclesDone=${st.cyclesDone} unresJudged=${st.unresJudged} neitherConstr=${st.neitherConstr.length}`);
  if (st.complete !== true) e16tFail++;
}
check(e16tFail === 0, `e16 test: ${e16tFail} failures`);
check(e16tKilledBranches >= 1, `e16 test: no multi-cycle branch exercised (kill never fired)`);
console.log(`E16_TEST_${e16tFail === 0 && e16tKilledBranches >= 1 ? 'PASS' : 'FAIL'}`);
console.log(`E15_TOTAL_BAD=${BAD}`);
