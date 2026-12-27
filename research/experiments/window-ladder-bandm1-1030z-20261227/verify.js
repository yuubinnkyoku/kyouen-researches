'use strict';
// WINDOW LADDER + BAND-M1 UNIVERSAL kit verifier (fast lane 1045z, 2026-12-27).
// Claims verified (all proved by hand in report.md; machine checks child values,
// finite windows, class splits, and tamper detection):
//   W2  : z in [0,s-3]: has-1 X (incl all-ones) H(z+2;X;z)=2(z%2); 1-free X =0.
//   W3  : z in [0,s-3]: non-all-ones has-1 X H(z+3;X;z)=2((z+3)%2); all-ones =0.
//   W4  : z in [0,s-5]: non-AO has-1 X H(z+4;X;z)= 2((z+4)%2) if ones>=2 & X!=(2,1^(s-2)); =1 if ones=1 or X=(2,1^(s-2)).
//   S   : s odd, ALL has-1 X: sigma(s)=2.
//   B   : non-AO has-1 X, s>=3: explicit full rows s-1 (rho) and s-2 (sigma);
//         collapse to (s-1,1) rows for all R (K3514 BAND-M1 rows s-1/s-2).
//   T   : non-AO has-1 X: tau(s-1)=2((s-3)%2), tau(s)=2(s%2); all-ones tau(s)=0.
//   OPT : K3516 3-option decomposition A/B child options for generic X.
//   AO2 : all-ones rows s-1/s-2 = non-AO explicit rows except exactly one point.
// fail-closed + deterministic: audit.json byte-identical across runs.
const fs = require('fs');
const path = require('path');
const { H, Hraw, norm } = require('./engine.js');
const { v } = require('./vtoken.js');
const { CF } = require('./cf.js');

function sum(X){ return X.reduce((a,b)=>a+b,0); }
function isAO(X){ return X.every(x=>x===1); }
function ones(X){ return X.filter(x=>x===1).length; }
function is21k(X){ const s=sum(X); return X.length===s-1 && X[0]===2; }
function rm1(X){ const i=X.indexOf(1); return norm(X.slice(0,i).concat(X.slice(i+1))); }
function fams(s) {
  const out = [];
  function rec(rem, maxP, cur) {
    if (rem === 0) { if (cur.length >= 2) out.push(norm(cur)); return; }
    for (let p = Math.min(maxP, rem); p >= 1; p--) rec(rem - p, p, cur.concat([p]));
  }
  rec(s, s, []);
  return out;
}
function explRho(s,R){ if (R<=s-1) return 2*(R%2); if (R===s) return 1; return (s%2===0)?0:1; }
function explSig(s,R){ if (R<=s-2) return 2*(R%2); if (R===s-1) return 1; if (s%2===0) return 0; if (R===s) return 2; return 1; }

const batteries = [];
function run(name, fn) {
  const b = { name, pts: 0, bad: 0, firstBad: [] };
  const chk = (cond, info) => { b.pts++; if (!cond) { b.bad++; if (b.firstBad.length < 8) b.firstBad.push(info || {}); } };
  fn(chk);
  batteries.push(b);
}

// X0: engine vs raw engine (no empty-fiber shortcut), grid
run('X0', (chk) => {
  for (let s=3; s<=8; s++) for (const X of fams(s)) {
    for (let z=0; z<=s+1; z++) for (let R=0; R<=s+z+4; R++) {
      chk(H(R,X,z) === Hraw(R,X,z), {X:X.join(','),z,R});
    }
  }
});
// C0: closed-form crosses v (K0832) and CF (K3509) vs engine
run('C0', (chk) => {
  for (let x=2; x<=20; x++) for (let z=0; z<=x+2; z++) for (let R=0; R<=2*x+6; R++) {
    chk(H(R,[x],z) === v(x,z,R), {x,z,R,a:H(R,[x],z),e:v(x,z,R)});
  }
  for (let k=2; k<=20; k++) { const X=new Array(k).fill(1);
    for (let z=0; z<=k+2; z++) for (let R=0; R<=2*k+6; R++) {
      chk(H(R,X,z) === CF(k,z,R), {k,z,R,a:H(R,X,z),e:CF(k,z,R)});
    }
  }
});
// B1: W2 complete s=3..16 (all families: has-1 incl AO -> 2(z%2); 1-free -> 0)
run('B1', (chk) => {
  for (let s=3; s<=16; s++) for (const X of fams(s)) {
    const h1 = X.includes(1);
    for (let z=0; z<=s-3; z++) {
      const e = h1 ? 2*(z%2) : 0;
      chk(H(z+2,X,z) === e, {X:X.join(','),s,z,a:H(z+2,X,z),e});
    }
  }
});
// B2: W3 complete s=4..16 (non-AO: 2((z+3)%2) on [0,s-3]; AO: 0 on [0,s-3])
run('B2', (chk) => {
  for (let s=4; s<=16; s++) for (const X of fams(s)) {
    if (!X.includes(1)) continue;
    for (let z=0; z<=s-3; z++) {
      const e = isAO(X) ? 0 : 2*((z+3)%2);
      chk(H(z+3,X,z) === e, {X:X.join(','),s,z,a:H(z+3,X,z),e});
    }
  }
});
// B3: W4 complete s=5..16 (non-AO only)
run('B3', (chk) => {
  for (let s=5; s<=16; s++) for (const X of fams(s)) {
    if (!X.includes(1) || isAO(X)) continue;
    const g = ones(X)>=2 && !is21k(X);
    for (let z=0; z<=s-5; z++) {
      const e = g ? 2*((z+4)%2) : 1;
      chk(H(z+4,X,z) === e, {X:X.join(','),s,z,a:H(z+4,X,z),e});
    }
  }
});
// B4: S complete s odd 3..17, ALL has-1 (incl AO): sigma(s)=2
run('B4', (chk) => {
  for (let s=3; s<=17; s+=2) for (const X of fams(s)) {
    if (!X.includes(1)) continue;
    chk(H(s,X,s-2) === 2, {X:X.join(','),s,a:H(s,X,s-2)});
  }
});
// B5: explicit rows s=3..16 complete non-AO, R in [0, 2s+n+2]; + far spots s=17..20
run('B5', (chk) => {
  for (let s=3; s<=16; s++) for (const X of fams(s)) {
    if (!X.includes(1) || isAO(X)) continue;
    const n = X.length, capR = 2*s+n+2;
    for (let R=0; R<=capR; R++) {
      chk(H(R,X,s-1) === explRho(s,R), {row:'rho',X:X.join(','),s,R,a:H(R,X,s-1),e:explRho(s,R)});
      chk(H(R,X,s-2) === explSig(s,R), {row:'sig',X:X.join(','),s,R,a:H(R,X,s-2),e:explSig(s,R)});
    }
  }
  const spots = [ [17,[[16,1],[10,6,1],[5,4,4,3,1],[9,7,1]]], [18,[[17,1],[9,8,1],[6,4,4,3,1]]],
                  [19,[[18,1],[10,8,1],[5,5,5,3,1]]], [20,[[19,1],[10,9,1],[7,7,5,1]]] ];
  for (const [s, fs] of spots) for (const X of fs) {
    for (let R=0; R<=s+24; R++) {
      chk(H(R,X,s-1) === explRho(s,R), {row:'rho',X:X.join(','),s,R,a:H(R,X,s-1),e:explRho(s,R)});
      chk(H(R,X,s-2) === explSig(s,R), {row:'sig',X:X.join(','),s,R,a:H(R,X,s-2),e:explSig(s,R)});
    }
  }
});
// B6: collapse vs (s-1,1) rows, same ranges
run('B6', (chk) => {
  for (let s=3; s<=16; s++) { const Y=[s-1,1];
    for (const X of fams(s)) {
      if (!X.includes(1) || isAO(X)) continue;
      const n = X.length, capR = 2*s+n+2;
      for (let R=0; R<=capR; R++) {
        chk(H(R,X,s-1) === H(R,Y,s-1), {row:'rho',X:X.join(','),s,R});
        chk(H(R,X,s-2) === H(R,Y,s-2), {row:'sig',X:X.join(','),s,R});
      }
    }
  }
});
// B7: T edge points: non-AO tau(s)=2(s%2), tau(s-1)=2((s-3)%2); AO tau(s)=0
run('B7', (chk) => {
  for (let s=4; s<=17; s++) for (const X of fams(s)) {
    if (!X.includes(1)) continue;
    if (isAO(X)) {
      chk(H(s,X,s-3) === 0, {X:X.join(','),s,a:H(s,X,s-3)});
      chk(H(s-1,X,s-3) === 2*((s-3)%2), {X:X.join(','),s,a:H(s-1,X,s-3)});
    } else {
      chk(H(s,X,s-3) === 2*(s%2), {X:X.join(','),s,a:H(s,X,s-3)});
      chk(H(s-1,X,s-3) === 2*((s-3)%2), {X:X.join(','),s,a:H(s-1,X,s-3)});
    }
  }
});
// B8: K3516 A/B options for generic X (ones>=2, not (2,1^k)), s=6..14, R in [1,2s]
run('B8', (chk) => {
  for (let s=6; s<=14; s++) for (const X of fams(s)) {
    if (!X.includes(1) || isAO(X)) continue;
    if (ones(X) < 2 || is21k(X)) continue;
    const Y = [s-2,1];
    const Z = rm1(X);
    for (let R=1; R<=2*s; R++) {
      const seen = new Set();
      for (let i=0; i<X.length; i++) { const a=X[i]; if (a<2 || seen.has(a)) continue; seen.add(a);
        const Xa = norm(X.slice(0,i).concat([a-1], X.slice(i+1)));
        chk(H(R-1,Xa,s-3) === H(R-1,Y,s-3), {opt:'A',X:X.join(','),s,R});
      }
      chk(H(R-1,Z,s-2) === H(R-1,Y,s-2), {opt:'B',X:X.join(','),s,R});
    }
  }
});
// B9: all-ones rows s-1/s-2 vs non-AO explicit forms: exactly one deviation point
run('B9', (chk) => {
  for (let s=3; s<=16; s++) { const X = new Array(s).fill(1);
    const capR = 2*s+6;
    const devRho = (s%2===1) ? [s+2] : [];
    const devSig = (s%2===1) ? [s+1] : [s+3];
    for (let R=0; R<=capR; R++) {
      const dr = H(R,X,s-1), ds = H(R,X,s-2);
      const er = explRho(s,R), es = explSig(s,R);
      const rMatch = dr===er, sMatch = ds===es;
      if (devRho.includes(R)) chk(!rMatch, {row:'rho-dev',s,R,a:dr,e:er});
      else chk(rMatch, {row:'rho',s,R,a:dr,e:er});
      if (devSig.includes(R)) chk(!sMatch, {row:'sig-dev',s,R,a:ds,e:es});
      else chk(sMatch, {row:'sig',s,R,a:ds,e:es});
    }
  }
});

// TAMPER: each false claim must produce violations (detector sanity)
const tampers = [];
function tamper(name, fn) {
  let viol = 0;
  fn(() => { viol++; });
  tampers.push({ name, viol });
}
tamper('T1: W2 1-free pred 2(z%2)', (bad) => {
  for (let s=4; s<=14; s++) for (const X of fams(s)) { if (X.includes(1)) continue;
    for (let z=1; z<=s-3; z+=2) if (H(z+2,X,z) !== 2*(z%2)) bad(); }
});
tamper('T2: W3 all-ones pred 2((z+3)%2)', (bad) => {
  for (let s=4; s<=14; s++) { const X=new Array(s).fill(1);
    for (let z=0; z<=s-4; z++) if (H(z+3,X,z) !== 2*((z+3)%2)) bad(); }
});
tamper('T3: W4 ones=1 pred 2((z+4)%2)', (bad) => {
  for (let s=5; s<=14; s++) for (const X of fams(s)) {
    if (!X.includes(1) || isAO(X) || ones(X)!==1) continue;
    for (let z=0; z<=s-5; z++) if (H(z+4,X,z) !== 2*((z+4)%2)) bad(); }
});
tamper('T4: sigma(s)=1 (s odd)', (bad) => {
  for (let s=5; s<=15; s+=2) for (const X of fams(s)) { if (!X.includes(1)) continue;
    if (H(s,X,s-2) !== 1) bad(); }
});
tamper('T5: rho far s odd pred 0', (bad) => {
  for (let s=5; s<=15; s+=2) for (const X of fams(s)) { if (!X.includes(1) || isAO(X)) continue;
    for (let R=s+1; R<=2*s; R++) if (H(R,X,s-1) !== 0) bad(); }
});
tamper('T6: sigma row s odd pred 1 at R=s', (bad) => {
  for (let s=5; s<=15; s+=2) for (const X of fams(s)) { if (!X.includes(1) || isAO(X)) continue;
    if (H(s,X,s-2) !== 1) bad(); }
});
tamper('T7: collapse incl all-ones', (bad) => {
  for (let s=5; s<=15; s+=2) { const X=new Array(s).fill(1), Y=[s-1,1];
    for (let R=0; R<=2*s+4; R++) if (H(R,X,s-1) !== H(R,Y,s-1)) bad(); }
});
tamper('T8: AO tau(s) pred 2(s%2)', (bad) => {
  for (let s=5; s<=15; s+=2) { const X=new Array(s).fill(1);
    if (H(s,X,s-3) !== 2*(s%2)) bad(); }
});

// assemble audit (deterministic)
let pass = true;
const auditB = batteries.map(b => ({ name: b.name, pts: b.pts, bad: b.bad, firstBad: b.firstBad }));
for (const b of batteries) if (b.bad !== 0) pass = false;
const auditT = tampers.map(t => ({ name: t.name, viol: t.viol }));
for (const t of tampers) if (t.viol === 0) pass = false; // detector failed to detect
const audit = { kit: 'window-ladder-bandm1-1045z-20261227', pass, batteries: auditB, tampers: auditT,
  totals: { pts: batteries.reduce((a,b)=>a+b.pts,0), bad: batteries.reduce((a,b)=>a+b.bad,0) } };
fs.mkdirSync(path.join(__dirname, 'output'), { recursive: true });
fs.writeFileSync(path.join(__dirname, 'output', 'audit.json'), JSON.stringify(audit, null, 1) + '\n');
for (const b of batteries) console.log(b.name + ': pts=' + b.pts + ' bad=' + b.bad + (b.bad? ' FIRST=' + JSON.stringify(b.firstBad[0]) : ''));
for (const t of tampers) console.log('TAMPER ' + t.name + ': violations=' + t.viol);
console.log('TOTAL pts=' + audit.totals.pts + ' bad=' + audit.totals.bad + ' pass=' + pass);
process.exit(pass ? 0 : 1);
