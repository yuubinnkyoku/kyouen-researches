// K1485 probe — 単項 hyperoval センサス member の完全 o-equivalence 帰属
// 主張: q ∈ {32,64,128,256,512,1024} の各 census member 集合は、既知構成 seed
//   (translation 2^i (gcd(i,h)=1), Segre 6 (h 奇), Glynn σ+γ・3σ+4 (h 奇),
//    CN3 q−2) の Theorem 2.13 六変換閉包
//   {n, 1/n, 1−n, 1/(1−n), n/(n−1), (n−1)/n}  (mod q−1)
// と精確一致する。
// 出典: Theorem 2.13 (六つの単項 o-polynomial は projectively equivalent)
//   は Brown 講義ノート (Ghent) §2.3.1 が引用する既知定理。本 kit は
//   (i) 閉包 ⊆ census (既知定理の系と整合) と (ii) census ⊆ 閉包
//   (新規类型なし・Glynn (1982) Theorem 2.14 (h≤28) の計算的確認) を検証。

function gcd(a: number, b: number) { while (b) { const t = a % b; a = b; b = t; } return a; }
function invm(n: number, m: number): number {
  let old_r = n % m, r = m, old_s = 1, s = 0;
  while (r !== 0) { const qv = Math.floor(old_r / r); let t = old_r - qv * r; old_r = r; r = t; t = old_s - qv * s; old_s = s; s = t; }
  if (old_r !== 1) return -1;
  return ((old_s % m) + m) % m;
}
function orbit6(n: number, m: number): number[] {
  const i = invm(n, m); if (i < 0) return [];
  const om = invm(((1 - n) % m + m) % m, m);
  const dm = invm(((n - 1) % m + m) % m, m);
  const s = new Set<number>();
  const add = (x: number) => s.add(((x % m) + m) % m);
  add(n); add(i); add(1 - n);
  if (om >= 0) add(om);
  if (dm >= 0) { add((n * dm) % m); add(((n - 1) * i) % m); }
  return [...s];
}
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
  let nChecks = 0;
  const ok = (name: string) => { nChecks++; out.push(`CHECK ${String(nChecks).padStart(2, "0")} ${name}: OK`); };
  for (const qStr of Object.keys(CENSUSES)) {
    const q = +qStr, h = HS[q], m = q - 1;
    const census = new Set(CENSUSES[q]);
    // 既知 seed
    const seeds: number[] = [];
    for (let i = 1; i < h; i++) if (gcd(i, h) === 1) seeds.push(1 << i);
    if (h % 2 === 1) {
      seeds.push(6);
      for (let k = 1; k < h; k++) if ((2 * k) % h === 1) {
        for (let mm = 1; mm < h; mm++) if ((4 * mm) % h === 1) {
          seeds.push(((1 << k) + (1 << mm)) % m);
          seeds.push((3 * (1 << k) + 4) % m);
        }
      }
    }
    seeds.push(q - 2);
    const closure = new Set<number>();
    const attrib: Record<number, string> = {};
    for (const s of seeds) {
      for (const e of orbit6(s, m)) {
        closure.add(e);
        if (!(e in attrib)) attrib[e] = s === q - 2 ? "reg(q-2)" : (s === 6 ? "Segre" : ((s & (s - 1)) === 0 ? "T2^" + Math.round(Math.log2(s)) : "Glynn"));
      }
    }
    const missing = [...census].filter(d => !closure.has(d)).sort((a, b) => a - b);
    const extra = [...closure].filter(d => !census.has(d)).sort((a, b) => a - b);
    if (missing.length || extra.length) throw new Error(`q=${q}: missing=${missing} extra=${extra}`);
    ok(`q=${q}: census (${census.size}) == 6-fold closure of known seeds (${closure.size}); missing=[] extra=[]`);
    // 軌道分割の印刷
    const seen = new Set<number>();
    const orbs: string[] = [];
    for (const s of seeds) {
      if (seen.has(s)) continue;
      const o = orbit6(s, m).sort((a, b) => a - b);
      o.forEach(e => seen.add(e));
      const nm = s === q - 2 ? "reg" : (s === 6 ? "Segre" : ((s & (s - 1)) === 0 ? "T2^" + Math.round(Math.log2(s)) : "Glynn"));
      orbs.push(`${nm}:{${o.join(",")}}`);
    }
    out.push(`  q=${q} h=${h} orbits(${orbs.length}): ${orbs.join(" ")}`);
  }
  out.push(`PROBE K1485 ALL_OK checks=${nChecks}`);
  return out.join("\n") + "\n";
}
console.log(main());
