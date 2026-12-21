#!/usr/bin/env python3
"""make_e17_driver.py — generate the e17 memory-hardened driver from the published e16 driver.

Input pins (published, Amendment 6):
  - e15_block.js          sha256 8bb8b321b434ed6da56d534aeb2790e5ad81f5effe83620543b9d6dd5ace4ef1
  - e16_main_resume.js    sha256 76c825ce31d39843ec09a090662960f879b079ffec2095aab1418482b7aa2136

R6 (single localized change, three exact-match replacements): the per-cycle
stride storage moves from JS arrays-of-4-number-arrays (strideCP[t][k] = a
fresh [a,b,c,d] array, ~92 B/slot) and BigInt snapshot arrays (snapP/snapQ,
~40 B/slot) to flat typed arrays:

  - strideCP[t] = Int32Array(cap*4), slot k at offset k*4   (16 B/slot)
  - snapP/snapQ = Float64Array(cap)                          (16 B/slot pair)

CF reduced states satisfy |hp| <= s = isqrt(D) < 2^53 and 1 <= hq <= 2s+2 < 2^53
for every branch in the table (largest D = 9.46e23, s ~ 9.7e11), so
Number()/Float64 round-trips are exact; matrix entries are residues mod l
(l <= ~250), exact in Int32. cap starts at 16 slots and doubles when needed
(amortized O(1) per slot). e15CPat reads the flat layout and rebuilds the
4-number matrix + BigInt state per query.

Memory per cycle drops ~6x (np=6, lambda=1.1G: ~680 MB -> ~120 MB), raising the
judgeable per-cycle lambda ceiling from ~1.5G (OOM at the ~1.09 GB cgroup limit)
to ~8G. Judgment outputs are unchanged: same matrices, same values, same
determinism, so a completed e17 run reproduces the e16 monolithic log
byte-identically (validated by e17test T4 = the e16test gate re-run under the
new driver, plus a w6b full-judgment field comparison against the published
run11/run12 values).

Outputs (this directory):
  - e15_block_flat.js   (e15_block.js + R6a: e15CPat reads the flat layout)
  - e17_main_resume.js  (e16_main_resume.js + R6b/R6c: flat stride init/push)
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E15_BLOCK_PIN = "8bb8b321b434ed6da56d534aeb2790e5ad81f5effe83620543b9d6dd5ace4ef1"
E16_DRIVER_PIN = "76c825ce31d39843ec09a090662960f879b079ffec2095aab1418482b7aa2136"


def pin(name, want):
    with open(os.path.join(HERE, name), "rb") as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        sys.exit(f"{name} sha256 mismatch: {got} != {want}")
    return data


def replace_once(text, old, new, what):
    n = text.count(old)
    if n != 1:
        sys.exit(f"{what}: expected exactly 1 occurrence, found {n}")
    return text.replace(old, new)


# ---------------- e15_block.js: R6a (e15CPat flat reads) ----------------
block = pin("e15_block.js", E15_BLOCK_PIN).decode("utf-8")
block_old = """  const base = Math.floor(pi / E15_STRIDE);
  let m = cyc.strideCP[t][base].slice();
  let hp = cyc.snapP[base], hq = cyc.snapQ[base];
"""
block_new = """  const base = Math.floor(pi / E15_STRIDE);
  const s4 = base * 4, scFlat = cyc.strideCP[t];
  let m = [scFlat[s4], scFlat[s4 + 1], scFlat[s4 + 2], scFlat[s4 + 3]];
  let hp = BigInt(cyc.snapP[base]), hq = BigInt(cyc.snapQ[base]);
"""
block = replace_once(block, block_old, block_new, "R6a e15CPat flat reads")
with open(os.path.join(HERE, "e15_block_flat.js"), "wb") as f:
    f.write(block.encode("utf-8"))
print(f"written e15_block_flat.js: {len(block.encode('utf-8'))} bytes, sha256 {hashlib.sha256(block.encode('utf-8')).hexdigest()}")

# ---------------- e16_main_resume.js: R6b (flat stride init) + R6c (flat push) ----------------
drv = pin("e16_main_resume.js", E16_DRIVER_PIN).decode("utf-8")
init_old = """  const strideCP = new Array(np); for (let t = 0; t < np; t++) strideCP[t] = [[1, 0, 0, 1]];
  const snapP = [entryP], snapQ = [entryQ]; // index 0 = 入口状態（初期 push 必須）
"""
init_new = """  // (R6) flat typed-array stride storage (e17 memory hardening): strideCP[t] = Int32Array(cap*4)
  // with slot k at offset k*4; snapP/snapQ = Float64Array(cap). CF reduced states satisfy
  // |hp| <= s < 2^53 and 1 <= hq <= 2s+2 < 2^53 (exact Number()/Float64 round-trips); matrix
  // entries are residues mod l, exact in Int32. cap starts at 16 slots and doubles as needed.
  let snapCap = 16;
  const strideCP = new Array(np); for (let t = 0; t < np; t++) { strideCP[t] = new Int32Array(snapCap * 4); strideCP[t].set([1, 0, 0, 1]); }
  let snapP = new Float64Array(snapCap), snapQ = new Float64Array(snapCap); // index 0 = 入口状態（初期 push 必須）
  snapP[0] = Number(entryP); snapQ[0] = Number(entryQ);
"""
drv = replace_once(drv, init_old, init_new, "R6b flat stride init")

push_old = """    if (pos % E15_STRIDE === 0) { for (let t = 0; t < np; t++) strideCP[t].push(cpRun[t].slice()); snapP.push(hp); snapQ.push(hq); }
"""
push_new = """    if (pos % E15_STRIDE === 0) {
      const kSnap = pos / E15_STRIDE;
      if (kSnap >= snapCap) {
        snapCap = snapCap * 2;
        for (let t = 0; t < np; t++) { const ns = new Int32Array(snapCap * 4); ns.set(strideCP[t]); strideCP[t] = ns; }
        const npp = new Float64Array(snapCap); npp.set(snapP); snapP = npp;
        const nqq = new Float64Array(snapCap); nqq.set(snapQ); snapQ = nqq;
      }
      for (let t = 0; t < np; t++) { const s4 = kSnap * 4, cr = cpRun[t], sc = strideCP[t]; sc[s4] = cr[0]; sc[s4 + 1] = cr[1]; sc[s4 + 2] = cr[2]; sc[s4 + 3] = cr[3]; }
      snapP[kSnap] = Number(hp); snapQ[kSnap] = Number(hq);
    }
"""
drv = replace_once(drv, push_old, push_new, "R6c flat stride push")
with open(os.path.join(HERE, "e17_main_resume.js"), "wb") as f:
    f.write(drv.encode("utf-8"))
print(f"written e17_main_resume.js: {len(drv.encode('utf-8'))} bytes, sha256 {hashlib.sha256(drv.encode('utf-8')).hexdigest()}")
