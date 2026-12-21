#!/usr/bin/env node
// w142check.js — aggregate verification of all w142 outputs.
// Epistemic mode: this script only re-reads recorded outputs and asserts
// the claims made in the README. It runs no new searches.
'use strict';
const fs = require('fs');
const path = require('path');

const DIR = path.join(__dirname, 'outputs');
let fails = 0;
const ok = (cond, label) => {
  console.log((cond ? 'PASS ' : 'FAIL ') + label);
  if (!cond) fails++;
};
const read = (f) => fs.readFileSync(path.join(DIR, f), 'utf8');

// --- 1. regression: 8 modes, old vs new byte-identical -------------------
const modes = ['d16','d32','d48','d64','d80','d96','d11','d34'];
for (const m of modes) {
  const a = fs.readFileSync(path.join(DIR, `w142-reg-${m}-old.txt`));
  const b = fs.readFileSync(path.join(DIR, `w142-reg-${m}-new.txt`));
  ok(a.equals(b), `reg ${m}: old vs new byte-identical (${a.length} bytes)`);
}

// --- helpers --------------------------------------------------------------
function summary(txt) {
  const g = (re) => { const mt = txt.match(re); return mt ? +mt[1] : null; };
  return {
    formOK:   g(/refined pattern form vs truth: (\d+) OK/),
    formV:    g(/refined pattern form vs truth: \d+ OK, (\d+) VIOLATIONS/),
    naiveFP:  g(/naive pattern form vs truth: \d+ OK, (\d+) FALSE-POSITIVE/),
    naiveMiss:g(/naive pattern form vs truth: \d+ OK, \d+ FALSE-POSITIVE, (\d+) MISS/),
    structOK: g(/structure OK (\d+) fail/),
    structF:  g(/structure OK \d+ fail (\d+)/),
    realized: g(/# realized patterns: (\d+) ;/),
    dead:     g(/; dead_\d+: (\d+) \(/),
  };
}
const count = (txt, re) => (txt.match(re) || []).length;

// --- 2. threshold battery: 12 rows ---------------------------------------
// old: dirty (m=64 sigma=1 struct fails, FORM violations, naive MISS)
// new: clean (0 violations, 0 miss, 0 struct fail)
// truth invariant: realized & dead identical old vs new
const thModes = { d16:16, d32:32, d48:48, d80:80 };
for (const m of Object.keys(thModes)) {
  for (const k of [64, 65, 66]) {
    const o = read(`w142-th-${m}-k${k}-old.txt`);
    const n = read(`w142-th-${m}-k${k}-new.txt`);
    const so = summary(o), sn = summary(n);
    const m64o = count(o, /m=64 sigma=1/g);
    ok(so.formV > 0 && so.naiveMiss === so.formV && m64o === so.structF && m64o > 0,
       `th ${m} k=${k}: old dirty (formV=${so.formV} miss=${so.naiveMiss} m64=${m64o})`);
    ok(sn.formV === 0 && sn.naiveMiss === 0 && sn.naiveFP === 0 && sn.structF === 0,
       `th ${m} k=${k}: new clean (formV=0 miss=0 structF=0)`);
    ok(so.realized === sn.realized && so.dead === sn.dead,
       `th ${m} k=${k}: truth invariant (realized ${so.realized}=${sn.realized}, dead ${so.dead}=${sn.dead})`);
    // all old struct fails are m=64 (no m=128: depth2 = v2(f)+2 <= 7 for f=16..80, but 2^7=128 coordinate needs k mod 128 in {0,1,2}; k=64,65,66 -> k mod 128 = 64,65,66, no d=128 in split)
    ok(count(o, /m=128 sigma=1/g) === 0, `th ${m} k=${k}: old has no m=128 residual`);
  }
}

// --- 3. t2: 2^7 coordinate differential ----------------------------------
{
  const o16 = read('w142-t2-d16-k256-old.txt'), n16 = read('w142-t2-d16-k256-new.txt');
  const o32 = read('w142-t2-d32-k256-old.txt'), n32 = read('w142-t2-d32-k256-new.txt');
  const s = summary;
  const c16 = count(o16, /m=64 sigma=1/g), c128_16 = count(o16, /m=128 sigma=1/g);
  const c32 = count(o32, /m=64 sigma=1/g), c128_32 = count(o32, /m=128 sigma=1/g);
  ok(c16 > 0 && c128_16 === 0, `t2 f=16 k=256 old: m=64 residual only (${c16}, m=128: ${c128_16})`);
  ok(c32 > 0 && c128_32 > 0, `t2 f=32 k=256 old: m=64 (${c32}) AND m=128 (${c128_32}) residuals`);
  const sn16 = s(n16), sn32 = s(n32);
  ok(sn16.formV === 0 && sn16.naiveMiss === 0 && sn16.structF === 0, 't2 f=16 k=256 new: clean');
  ok(sn32.formV === 0 && sn32.naiveMiss === 0 && sn32.structF === 0, 't2 f=32 k=256 new: clean');
  const so16 = s(o16), so32 = s(o32);
  ok(so16.realized === sn16.realized && so16.dead === sn16.dead, 't2 f=16 k=256: truth invariant');
  ok(so32.realized === sn32.realized && so32.dead === sn32.dead, 't2 f=32 k=256: truth invariant');
  // co-firing: k≡0,1,2 mod 128 ⟹ k≡0,1,2 mod 64, so m=64 co-fires with m=128
  ok(c128_32 <= c32, 't2 f=32 k=256: m=128 count <= m=64 count (co-firing structure)');
  ok(fs.existsSync(path.join(DIR, 'w142-t2-d32-k257-old.txt.FAILED')) &&
     fs.existsSync(path.join(DIR, 'w142-t2-d32-k257-new.txt.FAILED')),
     't2 f=32 k=257: OOM recorded (.FAILED markers, both engines)');
}

// --- 4. d96-193 closure ---------------------------------------------------
{
  const fx = read('w142-d96-193-fixed.txt');
  const sf = summary(fx);
  ok(sf.formV === 0 && sf.naiveMiss === 0 && sf.structF === 0,
     `d96 k=193 fixed: clean (formV=0 miss=0 structF=0, formOK=${sf.formOK})`);
  // pre-fix published bytes reproduced by the P1 engine (byte-identical)
  const a = fs.readFileSync(path.join(DIR, 'repro-d96-193-w140patched.txt'));
  const b = fs.readFileSync(path.join(DIR, 'w140-d96-193-patched.txt'));
  ok(a.equals(b), 'd96 k=193: P1-engine repro byte-identical to published w140 patched output');
  ok(fs.existsSync(path.join(DIR, 'w142-b-d96-k386-old.txt.FAILED')) &&
     fs.existsSync(path.join(DIR, 'w142-b-d96-k386-new.txt.FAILED')),
     'd96 k=386 (w140 prediction (b)): OOM recorded on this host (.FAILED markers)');
}

// --- 5. t3: cycle-2 (k=128,129,130) + negative control (k=100) ------------
// Firing law (K1639, refined by t3): old-engine residual class m=2^a fires
// iff depth2 >= a AND k mod 2^a in {0,1,2}.
// (a) negative control d16 k=100 (100 mod 64 = 36): cap inert -> byte-identical.
// (b) d16 k=128,129,130 (k mod 64 in {0,1,2}, depth2=6): m=64 only, no m=128.
// (c) d32 k=128,129,130 (k mod 64 AND mod 128 in {0,1,2}, depth2=7):
//     m=64 AND m=128 fire. m=128 FIRST APPEARS AT k=128 (not k=256:
//     the t2 design assumption "k=256 is the first k with a d=128 split
//     coordinate" is REFUTED by these rows).
{
  const o100 = fs.readFileSync(path.join(DIR, 'w142-t3-d16-k100-old.txt'));
  const n100 = fs.readFileSync(path.join(DIR, 'w142-t3-d16-k100-new.txt'));
  ok(o100.equals(n100), 't3 d16 k=100: negative control, old vs new byte-identical');
  const s100 = summary(o100.toString());
  ok(s100.formV === 0 && s100.naiveMiss === 0 && s100.structF === 0,
     't3 d16 k=100: old clean (no firing coordinate -> cap inert)');
  for (const m of ['d16', 'd32']) {
    for (const k of [128, 129, 130]) {
      const o = read(`w142-t3-${m}-k${k}-old.txt`);
      const n = read(`w142-t3-${m}-k${k}-new.txt`);
      const so = summary(o), sn = summary(n);
      const m64 = count(o, /m=64 sigma=1/g);
      const m128 = count(o, /m=128 sigma=1/g);
      ok(so.formV > 0 && so.naiveMiss === so.formV && m64 + m128 === so.structF && m64 > 0,
         `t3 ${m} k=${k}: old dirty (formV=${so.formV} miss=${so.naiveMiss} m64=${m64} m128=${m128})`);
      ok(m === 'd16' ? m128 === 0 : m128 > 0,
         `t3 ${m} k=${k}: m=128 residuals ${m === 'd16' ? 'absent (depth2=6<7)' : 'present (first appearance k=128)'} (${m128})`);
      ok(sn.formV === 0 && sn.naiveMiss === 0 && sn.naiveFP === 0 && sn.structF === 0,
         `t3 ${m} k=${k}: new clean`);
      ok(so.realized === sn.realized && so.dead === sn.dead,
         `t3 ${m} k=${k}: truth invariant (realized ${so.realized}=${sn.realized}, dead ${so.dead}=${sn.dead})`);
      ok(m128 <= m64, `t3 ${m} k=${k}: m=128 count (${m128}) <= m=64 count (${m64}) (co-firing)`);
    }
  }
}

// --- 6. t4: a=8 extension (d64 k=256) --------------------------------------
// Prediction (registered in runw142d.js header BEFORE the runs): with
// f=64 (v2(f)=6, depth2=8) and k=256 (k mod 2^a = 0 for a=6,7,8), the old
// engine fires m=64 AND m=128 AND m=256 (first appearance of the m=2^8 class).
{
  const o = read('w142-t4-d64-k256-old.txt');
  const n = read('w142-t4-d64-k256-new.txt');
  const so = summary(o), sn = summary(n);
  const m64 = count(o, /m=64 sigma=1/g), m128 = count(o, /m=128 sigma=1/g), m256 = count(o, /m=256 sigma=1/g);
  ok(so.formV > 0 && so.naiveMiss === so.formV && m64 + m128 + m256 === so.structF && m64 > 0 && m128 > 0 && m256 > 0,
     `t4 d64 k=256 old: m=64 (${m64}) + m=128 (${m128}) + m=256 (${m256}) all fire (a=8 first appearance)`);
  ok(sn.formV === 0 && sn.naiveMiss === 0 && sn.naiveFP === 0 && sn.structF === 0,
     't4 d64 k=256 new: clean');
  ok(so.realized === sn.realized && so.dead === sn.dead,
     `t4 d64 k=256: truth invariant (realized ${so.realized}=${sn.realized}, dead ${so.dead}=${sn.dead})`);
}

// --- verdict --------------------------------------------------------------
console.log(fails === 0 ? '\nALL CHECKS PASSED' : `\n${fails} CHECKS FAILED`);
process.exit(fails === 0 ? 0 : 1);
