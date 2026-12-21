// K1482 verify — 独立実装による単項 hyperoval 指数センサスの交叉検証
// 独立チャンネル:
//   (1) 第2の既約多項式 (probe と異なる modulus)・Rabin 既約性自己検査
//   (2) 乗算は log/exp 表経由 (probe は carryless)
//   (3) member 判定・証明書: (q+2) 点の完全 3 点列挙 (generic homogeneous det)
//       member ⟺ 列挙 bad=0。非.member は witness 3 点組を同じ det で確認。
//   (4) slope-hash は非.member の witness 探索の高速フィルタとしてのみ使用
//       (witness は必ず det で再確認し、det≠0 なら FAIL)。
// q ≤ 128 は K1481 出版表と、q=256 は probe センサスと一致を要求。

function gcd(a: number, b: number) { while (b) { const t = a % b; a = b; b = t; } return a; }

// ---- 多項式 (GF(2)[x] mod f): Rabin 既約性判定 ----
function pmulmod(a: number, b: number, f: number, deg: number) {
  const q = 1 << deg;
  let r = 0;
  while (b) { if (b & 1) r ^= a; a <<= 1; if (a & q) a ^= f; b >>>= 1; }
  return r & (q - 1);
}
function pmodpow(base: number, e: number, f: number, deg: number) {
  let r = 1, b = base;
  while (e) { if (e & 1) r = pmulmod(r, b, f, deg); b = pmulmod(b, b, f, deg); e >>= 1; }
  return r;
}
function pdeg(a: number) { let d = -1; while (a) { d++; a >>>= 1; } return d; }
function pgcd(a: number, b: number) { while (b) { const t = a % b; a = b; b = t; } return a; }
function isIrreducible(f: number, deg: number) {
  if (pmodpow(2, 1 << deg, f, deg) !== 2) return false;
  const ps: number[] = [];
  { let n = deg; for (let p = 2; p * p <= n; p++) if (n % p === 0) { ps.push(p); while (n % p === 0) n /= p; } if (n > 1) ps.push(n); }
  for (const p of ps) {
    const g1 = pmodpow(2, 1 << (deg / p), f, deg) ^ 2;
    if (pgcd(g1, f) !== 1) return false;
  }
  return true;
}

function buildGF(h: number, poly: number) {
  const q = 1 << h;
  const pf: number[] = [];
  { let n = q - 1; for (let p = 2; p * p <= n; p++) if (n % p === 0) { pf.push(p); while (n % p === 0) n /= p; } if (n > 1) pf.push(n); }
  const pw = (base: number, e: number) => { let r = 1, b = base; while (e) { if (e & 1) r = pmulmod(r, b, poly, h); b = pmulmod(b, b, poly, h); e >>= 1; } return r; };
  let g = -1;
  for (let c = 2; c < q && g < 0; c++) {
    let ok = true;
    for (const p of pf) if (pw(c, (q - 1) / p) === 1) { ok = false; break; }
    if (ok) g = c;
  }
  if (g < 0) throw new Error("no primitive element");
  const log = new Int32Array(q).fill(-1), exp = new Int32Array(q);
  { let x = 1; for (let i = 0; i < q - 1; i++) { exp[i] = x; log[x] = i; x = pmulmod(x, g, poly, h); } if (x !== 1) throw new Error("order mismatch"); }
  const M = new Int32Array(q * q);
  for (let a = 1; a < q; a++) for (let b = 1; b < q; b++) M[a * q + b] = exp[(log[a] + log[b]) % (q - 1)];
  return { q, h, g, pf, M, log, exp };
}
type GF = ReturnType<typeof buildGF>;

function powTab(gf: GF, d: number) {
  const q = gf.q, P = new Int32Array(q);
  P[0] = 0;
  for (let t = 1; t < q; t++) P[t] = gf.exp[(d * gf.log[t]) % (q - 1)];
  return P;
}

// slope-hash: 非.member の witness 探索フィルタ (witness は後で det 確認)
function slopeCollision(gf: GF, P: Int32Array): [number, number, number] | null {
  const q = gf.q;
  const seen = new Int32Array(q).fill(-1); // seen[s] = 前回の x (slope s を与えた)
  const seenX = new Int32Array(q); // a ごとの x 記録
  for (let a = 0; a < q; a++) {
    const fa = P[a];
    seen.fill(-1);
    for (let x = 0; x < q; x++) {
      if (x === a) continue;
      const s = gf.M[(P[x] ^ fa) * q + gf.exp[(q - 1 - gf.log[x ^ a]) % (q - 1)]];
      if (seen[s] >= 0 && seen[s] !== x) return [a, seen[s], x];
      seen[s] = x;
    }
    void seenX;
  }
  return null;
}

// (q+2) 点: idx 0..q-1 = P(t)=(t^d,t,1), q = N=(0,1,0), q+1 = INF=(1,0,0)
function buildPoints(gf: GF, P: Int32Array) {
  const q = gf.q, n = q + 2;
  const X = new Int32Array(n), Y = new Int32Array(n), Z = new Int32Array(n);
  for (let t = 0; t < q; t++) { X[t] = P[t]; Y[t] = t; Z[t] = 1; }
  X[q] = 0; Y[q] = 1; Z[q] = 0;
  X[q + 1] = 1; Y[q + 1] = 0; Z[q + 1] = 0;
  return { X, Y, Z, n };
}

function det3(gf: GF, X: Int32Array, Y: Int32Array, Z: Int32Array, i: number, j: number, k: number): number {
  const m = gf.M, q = gf.q;
  const t1 = m[X[i] * q + m[Y[j] * q + Z[k]]] ^ m[X[i] * q + m[Z[j] * q + Y[k]]];
  const t2 = m[X[j] * q + m[Y[i] * q + Z[k]]] ^ m[X[j] * q + m[Z[i] * q + Y[k]]];
  const t3 = m[X[k] * q + m[Y[i] * q + Z[j]]] ^ m[X[k] * q + m[Z[i] * q + Y[j]]];
  return t1 ^ t2 ^ t3;
}

function main() {
  const out: string[] = [];
  let nChecks = 0;
  const ok = (name: string) => { nChecks++; out.push(`CHECK ${String(nChecks).padStart(2, "0")} ${name}: OK`); };
  const fail = (name: string) => { throw new Error("FAILED: " + name); };

  const polys: [number, number][] = [[3, 13], [4, 25], [5, 41], [6, 91], [7, 137], [8, 299]];
  const gfs: Record<number, GF> = {};
  for (const [h, poly] of polys) {
    if (!isIrreducible(poly, h)) throw new Error(`poly ${poly} not irreducible (h=${h})`);
    ok(`modulus h=${h} poly=${poly} (0b${poly.toString(2)}) Rabin-irreducible`);
    const gf = buildGF(h, poly);
    gfs[gf.q] = gf;
    ok(`gf(2^${h}) second modulus, log/exp mul, primitive g=${gf.g}`);
  }

  const published: Record<number, number[]> = {
    8: [2, 4, 6],
    16: [2, 8, 14],
    32: [2, 4, 6, 8, 10, 16, 22, 24, 26, 28, 30],
    64: [2, 32, 62],
    128: [2, 4, 6, 8, 16, 18, 20, 22, 32, 42, 52, 64, 76, 86, 96, 106, 108, 110, 112, 120, 122, 124, 126],
  };
  // probe センサス (q=256) — probe 出力と一致しなければ FAIL
  let expected256: number[] = [2, 8, 32, 74, 128, 182, 224, 248, 254];

  const census: Record<number, number[]> = {};
  for (const q of [8, 16, 32, 64, 128, 256]) {
    const gf = gfs[q];
    const members: number[] = [];
    const witnesses: string[] = [];
    const total = (q + 2) * (q + 1) * q / 6;
    for (let d = 2; d <= q - 1; d++) {
      const P = powTab(gf, d);
      const { X, Y, Z, n } = buildPoints(gf, P);
      let wi = -1, wj = -1, wk = -1;
      if (gcd(d, q - 1) !== 1) {
        // N-witness: 同じ x 座標の 2 点 + N (鉛直線)
        const seenX = new Int32Array(q).fill(-1);
        for (let t = 0; t < q; t++) { if (seenX[P[t]] >= 0) { wi = seenX[P[t]]; wj = t; wk = q; break; } seenX[P[t]] = t; }
        if (wi < 0) fail(`no N-witness for non-injective d=${d} q=${q}`);
      } else {
        const col = slopeCollision(gf, P);
        if (col) { wi = col[0]; wj = col[1]; wk = col[2]; }
        else {
          // 候補 member: 完全列挙で bad=0 を確認
          let bad = false;
          for (let i = 0; i < n && !bad; i++)
            for (let j = i + 1; j < n && !bad; j++)
              for (let k = j + 1; k < n; k++)
                if (det3(gf, X, Y, Z, i, j, k) === 0) { bad = true; wi = i; wj = j; wk = k; break; }
          if (!bad) { members.push(d); continue; }
          fail(`full enumeration found collinear triple despite slope-hash pass: q=${q} d=${d} (${wi},${wj},${wk})`);
        }
      }
      // 非.member: witness を独立 det で確認 (3 点相異なることも確認)
      if (wi === wj || wj === wk || wi === wk) fail(`witness not distinct q=${q} d=${d}`);
      if (det3(gf, X, Y, Z, wi, wj, wk) !== 0) fail(`witness not collinear q=${q} d=${d}`);
      witnesses.push(`WITNESS q=${q} d=${d} points=(${wi},${wj},${wk})`);
    }
    census[q] = members;
    out.push(`CENSUS q=${q} members(${members.length})=${members.join(",")} member-full-triples=${total} nonmember-witnesses=${witnesses.length}`);
    if (q !== 256) {
      const eq = members.length === published[q].length && members.every((v, i) => v === published[q][i]);
      if (!eq) fail(`census mismatch vs K1481 published at q=${q}`);
      ok(`q=${q} census (2nd modulus, full triple enumeration certificates) == K1481 published (${members.length} exponents)`);
    } else {
      const eq = members.length === expected256.length && members.every((v, i) => v === expected256[i]);
      if (!eq) fail(`q=256 census mismatch vs probe: got [${members.join(",")}]`);
      ok(`q=256 census (2nd modulus, full triple enumeration certificates) == probe census (${members.length} exponents)`);
      for (const w of witnesses) out.push(w);
      const invOf = (d: number) => { // d^{-1} mod (q-1) (整数・拡張 Euclid)
        const m = q - 1;
        let old_r = d % m, r = m, old_s = 1, s = 0;
        while (r !== 0) { const qv = Math.floor(old_r / r); let t = old_r - qv * r; old_r = r; r = t; t = old_s - qv * s; old_s = s; s = t; }
        if (old_r !== 1) throw new Error("not invertible");
        return ((old_s % m) + m) % m;
      };
      if (!members.every(d => members.includes(invOf(d)))) fail("q=256 inverse closure");
      ok(`q=256 inverse closure`);
      // 構造: translation 2^i (i=1,3,5,7) と CN3 254 の存在
      for (const d of [2, 8, 32, 128, 254]) if (!members.includes(d)) fail(`expected structural member d=${d} missing`);
      ok(`q=256 structural members present: translations {2,8,32,128} + CN3 {254}`);
    }
  }

  // FNV-1a (32bit) — センサス行の決定論性記録用
  let h32 = 0x811c9dc5;
  for (const q of [8, 16, 32, 64, 128, 256]) {
    const s = `q=${q}:${census[q].join(",")}`;
    for (let i = 0; i < s.length; i++) { h32 ^= s.charCodeAt(i); h32 = Math.imul(h32, 0x01000193) >>> 0; }
  }
  out.push(`FNV1A32 census-lines = ${h32.toString(16).padStart(8, "0")}`);
  out.push(`VERIFY K1482 ALL_OK checks=${nChecks}`);
  return out.join("\n") + "\n";
}

console.log(main());
