// K1485 verify — probe と独立な実装による検証
// 差異化: (1) brute-force 逆元 (x∈1..m−1 の全走査), (2) orbit 構成ではなく
// seed×6変換の直接照合, (3) Math.pow による seed 構成。
// 検証内容:
//   (i)   census 全 member が既知 seed の六変換のいずれかに一致 (census ⊆ closure)
//   (ii)  閉包 ⊆ census (既知構成の六変換が census 外の指数を生まない)
//   ⇒ 両方向で census == 閉包 (精確一致)

function bfi(x: number, m: number): number { for (let a = 1; a < m; a++) if ((x * a) % m === 1) return a; return -1; }
function gcd(a: number, b: number) { while (b) { const t = a % b; a = b; b = t; } return a; }
const CENSUSES: Record<number, number[]> = {
  32: [2, 4, 6, 8, 10, 16, 22, 24, 26, 28, 30],
  64: [2, 32, 62],
  128: [2, 4, 6, 8, 16, 18, 20, 22, 32, 42, 52, 64, 76, 86, 96, 106, 108, 110, 112, 120, 122, 124, 126],
  256: [2, 8, 32, 74, 128, 182, 224, 248, 254],
  512: [2, 4, 6, 16, 32, 34, 46, 86, 100, 102, 128, 160, 170, 256, 342, 352, 384, 410, 412, 426, 466, 478, 480, 496, 506, 508, 510],
  1024: [2, 8, 128, 146, 512, 878, 896, 1016, 1022],
};
const HS: Record<number, number> = { 32: 5, 64: 6, 128: 7, 256: 8, 512: 9, 1024: 10 };
function main() {
  const out: string[] = [];
  let nChecks = 0, nErr = 0;
  const bad = (msg: string) => { nErr++; out.push("FAIL " + msg); };
  const chk = (name: string) => { nChecks++; out.push(`CHECK ${String(nChecks).padStart(2, "0")} ${name}: OK`); };
  for (const qs of Object.keys(CENSUSES)) {
    const q = +qs, h = HS[q], m = q - 1;
    const seeds: number[] = [];
    for (let i = 1; i < h; i++) if (gcd(i, h) === 1) seeds.push(Math.pow(2, i));
    if (h % 2 === 1) {
      seeds.push(6);
      let gk = 0, gm = 0;
      for (let k = 1; k < h; k++) for (let mm = 1; mm < h; mm++) { if ((2 * k) % h === 1 && (4 * mm) % h === 1) { gk = k; gm = mm; } }
      seeds.push((Math.pow(2, gk) + Math.pow(2, gm)) % m);
      seeds.push((3 * Math.pow(2, gk) + 4) % m);
    }
    seeds.push(q - 2);
    let allAttrib = true;
    for (const d of CENSUSES[q]) {
      let hit = false;
      for (const s of seeds) {
        const inv_s = bfi(s, m);
        const cands = [s, inv_s, (1 - s + m) % m];
        const inv_1ms = bfi(((1 - s) % m + m) % m, m);
        const inv_sm1 = bfi(((s - 1) % m + m) % m, m);
        if (inv_1ms >= 0) cands.push(inv_1ms);
        if (inv_sm1 >= 0 && inv_s >= 0) { cands.push((s * inv_sm1) % m); cands.push(((s - 1) * inv_s) % m); }
        for (const c of cands) if (((c % m) + m) % m === d) { hit = true; break; }
        if (hit) break;
      }
      if (!hit) { allAttrib = false; bad(`q=${q}: member ${d} はいずれの seed の六変換にも一致しない`); }
    }
    if (allAttrib) chk(`q=${q}: census 全 ${CENSUSES[q].length} member が既知 seed の六変換に直接一致 (brute-force inverse)`);
    const census = new Set<number>(CENSUSES[q]);
    let closureOK = true;
    for (const s of seeds) {
      const inv_s = bfi(s, m);
      const inv_1ms = bfi(((1 - s) % m + m) % m, m);
      const inv_sm1 = bfi(((s - 1) % m + m) % m, m);
      const cands = [s, inv_s, (1 - s + m) % m];
      if (inv_1ms >= 0) cands.push(inv_1ms);
      if (inv_sm1 >= 0 && inv_s >= 0) { cands.push((s * inv_sm1) % m); cands.push(((s - 1) * inv_s) % m); }
      for (const c of cands) { const cc = ((c % m) + m) % m; if (!census.has(cc)) { closureOK = false; bad(`q=${q}: closure 要素 ${cc} (seed ${s}) が census 外`); } }
    }
    if (closureOK) chk(`q=${q}: 六変換閉包 ⊆ census (既知構成は新 member を生まない)`);
  }
  out.push(nErr === 0 ? `VERIFY K1485 ALL_OK checks=${nChecks} errors=0` : `VERIFY K1485 FAILED checks=${nChecks} errors=${nErr}`);
  return out.join("\n") + "\n";
}
console.log(main());
