// K1483 probe — 単項 hyperoval 指数センサス q=512 (h=9・Glynn が存在する最小の h>7)
// 判定は K1482 PROOF §2 の slope-injectivity 補題 (証明済み):
//   M_d hyperoval ⟺ gcd(d,q−1)=1 かつ ∀a: x ↦ (x^d+a^d)/(x+a) が GF(q)\{a} 上単射
// 出力: センサス・既知族交叉・逆元対・逆元閉包。

function gcd(a: number, b: number) { while (b) { const t = a % b; a = b; b = t; } return a; }
function pmulmod(a: number, b: number, f: number, deg: number) { const q = 1 << deg; let r = 0; while (b) { if (b & 1) r ^= a; a <<= 1; if (a & q) a ^= f; b >>>= 1; } return r & (q - 1); }
function pmodpow(base: number, e: number, f: number, deg: number) { let r = 1, b = base; while (e) { if (e & 1) r = pmulmod(r, b, f, deg); b = pmulmod(b, b, f, deg); e >>= 1; } return r; }
function pgcd(a: number, b: number) { while (b) { const t = a % b; a = b; b = t; } return a; }
function isIrreducible(f: number, deg: number) {
  if (pmodpow(2, 1 << deg, f, deg) !== 2) return false;
  const ps: number[] = [];
  { let n = deg; for (let p = 2; p * p <= n; p++) if (n % p === 0) { ps.push(p); while (n % p === 0) n /= p; } if (n > 1) ps.push(n); }
  for (const p of ps) { const g1 = pmodpow(2, 1 << (deg / p), f, deg) ^ 2; if (pgcd(g1, f) !== 1) return false; }
  return true;
}
function buildGF(h: number, poly: number) {
  const q = 1 << h;
  const pf: number[] = [];
  { let n = q - 1; for (let p = 2; p * p <= n; p++) if (n % p === 0) { pf.push(p); while (n % p === 0) n /= p; } if (n > 1) pf.push(n); }
  const pw = (base: number, e: number) => { let r = 1, b = base; while (e) { if (e & 1) r = pmulmod(r, b, poly, h); b = pmulmod(b, b, poly, h); e >>= 1; } return r; };
  let g = -1;
  for (let c = 2; c < q && g < 0; c++) { let ok = true; for (const p of pf) if (pw(c, (q - 1) / p) === 1) { ok = false; break; } if (ok) g = c; }
  if (g < 0) throw new Error("no primitive element");
  const log = new Int32Array(q).fill(-1), exp = new Int32Array(q);
  { let x = 1; for (let i = 0; i < q - 1; i++) { exp[i] = x; log[x] = i; x = pmulmod(x, g, poly, h); } if (x !== 1) throw new Error("order mismatch"); }
  const M = new Int32Array(q * q);
  for (let a = 1; a < q; a++) for (let b = 1; b < q; b++) M[a * q + b] = exp[(log[a] + log[b]) % (q - 1)];
  const inv = new Int32Array(q);
  inv[0] = 0; for (let a = 1; a < q; a++) inv[a] = exp[(q - 1 - log[a]) % (q - 1)];
  return { q, h, g, pf, M, log, exp, inv };
}
type GF = ReturnType<typeof buildGF>;
function powTab(gf: GF, d: number) { const q = gf.q, P = new Int32Array(q); P[0] = 0; for (let t = 1; t < q; t++) P[t] = gf.exp[(d * gf.log[t]) % (q - 1)]; return P; }
function isMember(gf: GF, d: number): boolean {
  const q = gf.q;
  if (gcd(d, q - 1) !== 1) return false;
  const P = powTab(gf, d);
  const seen = new Int32Array(q); let stamp = 0;
  for (let a = 0; a < q; a++) { const fa = P[a]; stamp++; for (let x = 0; x < q; x++) { if (x === a) continue; const s = gf.M[(P[x] ^ fa) * q + gf.inv[x ^ a]]; if (seen[s] === stamp) return false; seen[s] = stamp; } }
  return true;
}
function main() {
  const out: string[] = [];
  let nChecks = 0;
  const ok = (name: string) => { nChecks++; out.push(`CHECK ${String(nChecks).padStart(2, "0")} ${name}: OK`); };
  const polys: [number, number] = [9, 0x211];
  if (!isIrreducible(0x211, 9)) throw new Error("0x211 not irreducible");
  const gf = buildGF(9, 0x211);
  ok(`gf(2^9) poly=0x211 (x^9+x^4+1) Rabin-irreducible, primitive g=${gf.g} (factors of 511: ${gf.pf.join(",")})`);
  const members: number[] = [];
  for (let d = 2; d <= 510; d++) if (isMember(gf, d)) members.push(d);
  out.push(`CENSUS q=512 exponents (${members.length}): ${members.join(",")}`);
  const has = (d: number) => members.includes(d);
  // 既知族 (K1459/K1469/K1481)
  const trans = [1, 2, 4, 5, 7, 8].map(i => 1 << i);
  if (!trans.every(has) || has(8) || has(64)) throw new Error("translation mismatch");
  ok(`translations {2,4,16,32,128,256} present / {8,64} absent (gcd(i,9)=1 iff member, K1459)`);
  if (!has(6)) throw new Error("Segre missing");
  ok(`Segre d=6 present (h=9 odd, gcd(6,511)=1, K1481)`);
  if (!has(160) || !has(100)) throw new Error("Glynn missing");
  ok(`Glynn d=sigma+gamma=32+128=160 and d=3*sigma+4=100 present (sigma^2=gamma^4=2 mod 511)`);
  if (!has(510)) throw new Error("CN3 missing");
  ok(`CN3 d=510 present (K1469)`);
  // 逆元閉包・逆元対
  const invOf = (d: number) => { const m = 511; let old_r = d % m, r = m, old_s = 1, s = 0; while (r !== 0) { const qv = Math.floor(old_r / r); let t = old_r - qv * r; old_r = r; r = t; t = old_s - qv * s; old_s = s; s = t; } if (old_r !== 1) return -1; return ((old_s % m) + m) % m; };
  if (!members.every(d => has(invOf(d)))) throw new Error("inverse closure failed");
  ok(`inverse closure under d -> d^-1 mod 511`);
  const classical = new Set([...trans, 6, invOf(6), 160, invOf(160), 100, invOf(100), 510]);
  const extras = members.filter(d => !classical.has(d));
  const pairs: string[] = [];
  const used = new Set<number>();
  for (const d of extras) { if (!used.has(d)) { const e = invOf(d); used.add(d); used.add(e); pairs.push(`{${d},${e}}`); } }
  out.push(`BEYOND-CLASSICAL (${extras.length}): ${extras.join(",")}`);
  out.push(`INVERSE-PAIRS: ${pairs.join(" ")}`);
  out.push(`PROBE K1483 ALL_OK checks=${nChecks}`);
  return out.join("\n") + "\n";
}
console.log(main());
