#!/usr/bin/env node
// mscan_ext.js — extended bounded M-scan of the class invariant ncut*
// (same class picture as the published mscan.py, bound raised, sieve-free).
//
// Buckets every Gaussian integer a+bi (a,b >= 0) by M = a^2+b^2 <= BOUND,
// derives r2(M) from the bucket (no factorization sieve needed:
// M has reps iff all p=3 mod 4 exponents are even; r2 = 4*prod_{p=1 mod 4}(e+1)),
// keeps admissible M (r2 >= 20, same as mscan.py), groups reps into residue
// classes mod q0 for the requested q0 list, keeps primitive classes with
// >=5 reps and computes ncut5 (minimal board holding >=5 class points).
// Reports per-q0 min ncut5 and argmin M.
// Usage: node mscan_ext.js --q0s 20,21,... [--bound 25000000] [--json out]
'use strict';

const argv = process.argv.slice(2);
function arg(name, dflt) { const i = argv.indexOf(name); return i >= 0 ? argv[i + 1] : dflt; }
const BOUND = parseInt(arg('--bound', '25000000'), 10);
const Q0S = arg('--q0s', '').split(',').filter(x => x).map(Number);

function main() {
  const t0 = Date.now();
  const R = Math.floor(Math.sqrt(BOUND));
  // bucket counts
  let cnt = new Int32Array(BOUND + 1);
  for (let a = 0; a <= R; a++) {
    const a2 = a * a;
    for (let b = 0; b <= R; b++) {
      const M = a2 + b * b;
      if (M > BOUND) break;
      cnt[M]++;
    }
  }
  // prefix sum -> bucket offsets
  const off = new Int32Array(BOUND + 2);
  let tot = 0;
  for (let M = 0; M <= BOUND; M++) { off[M] = tot; tot += cnt[M]; }
  off[BOUND + 1] = tot; cnt = null;
  const ba = new Uint16Array(tot), bb = new Uint16Array(tot);
  const fill = new Int32Array(BOUND + 1);
  for (let a = 0; a <= R; a++) {
    const a2 = a * a;
    for (let b = 0; b <= R; b++) {
      const M = a2 + b * b;
      if (M > BOUND) break;
      const p = off[M] + fill[M]++;
      ba[p] = a; bb[p] = b;
    }
  }
  console.error(`bucket: ${tot} quadrant reps, ${Math.round((Date.now() - t0) / 100) / 10}s`);

  function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

  function ncut5Of(px, py, k) {
    let best = Infinity;
    const c = [0, 1, 2, 3, 4];
    for (;;) {
      let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
      for (let t = 0; t < 5; t++) {
        const i = c[t];
        if (px[i] < minx) minx = px[i]; if (px[i] > maxx) maxx = px[i];
        if (py[i] < miny) miny = py[i]; if (py[i] > maxy) maxy = py[i];
      }
      const sp = Math.max(maxx - minx, maxy - miny) + 1;
      if (sp < best) best = sp;
      let i = 4;
      while (i >= 0 && c[i] === k - 5 + i) i--;
      if (i < 0) break;
      c[i]++;
      for (let j = i + 1; j < 5; j++) c[j] = c[j - 1] + 1;
    }
    return best;
  }

  const nQ = Q0S.length;
  const best = new Array(nQ).fill(null);
  const clsCount = new Int32Array(64 * 64); // per q0 reuse
  const touched = new Int32Array(64 * 64);
  const px = new Int32Array(80), py = new Int32Array(80);
  let nAdm = 0, nBigClass = 0, nClass5 = 0;

  for (let M = 325; M <= BOUND; M++) {
    const lo = off[M], hi = off[M + 1];
    const k = hi - lo;
    if (k === 0) continue;
    // r2 from quadrant reps
    let r2 = 0;
    for (let i = lo; i < hi; i++) {
      const a = ba[i], b = bb[i];
      if (a > 0 && b > 0) r2 += 4; else r2 += (a === 0 && b === 0) ? 1 : 2;
    }
    if (r2 < 20) continue;
    nAdm++;
    for (let qi = 0; qi < nQ; qi++) {
      const q0 = Q0S[qi];
      let nTouched = 0;
      let maxCls = 0;
      for (let i = lo; i < hi; i++) {
        const a = ba[i], b = bb[i];
        // full sign expansion (matches mscan.py reps())
        if (a > 0 && b > 0) {
          for (let v = 0; v < 4; v++) {
            const r0 = ((v & 1 ? -a : a) % q0 + q0) % q0;
            const r1 = ((v & 2 ? -b : b) % q0 + q0) % q0;
            const key = r0 * 64 + r1;
            if (clsCount[key] === 0) touched[nTouched++] = key;
            const c = ++clsCount[key];
            if (c > maxCls) maxCls = c;
          }
        } else if (a === 0 && b === 0) {
          const key = 0;
          if (clsCount[key] === 0) touched[nTouched++] = key;
          const c = ++clsCount[key];
          if (c > maxCls) maxCls = c;
        } else {
          // exactly one of a,b is zero: two sign variants
          const za = a === 0, n = za ? b : a;
          for (let v = 0; v < 2; v++) {
            const s = v ? -n : n;
            const r0 = (za ? 0 : s) % q0, r1 = (za ? s : 0) % q0;
            const key = ((r0 % q0) + q0) % q0 * 64 + (((r1 % q0) + q0) % q0);
            if (clsCount[key] === 0) touched[nTouched++] = key;
            const c = ++clsCount[key];
            if (c > maxCls) maxCls = c;
          }
        }
      }
      if (maxCls >= 5) {
        for (let ti = 0; ti < nTouched; ti++) {
          const key = touched[ti];
          const csize = clsCount[key];
          if (csize >= 5) {
            const r0 = (key / 64) | 0, r1 = key % 64;
            if (gcd(gcd(r0, r1), q0) === 1) {
              if (csize > 80) { nBigClass++; }
              else {
                nClass5++;
                const w0x = (q0 - r0) % q0, w0y = (q0 - r1) % q0;
                let n = 0;
                for (let i = lo; i < hi; i++) {
                  const a = ba[i], b = bb[i];
                  if (a > 0 && b > 0) {
                    for (let v = 0; v < 4; v++) {
                      const x = v & 1 ? -a : a, y = v & 2 ? -b : b;
                      if ((((x % q0) + q0) % q0) === r0 && ((((y % q0) + q0) % q0) === r1)) {
                        px[n] = (x + w0x) / q0; py[n] = (y + w0y) / q0; n++;
                      }
                    }
                  } else if (!(a === 0 && b === 0)) {
                    const za = a === 0, nn = za ? b : a;
                    for (let v = 0; v < 2; v++) {
                      const s = v ? -nn : nn;
                      const x = za ? 0 : s, y = za ? s : 0;
                      if ((((x % q0) + q0) % q0) === r0 && ((((y % q0) + q0) % q0) === r1)) {
                        px[n] = (x + w0x) / q0; py[n] = (y + w0y) / q0; n++;
                      }
                    }
                  } else if (r0 === 0 && r1 === 0) {
                    px[n] = w0x / q0; py[n] = w0y / q0; n++;
                  }
                }
                if (n !== csize) throw new Error(`class size mismatch M=${M} q0=${q0} ${n}!=${csize}`);
                const nc = ncut5Of(px, py, n);
                const b = best[qi];
                if (!b || nc < b.ncut5 || (nc === b.ncut5 && M < b.M)) {
                  best[qi] = { ncut5: nc, M, rho: [r0, r1], size: n };
                }
              }
            }
          }
        }
      }
      for (let ti = 0; ti < nTouched; ti++) clsCount[touched[ti]] = 0;
    }
  }

  const rows = {};
  for (let qi = 0; qi < nQ; qi++) if (best[qi]) rows[Q0S[qi]] = best[qi];
  const out = { bound: BOUND, q0s: Q0S, nAdmissibleM: nAdm, nClass5Processed: nClass5, skippedBigClasses: nBigClass, per_q0: rows };
  const json = JSON.stringify(out, null, 1);
  const jf = arg('--json', null);
  if (jf) require('fs').writeFileSync(jf, json + '\n');
  console.log(JSON.stringify({ bound: BOUND, nAdm, nClass5, nBigClass, secs: Math.round((Date.now() - t0) / 100) / 10 }));
  for (let qi = 0; qi < nQ; qi++) if (best[qi]) console.log(`q0=${Q0S[qi]}: ncut5=${best[qi].ncut5} argminM=${best[qi].M} size=${best[qi].size} rho=${best[qi].rho}`);
}

main();
