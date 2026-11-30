// K1484 verify — q=1024 センサスの独立検証
// チャンネル:
//   (1) 第2の既約多項式による GF(2^10) でセンサスを再計算し probe 出力と比較
//   (2) 全 9 member について M_d∪{N,INF} の 1026 点の C(1026,2)=525,825 個の
//       点対がすべて異なる直線を定めることを sort-scan で検証
//       (3 点共線不在の完全 pairwise 証拠・slope 補題不使用)
//   (3) 非 member 1012 指数すべてに witness (slope 衝突 3 点の det=0 または
//       N 共線 P(t1)=P(t2), t1≠t2) を第2 modulus で確認
//   (4) beyond-classical 4 指数にランダム 5 万直線の交点数 0/2 チャンネル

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
function powTab(gf: any, d: number) { const q = gf.q, P = new Int32Array(q); P[0] = 0; for (let t = 1; t < q; t++) P[t] = gf.exp[(d * gf.log[t]) % (q - 1)]; return P; }
function isMember(gf: any, d: number): boolean {
  const q = gf.q;
  if (gcd(d, q - 1) !== 1) return false;
  const P = powTab(gf, d);
  const seen = new Int32Array(q); let stamp = 0;
  for (let a = 0; a < q; a++) { const fa = P[a]; stamp++; for (let x = 0; x < q; x++) { if (x === a) continue; const s = gf.M[(P[x] ^ fa) * q + gf.inv[x ^ a]]; if (seen[s] === stamp) return false; seen[s] = stamp; } }
  return true;
}
// 有限対 (P(t1),t1,1),(P(t2),t2,1): 直線係数 a=t1+t2 (≠0・t1≠t2 で必須), b=P(t2)+P(t1), c=P(t1)t2+t1P(t2)
function lineIdAff(gf: any, x1: number, t1: number, x2: number, t2: number): number {
  const q = gf.q;
  const a = t1 ^ t2;
  if (a === 0) throw new Error("degenerate");
  const b = (x2 ^ x1);
  const c = gf.M[x1 * q + t2] ^ gf.M[t1 * q + x2];
  const ia = gf.inv[a];
  return (1024 + gf.M[ia * q + b]) * 1024 + gf.M[ia * q + c];
}
function det3(gf: any, x1: number, y1: number, z1: number, x2: number, y2: number, z2: number, x3: number, y3: number, z3: number): number {
  const q = gf.q;
  const t2 = gf.M[x1 * q + gf.M[y2 * q + z3]] ^ gf.M[x1 * q + gf.M[z2 * q + y3]];
  const u = gf.M[y1 * q + gf.M[z2 * q + x3]] ^ gf.M[y1 * q + gf.M[x2 * q + z3]];
  const v = gf.M[z1 * q + gf.M[x2 * q + y3]] ^ gf.M[z1 * q + gf.M[y2 * q + x3]];
  return t2 ^ u ^ v;
}
function main() {
  const out: string[] = [];
  let nChecks = 0;
  const ok = (name: string) => { nChecks++; out.push(`CHECK ${String(nChecks).padStart(2, "0")} ${name}: OK`); };
  let poly2 = -1;
  for (let f = 0x401; f <= 0x7FF; f += 2) {
    if (f === 0x409) continue;
    let w = 0; for (let i = 0; i <= 10; i++) if ((f >> i) & 1) w++;
    if (w % 2 === 0) continue;
    if (isIrreducible(f, 10)) { poly2 = f; break; }
  }
  if (poly2 < 0) throw new Error("no second modulus");
  out.push(`CHECK 01 second modulus found: poly=${poly2} Rabin-irreducible (differs from probe 0x409)`);
  nChecks++;
  const gf = buildGF(10, poly2);
  const q = gf.q;
  const members: number[] = [];
  for (let d = 2; d <= 1022; d++) if (isMember(gf, d)) members.push(d);
  const expected = "2,8,128,146,512,878,896,1016,1022";
  const got = members.join(",");
  if (got !== expected) throw new Error(`census mismatch: ${got}`);
  ok(`census with poly=${poly2} identical to probe census (9 exponents): ${got}`);

  const nPairs = (q * (q - 1) / 2) + 2 * q + 1;
  const ids = new Int32Array(nPairs);
  for (const d of members) {
    const P = powTab(gf, d);
    let k = 0;
    for (let t1 = 0; t1 < q; t1++) {
      for (let t2 = t1 + 1; t2 < q; t2++) {
        ids[k++] = lineIdAff(gf, P[t1], t1, P[t2], t2);
      }
    }
    for (let t = 0; t < q; t++) {
      ids[k++] = 3000000 + P[t];  // N=(0,1,0) との直線 (1,0,P(t))
      ids[k++] = 3100000 + t;    // INF=(1,0,0) との直線 (0,1,t)
    }
    ids[k++] = 3200000;          // N-INF 直線 z=0
    if (k !== nPairs) throw new Error(`d=${d}: pair count ${k} != ${nPairs}`);
    ids.sort();
    for (let i = 1; i < nPairs; i++) if (ids[i] === ids[i - 1]) throw new Error(`d=${d}: 3 collinear points (duplicate line id ${ids[i]})`);
    ok(`d=${d}: all ${nPairs} point-pairs of M_d+{N,INF} give distinct lines (complete pairwise no-3-collinear certificate, sorted-scan)`);
  }

  let wSlope = 0, wN = 0;
  for (let d = 2; d <= 1022; d++) {
    if (members.includes(d)) continue;
    if (gcd(d, 1023) !== 1) {
      const P = powTab(gf, d);
      const seenp = new Int32Array(q).fill(-1);
      let found = false;
      for (let t = 1; t < q && !found; t++) {
        if (seenp[P[t]] >= 0) {
          const u = seenp[P[t]];
          const det = P[u] ^ P[t];  // det(N,P(u),P(t)) = P(u)+P(t) (char 2)
          if (det !== 0) throw new Error(`N-witness det nonzero for d=${d}`);
          wN++; found = true;
        } else seenp[P[t]] = t;
      }
      if (!found) throw new Error(`no N witness for non-permutation d=${d}`);
    } else {
      const P = powTab(gf, d);
      const seenS = new Int32Array(q); const seenX = new Int32Array(q); let stamp = 0;
      let found = false;
      outer2:
      for (let a = 0; a < q && !found; a++) {
        const fa = P[a]; stamp++;
        for (let x = 0; x < q; x++) {
          if (x === a) continue;
          const s = gf.M[(P[x] ^ fa) * q + gf.inv[x ^ a]];
          if (seenS[s] === stamp) {
            const x1 = seenX[s];
            const det = det3(gf, P[x1], x1, 1, P[x], x, 1, P[a], a, 1);
            if (det !== 0) throw new Error(`slope witness det nonzero for d=${d}`);
            wSlope++; found = true; break outer2;
          }
          seenS[s] = stamp; seenX[s] = x;
        }
      }
      if (!found) throw new Error(`d=${d} classified non-member but no witness found (inconsistency)`);
    }
  }
  out.push(`CHECK 12 non-members: all 1012 non-members have a witness (${wN} N-collinearity + ${wSlope} slope-collision, dets confirmed)`);
  nChecks++;

  const extras = [146, 878, 896, 1016];
  let rng = 123456789;
  const rnd = () => { rng ^= rng << 13; rng ^= rng >>> 17; rng ^= rng << 5; return rng >>> 0; };
  for (const d of extras) {
    const P = powTab(gf, d);
    let bad = 0, trials = 0;
    for (let i = 0; i < 50000; i++) {
      const a = rnd() % q, b = rnd() % q, c = rnd() % q;
      if (a === 0 && b === 0) continue;
      trials++;
      let cnt = 0;
      for (let t = 0; t < q; t++) { const v = gf.M[a * q + P[t]] ^ gf.M[b * q + t] ^ c; if (v === 0) cnt++; }
      if (b === 0) cnt++;  // N=(0,1,0)
      if (a === 0) cnt++;  // INF=(1,0,0)
      if (cnt !== 0 && cnt !== 2) bad++;
    }
    if (bad > 0) throw new Error(`d=${d}: ${bad} random lines with != 0/2 intersections`);
    ok(`d=${d}: ${trials} random lines all meet M_d in 0 or 2 points (bad=0)`);
  }
  out.push(`VERIFY K1484 ALL_OK checks=${nChecks}`);
  return out.join("\n") + "\n";
}
console.log(main());
