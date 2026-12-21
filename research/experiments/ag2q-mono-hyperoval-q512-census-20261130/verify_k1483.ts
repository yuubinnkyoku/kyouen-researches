// K1483 verify — q=512 センサスの独立検証
// チャンネル:
//   (1) 第2の既約多項式 (0x211 と異なる・決定論的探索で選択)
//   (2) 乗算は log/exp (probe と同一アルゴリズムだが GF 実装は独立)
//   (3) member 判定: slope-injectivity (K1482 PROOF §2 の証明済み補題)
//       + 代表 6 指数 (translation/Segre/Glynn/逆元/追加対) は
//       (q+2) 点の完全 3 点列挙 (homogeneous det・積表高速化) で直接確認
//   (4) 非.member 全指数は witness 3 点組を det で確認 (証拠は det)
// probe のセンサス (27 指数) と完全一致を要求。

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
function slopeCollision(gf: GF, P: Int32Array): [number, number, number] | null {
  const q = gf.q;
  const seen = new Int32Array(q).fill(-1);
  for (let a = 0; a < q; a++) {
    const fa = P[a];
    seen.fill(-1);
    for (let x = 0; x < q; x++) {
      if (x === a) continue;
      const s = gf.M[(P[x] ^ fa) * q + gf.inv[x ^ a]];
      if (seen[s] >= 0 && seen[s] !== x) return [a, seen[s], x];
      seen[s] = x;
    }
  }
  return null;
}
function main() {
  const out: string[] = [];
  let nChecks = 0;
  const ok = (name: string) => { nChecks++; out.push(`CHECK ${String(nChecks).padStart(2, "0")} ${name}: OK`); };
  const fail = (m: string) => { throw new Error("FAILED: " + m); };
  // 第2 modulus: 0x211 と異なる最初の既約多項式 (決定論的)
  let poly2 = -1;
  for (let f = 0x203; f < (1 << 10); f += 2) {
    if (f === 0x211) continue;
    if (isIrreducible(f, 9)) { poly2 = f; break; }
  }
  if (poly2 < 0) throw new Error("no second modulus");
  ok(`second modulus found: poly=${poly2} (0b${poly2.toString(2)}) Rabin-irreducible`);
  const gf = buildGF(9, poly2);
  ok(`gf(2^9) second modulus, primitive g=${gf.g}`);
  const expected = [2, 4, 6, 16, 32, 34, 46, 86, 100, 102, 128, 160, 170, 256, 342, 352, 384, 410, 412, 426, 466, 478, 480, 496, 506, 508, 510];
  const fullEnumReps = [2, 6, 160, 412, 34, 496];
  const q = gf.q, n = q + 2;
  const members: number[] = [];
  let nWit = 0, nGcd = 0, nSlope = 0;
  for (let d = 2; d <= 510; d++) {
    const P = powTab(gf, d);
    let wi = -1, wj = -1, wk = -1;
    if (gcd(d, 511) !== 1) {
      nGcd++;
      const seenX = new Int32Array(q).fill(-1);
      for (let t = 0; t < q; t++) { if (seenX[P[t]] >= 0) { wi = seenX[P[t]]; wj = t; wk = q; break; } seenX[P[t]] = t; }
      if (wi < 0) fail(`no N-witness d=${d}`);
    } else {
      const col = slopeCollision(gf, P);
      if (col) { nSlope++; wi = col[0]; wj = col[1]; wk = col[2]; }
      else { members.push(d); continue; }
    }
    // witness det 確認 (点 idx t<q: (P[t],t,1), q: N=(0,1,0), q+1: INF=(1,0,0))
    const px = (i: number) => i < q ? P[i] : (i === q ? 0 : 1);
    const py = (i: number) => i < q ? i : (i === q ? 1 : 0);
    const pz = (i: number) => i < q ? 1 : 0;
    if (wi === wj || wj === wk || wi === wk) fail(`witness not distinct d=${d}`);
    const t1 = gf.M[px(wi) * q + gf.M[py(wj) * q + pz(wk)]] ^ gf.M[px(wi) * q + gf.M[pz(wj) * q + py(wk)]];
    const t2 = gf.M[px(wj) * q + gf.M[py(wi) * q + pz(wk)]] ^ gf.M[px(wj) * q + gf.M[pz(wi) * q + py(wk)]];
    const t3 = gf.M[px(wk) * q + gf.M[py(wi) * q + pz(wj)]] ^ gf.M[px(wk) * q + gf.M[pz(wi) * q + py(wj)]];
    if ((t1 ^ t2 ^ t3) !== 0) fail(`witness not collinear d=${d}`);
    nWit++;
  }
  out.push(`WITNESS-CLASSIFICATION gcd-fails=${nGcd} slope-fails=${nSlope} total-nonmembers=${nWit}`);
  const eq = members.length === expected.length && members.every((v, i) => v === expected[i]);
  if (!eq) fail(`census mismatch: got [${members.join(",")}]`);
  ok(`census (2nd modulus, slope-injectivity) == probe census (${members.length} exponents)`);
  // 代表 member の完全 3 点列挙
  const X = new Int32Array(n), Y = new Int32Array(n), Z = new Int32Array(n);
  const T = new Int32Array(q * q);
  for (const d of fullEnumReps) {
    const P = powTab(gf, d);
    for (let t = 0; t < q; t++) { X[t] = P[t]; Y[t] = t; Z[t] = 1; }
    X[q] = 0; Y[q] = 1; Z[q] = 0;
    X[q + 1] = 1; Y[q + 1] = 0; Z[q + 1] = 0;
    for (let i = 0; i < q; i++) for (let j = 0; j < q; j++) T[i * q + j] = gf.M[P[i] * q + j];
    let bad = 0;
    // アフィン 3 点 (積表で det)
    for (let i = 0; i < q && !bad; i++)
      for (let j = i + 1; j < q && !bad; j++) {
        const tij = T[i * q + j] ^ T[j * q + i];
        for (let k = j + 1; k < q; k++) {
          if ((tij ^ T[i * q + k] ^ T[k * q + i] ^ T[j * q + k] ^ T[k * q + j]) === 0) { bad = 1; break; }
        }
      }
    // N / INF を含む組 (generic det)
    if (!bad) {
      for (let i = 0; i < n && !bad; i++)
        for (let j = i + 1; j < n && !bad; j++) {
          if (i >= q && j >= q) break;
          for (let k = j + 1; k < n; k++) {
            if (i < q && j < q && k < q) continue; // アフィンは済み
            const t1 = gf.M[X[i] * q + gf.M[Y[j] * q + Z[k]]] ^ gf.M[X[i] * q + gf.M[Z[j] * q + Y[k]]];
            const t2 = gf.M[X[j] * q + gf.M[Y[i] * q + Z[k]]] ^ gf.M[X[j] * q + gf.M[Z[i] * q + Y[k]]];
            const t3 = gf.M[X[k] * q + gf.M[Y[i] * q + Z[j]]] ^ gf.M[X[k] * q + gf.M[Z[i] * q + Y[j]]];
            if ((t1 ^ t2 ^ t3) === 0) { bad = 1; break; }
          }
        }
    }
    if (bad) fail(`full enumeration found collinear triple: d=${d}`);
    ok(`full triple enumeration C(514,3) bad=0: d=${d}`);
  }
  // 逆元閉包
  const invOf = (d: number) => { const m = 511; let old_r = d % m, r = m, old_s = 1, s = 0; while (r !== 0) { const qv = Math.floor(old_r / r); let t = old_r - qv * r; old_r = r; r = t; t = old_s - qv * s; old_s = s; s = t; } if (old_r !== 1) return -1; return ((old_s % m) + m) % m; };
  if (!members.every(d => members.includes(invOf(d)))) fail("inverse closure");
  ok(`inverse closure under d -> d^-1 mod 511`);
  // 既知族の存在
  for (const d of [2, 4, 16, 32, 128, 256, 6, 160, 100, 510]) if (!members.includes(d)) fail(`expected member ${d} missing`);
  ok(`classical members present: translations x6 + Segre 6 + Glynn 160,100 + CN3 510`);
  out.push(`VERIFY K1483 ALL_OK checks=${nChecks}`);
  return out.join("\n") + "\n";
}
console.log(main());
