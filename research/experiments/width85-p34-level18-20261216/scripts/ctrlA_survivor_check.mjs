// ctrlA_survivor_check.mjs — CTRL-A (w=26 L=12) の生残行集合 S* の直接 witness 検証（独立実装）。
// 掃引機と同じ6法 REST=[19,23,7,29,43,47] のもとで、出版済み S*={0,1,3,4,7,10,15,18,21,22,24,25}
// の全行が同一 (a,u) で QR(m) を通過する witness (a,u) が各法に存在することを全数走査で確認する。
// また「S* に属さない行を1つ追加すると全法で必ず殺される」ことを確認し、S* が 12 行の極大である
// ことも検証する（掃引の uniqueSurvivors=1 と独立に整合）。
// 依存なし・決定的。
const REST = [19, 23, 7, 29, 43, 47];
const getQR = (m) => { const s = new Uint8Array(m); for (let x = 0; x < m; x++) s[(x * x) % m] = 1; return s; };
const Sstar = [0, 1, 3, 4, 7, 10, 15, 18, 21, 22, 24, 25];
function witnessFor(rows, m) {
  const qr = getQR(m);
  const wits = [];
  for (let a = 0; a < m; a++) for (let u = 0; u < m; u++) {
    let ok = true;
    for (const i of rows) { let v = (a - (4 * i * i) % m - (u * i) % m) % m; if (v < 0) v += m; if (!qr[v]) { ok = false; break; } }
    if (ok) wits.push([a, u]);
    if (wits.length >= 3) return wits;
  }
  return wits;
}
const out = { S: Sstar, moduli: {} };
let allHave = true;
for (const m of REST) {
  const w = witnessFor(Sstar, m);
  out.moduli[m] = { witnessCountSampled: w.length, witnesses: w };
  if (w.length === 0) allHave = false;
}
// maximality: adding any other row 0..25 kills (some modulus has no witness)
let maxOK = true; const killedBy = [];
for (let r = 0; r < 26; r++) {
  if (Sstar.includes(r)) continue;
  const rows = [...Sstar, r];
  let alive = true;
  for (const m of REST) { if (witnessFor(rows, m).length === 0) { alive = false; killedBy.push({ row: r, killedByM: m }); break; } }
  if (alive) maxOK = false;
}
out.S_passes_all_moduli = allHave;
out.S_is_maximal_13th_row_always_killed = maxOK;
out.killedBySample = killedBy.slice(0, 5);
console.log(JSON.stringify(out, null, 1));
