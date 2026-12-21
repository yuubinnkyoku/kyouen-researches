// K1482 probe — 単項 hyperoval 指数センサス (slope-injectivity criterion)
// q ∈ {8,16,32,64,128} (K1481 再現・一致確認) + q=256 (新規・EXHAUSTIVE 全指数)
// 判定: M_d = {(t^d,t,1)} ∪ {N=(0,1,0), INF=(1,0,0)} が hyperoval
//   ⟺ (i) gcd(d,q−1)=1  [x^d 単射 ⟺ N を含む共線なし]
//   かつ (ii) ∀a: x ↦ (x^d+a^d)/(x+a) が GF(q)\{a} 上単射 [アフィン3点共線なし]
// INF を含む共線は t1+t2≠0 で常に不可、直線 z=0 は {N,INF} ちょうど2点 (K1481 PROOF §3)。

function gcd(a: number, b: number) { while (b) { const t = a % b; a = b; b = t; } return a; }

function buildGF(h: number, poly: number) {
  const q = 1 << h;
  const mul = (a: number, b: number) => {
    let r = 0;
    while (b) { if (b & 1) r ^= a; a <<= 1; if (a & q) a ^= poly; b >>>= 1; }
    return r & (q - 1);
  };
  const M = new Int32Array(q * q);
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) M[a * q + b] = mul(a, b);
  // q-1 の素因数
  const pf: number[] = [];
  { let n = q - 1; for (let p = 2; p * p <= n; p++) if (n % p === 0) { pf.push(p); while (n % p === 0) n /= p; } if (n > 1) pf.push(n); }
  // 原始元探索 (x^(q-1)=1 は全元素で成立、各素因数 p で x^((q-1)/p)≠1 を要求)
  let g = -1;
  for (let c = 2; c < q && g < 0; c++) {
    let ok = true;
    for (const p of pf) {
      let e = (q - 1) / p, r = 1, base = c;
      while (e) { if (e & 1) r = mul(r, base); base = mul(base, base); e >>= 1; }
      if (r === 1) { ok = false; break; }
    }
    if (ok) g = c;
  }
  if (g < 0) throw new Error("no primitive element");
  const log = new Int32Array(q).fill(-1), exp = new Int32Array(q);
  { let x = 1; for (let i = 0; i < q - 1; i++) { exp[i] = x; log[x] = i; x = mul(x, g); } if (x !== 1) throw new Error("order mismatch"); }
  const inv = new Int32Array(q);
  inv[0] = 0; for (let a = 1; a < q; a++) inv[a] = exp[(q - 1 - log[a]) % (q - 1)];
  return { q, h, g, pf, M, log, exp, inv };
}
type GF = ReturnType<typeof buildGF>;

function powTab(gf: GF, d: number) {
  const q = gf.q, P = new Int32Array(q);
  P[0] = 0;
  for (let t = 1; t < q; t++) P[t] = gf.exp[(d * gf.log[t]) % (q - 1)];
  return P;
}

function isMember(gf: GF, d: number): boolean {
  const q = gf.q;
  if (gcd(d, q - 1) !== 1) return false;
  const P = powTab(gf, d);
  const seen = new Int32Array(q); let stamp = 0;
  for (let a = 0; a < q; a++) {
    const fa = P[a]; stamp++;
    for (let x = 0; x < q; x++) {
      if (x === a) continue;
      const s = gf.M[(P[x] ^ fa) * q + gf.inv[x ^ a]];
      if (seen[s] === stamp) return false;
      seen[s] = stamp;
    }
  }
  return true;
}

function det3affine(gf: GF, P: Int32Array, t1: number, t2: number, t3: number): number {
  const m = gf.M;
  return m[P[t1] * gf.q + (t2 ^ t3)] ^ m[P[t2] * gf.q + (t1 ^ t3)] ^ m[P[t3] * gf.q + (t1 ^ t2)];
}

// LCG (決定論的サンプラー)
function lcg(seed: number) { let s = seed; return () => { s = (Math.imul(s, 1103515245) + 12345) >>> 0; return s; }; }

function main() {
  const out: string[] = [];
  const polys: [number, number][] = [[3, 0x0b], [4, 0x13], [5, 0x25], [6, 0x43], [7, 0x83], [8, 0x11b]];
  const published: Record<number, number[]> = {
    8: [2, 4, 6],
    16: [2, 8, 14],
    32: [2, 4, 6, 8, 10, 16, 22, 24, 26, 28, 30],
    64: [2, 32, 62],
    128: [2, 4, 6, 8, 16, 18, 20, 22, 32, 42, 52, 64, 76, 86, 96, 106, 108, 110, 112, 120, 122, 124, 126],
  };
  let nChecks = 0;
  const ok = (name: string) => { nChecks++; out.push(`CHECK ${String(nChecks).padStart(2, "0")} ${name}: OK`); };

  const gfs: Record<number, GF> = {};
  for (const [h, poly] of polys) {
    const gf = buildGF(h, poly);
    gfs[gf.q] = gf;
    ok(`gf(2^${h}) poly=0x${poly.toString(16)} primitive g=${gf.g} order-verified (prime factors ${gf.pf.join(",")})`);
  }

  // census
  const census: Record<number, number[]> = {};
  for (const q of [8, 16, 32, 64, 128, 256]) {
    const gf = gfs[q];
    const list: number[] = [];
    for (let d = 2; d <= q - 1; d++) if (isMember(gf, d)) list.push(d);
    census[q] = list;
    if (q !== 256) {
      const eq = list.length === published[q].length && list.every((v, i) => v === published[q][i]);
      if (!eq) throw new Error(`census mismatch at q=${q}: got [${list}]`);
      ok(`census q=${q} matches K1481 published (${list.length} exponents)`);
    } else {
      out.push(`CENSUS q=256 exponents (${list.length}): ${list.join(",")}`);
    }
  }

  // inverse closure: member 集合は指数として d -> d^-1 mod (q-1) で閉じる (X/Y 座標交換)
  for (const q of [8, 16, 32, 64, 128, 256]) {
    const gf = gfs[q];
    // d の mod (q-1) における乗法逆元 (拡張 Euclid・GF 演算とは無関係の整数演算)
    const invOf = (d: number) => {
      const m = q - 1;
      let old_r = d % m, r = m, old_s = 1, s = 0;
      while (r !== 0) { const qv = Math.floor(old_r / r); let t = old_r - qv * r; old_r = r; r = t; t = old_s - qv * s; old_s = s; s = t; }
      if (old_r !== 1) throw new Error("not invertible");
      return ((old_s % m) + m) % m;
    };
    let closed = true;
    for (const d of census[q]) { const di = invOf(d); if (!census[q].includes(di)) closed = false; }
    if (!closed) throw new Error(`inverse closure failed at q=${q}`);
    ok(`inverse closure q=${q} (${census[q].length} exponents, closed under d -> d^-1 mod q-1)`);
  }

  // slope criterion vs direct det equivalence (q=32, 複数の d, LCG サンプル)
  {
    const gf = gfs[32];
    for (const d of [2, 4, 6, 10, 22, 31]) {
      const P = powTab(gf, d);
      const rnd = lcg(1000 + d);
      let tested = 0;
      for (let it = 0; it < 5000; it++) {
        const t1 = rnd() % 32, t2 = rnd() % 32, t3 = rnd() % 32;
        if (t1 === t2 || t2 === t3 || t1 === t3) continue;
        const det0 = det3affine(gf, P, t1, t2, t3) === 0;
        const s12 = gf.M[(P[t1] ^ P[t2]) * gf.q + gf.inv[t1 ^ t2]];
        const s13 = gf.M[(P[t1] ^ P[t3]) * gf.q + gf.inv[t1 ^ t3]];
        if (det0 !== (s12 === s13)) throw new Error(`slope/det disagreement d=${d} (${t1},${t2},${t3})`);
        tested++;
      }
      ok(`slope==det equivalence q=32 d=${d} on ${tested} random distinct triples`);
    }
  }

  // translation exponents 2^i: member ⟺ gcd(i,h)=1 (K1459 定理V との交叉)
  for (const q of [8, 16, 32, 64, 128, 256]) {
    const gf = gfs[q];
    for (let i = 1; i < gf.h; i++) {
      const d = 1 << i;
      const m = census[q].includes(d);
      const expect = gcd(i, gf.h) === 1;
      if (m !== expect) throw new Error(`translation mismatch q=${q} i=${i}`);
    }
    ok(`translation 2^i membership q=${q} matches K1459 (gcd(i,h)=1 iff member)`);
  }

  // CN3 q−2 (K1469 定理CN3) は全 q で member
  for (const q of [8, 16, 32, 64, 128, 256]) {
    if (!census[q].includes(q - 2)) throw new Error(`CN3 missing q=${q}`);
    ok(`CN3 exponent q-2=${q - 2} present q=${q}`);
  }

  // q=256 追加構造観察: h 偶なので Segre x^6 / Glynn x^(σ+γ), x^(3σ+4) は gcd で不可のはず
  {
    const c = census[256];
    if (c.includes(6)) throw new Error("d=6 unexpectedly member at q=256");
    ok("q=256: d=6 (Segre, gcd(6,255)=3) correctly absent");
    out.push(`OBS q=256 member count = ${c.length}; known families present: translations {2,8,32,128}, CN3 {254}`);
  }

  out.push(`PROBE K1482 ALL_OK checks=${nChecks}`);
  return out.join("\n") + "\n";
}

console.log(main());
