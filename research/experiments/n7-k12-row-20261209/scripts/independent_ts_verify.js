#!/usr/bin/env node
'use strict';
// independent_ts_verify.js — 7x7 k=12 row: independent verification of the
// search2.js DONE log (safety, maximality, D4-inequivalence, orbit histogram,
// rho/minb/tau/b census with integer homogeneous coordinates, K1918 identities).
//
// This is the exact algorithm executed in the Vibe TypeScript sandbox on
// 2026-12-09 (05:0xZ) against run/prod_n7_k12.log; the file-reading shim
// (tools.file_system.read_file chunk loop) is replaced here by fs.readFileSync
// so the same code runs under node. The sandbox execution is the published
// evidence (output/ts_verify_k12.log); this file documents the method.
//
// Usage: node independent_ts_verify.js <log> [catalogJson]
//   - witnesses are read from WITNESS lines of the log
//   - curves are constructed from first principles (integer homogeneous
//     line/circle through stone triples) - catalog only used for the
//     safety/maximality mask pass when provided.
const fs = require('fs');
const N = 7, NP = 49;
const xs = new Int32Array(NP), ys = new Int32Array(NP), sq = new Int32Array(NP);
for (let i = 0; i < NP; i++) { xs[i] = i % N; ys[i] = i / N | 0; sq[i] = xs[i]*xs[i] + ys[i]*ys[i]; }
const log = fs.readFileSync(process.argv[2], 'utf8');
const wits = log.split('\n').filter(l => l.startsWith('WITNESS ')).map(l => JSON.parse(l.slice(8)));
const doneM = log.match(/DONE nodes=(\d+) leaves=(\d+) witnesses=(\d+)/);
const depthM = log.match(/depthNodes: (\[.*?\])/);
console.log('witnesses=' + wits.length + ' done=' + JSON.stringify(doneM && doneM.slice(1)));
console.log('depthNodes=' + (depthM && depthM[1]));
// --- pass 1: safety + maximality via catalog rich curves (mask popcount) ---
let catRich = null;
if (process.argv[3]) {
  const cat = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
  catRich = cat.rich.map(c => c.pts);
}
const pop = (x) => { x = x - ((x >> 1) & 0x55555555); x = (x & 0x33333333) + ((x >> 2) & 0x33333333); return (((x + (x >> 4)) & 0x0f0f0f0f) * 0x01010101) >> 24; };
const fs8 = [(x,y)=>[x,y],(x,y)=>[N-1-x,y],(x,y)=>[x,N-1-y],(x,y)=>[N-1-x,N-1-y],(x,y)=>[y,x],(x,y)=>[N-1-y,x],(x,y)=>[y,N-1-x],(x,y)=>[N-1-y,N-1-x]];
const maps = fs8.map(f => { const mp = new Array(NP); for (let y=0;y<N;y++) for (let x=0;x<N;x++){ const [a,b]=f(x,y); mp[x+N*y]=a+N*b; } return mp; });
let unsafe = 0, nonMax = 0, dupCanon = 0;
const canonSet = new Set(); const orbitHist = {};
for (const w of wits) {
  let lo = 0, hi = 0;
  for (const p of w) { if (p < 24) lo |= 1 << p; else hi |= 1 << (p - 24); }
  if (catRich) {
    let safe = true, covLo = 0, covHi = 0;
    const eLo = (~lo) & 0xffffff, eHi = (~hi) & 0x1ffffff;
    for (const pts of catRich) {
      let cLo = 0, cHi = 0;
      for (const p of pts) { if (p < 24) cLo |= 1 << p; else cHi |= 1 << (p - 24); }
      const c = pop(cLo & lo) + pop(cHi & hi);
      if (c >= 4) { safe = false; break; }
      if (c === 3) { covLo |= cLo; covHi |= cHi; }
    }
    if (!safe) { unsafe++; continue; }
    if (((covLo & eLo) !== eLo) || ((covHi & eHi) !== eHi)) { nonMax++; continue; }
  }
  const forms = new Set(); let canon = null;
  for (const mp of maps) {
    const s = w.map(p => mp[p]).sort((a,b)=>a-b).join(',');
    forms.add(s); if (canon === null || s < canon) canon = s;
  }
  if (canonSet.has(canon)) dupCanon++; else canonSet.add(canon);
  orbitHist[forms.size] = (orbitHist[forms.size]||0)+1;
}
console.log('pass1: unsafe=' + unsafe + ' nonMax=' + nonMax + ' dupCanon=' + dupCanon + ' distinctCanon=' + canonSet.size + ' orbitHist=' + JSON.stringify(orbitHist));
// --- pass 2: rho/minb/tau/b census (integer homogeneous curves, catalog-free) ---
const bHist = {}; const tauHist = {}; const gHist = {};
const rhoOrbits = {}; const minbOrbits = {};
let maxTau = 0, maxB = 0, b1 = 0, tau5 = 0, tau5fail = 0;
let universal = 0, noTau1 = 0, hardDisjoint = 0, hardNoDisjoint = 0;
const famSizes = {}, unionSizes = {};
for (const w of wits) {
  const inSet = new Uint8Array(NP);
  for (const p of w) inSet[p] = 1;
  const empties = []; for (let p = 0; p < NP; p++) if (!inSet[p]) empties.push(p);
  const blockers = new Map(); for (const p of empties) blockers.set(p, []);
  for (let a = 0; a < 12; a++) for (let b = a+1; b < 12; b++) for (let c = b+1; c < 12; c++) {
    const x1=xs[w[a]],y1=ys[w[a]],x2=xs[w[b]],y2=ys[w[b]],x3=xs[w[c]],y3=ys[w[c]];
    const d = (x2-x1)*(y3-y1)-(y2-y1)*(x3-x1);
    let kind,A,B,C,E;
    if (d===0){kind=0;A=y2-y1;B=x1-x2;C=x2*y1-x1*y2;}
    else {const t=sq[w[b]]-sq[w[a]],u=sq[w[c]]-sq[w[a]];
      const Bc=-t*(y3-y1)+u*(y2-y1), Cc=-(x2-x1)*u+(x3-x1)*t;
      E=-d*sq[w[a]]-Bc*x1-Cc*y1; kind=1;A=Bc;B=Cc;C=d;}
    const tm=(1<<a)|(1<<b)|(1<<c);
    for (const p of empties) { const x=xs[p],y=ys[p];
      const on = kind===0 ? (A*x+B*y+C===0) : (C*sq[p]+A*x+B*y+E===0);
      if (on) blockers.get(p).push(tm); }
  }
  let rho = 99, minb = 99, allTau1 = true, guardAND = 0xfff, anyTau1 = false;
  for (const p of empties) {
    const fam = blockers.get(p); const b = fam.length;
    bHist[b]=(bHist[b]||0)+1; if (b===1) b1++;
    if (b<minb) minb=b; if (b>maxB) maxB=b;
    let g=0; if (b>0){g=fam[0];for(let i=1;i<b;i++) g&=fam[i];}
    let tau;
    if (g!==0){tau=1;gHist[g&(g-1)?3:1]=(gHist[g&(g-1)?3:1]||0)+1;anyTau1=true;guardAND&=g;}
    else { gHist[0]=(gHist[0]||0)+1; allTau1=false;
      let f=false;
      for(let i=0;i<12&&!f;i++)for(let j=i+1;j<12;j++){const pm=(1<<i)|(1<<j);let hit=true;
        for(let t=0;t<b;t++) if((fam[t]&pm)===0){hit=false;break;} if(hit){f=true;break;}}
      if(f)tau=2; else {
        let f3=false;
        outer3: for(let i=0;i<12;i++)for(let j=i+1;j<12;j++)for(let k=j+1;k<12;k++){
          const pm=(1<<i)|(1<<j)|(1<<k);let hit=true;
          for(let t=0;t<b;t++) if((fam[t]&pm)===0){hit=false;break;}
          if(hit){f3=true;break outer3;}}
        if(f3)tau=3; else {
          let f4=false;
          outer4: for(let i=0;i<12;i++)for(let j=i+1;j<12;j++)for(let k=j+1;k<12;k++)for(let l=k+1;l<12;l++){
            const pm=(1<<i)|(1<<j)|(1<<k)|(1<<l);let hit=true;
            for(let t=0;t<b;t++) if((fam[t]&pm)===0){hit=false;break;}
            if(hit){f4=true;break outer4;}}
          if(f4)tau=4; else {
            let f5=false;
            outer5: for(let i=0;i<12;i++)for(let j=i+1;j<12;j++)for(let k=j+1;k<12;k++)for(let l=k+1;l<12;l++)for(let m2=l+1;m2<12;m2++){
              const pm=(1<<i)|(1<<j)|(1<<k)|(1<<l)|(1<<m2);let hit=true;
              for(let t=0;t<b;t++) if((fam[t]&pm)===0){hit=false;break;}
              if(hit){f5=true;break outer5;}}
            if(f5){tau=5;tau5++;} else {tau=-1;tau5fail++;} } } }
      }
    }
    tauHist[tau]=(tauHist[tau]||0)+1; if(tau>maxTau)maxTau=tau;
    if(tau<rho) rho=tau;
  }
  rhoOrbits[rho]=(rhoOrbits[rho]||0)+1; minbOrbits[minb]=(minbOrbits[minb]||0)+1;
  if(!anyTau1) noTau1++;
  if(allTau1 && empties.length>0 && guardAND!==0) universal++;
  if (rho>=2) for (const p of empties) {
    const fam = blockers.get(p); if(!fam.length) continue;
    let g=fam[0];for(let i=1;i<fam.length;i++) g&=fam[i];
    if(g!==0) continue;
    let dis=false;
    outerD: for(let i=0;i<fam.length;i++)for(let j=i+1;j<fam.length;j++)
      if((fam[i]&fam[j])===0){dis=true;break outerD;}
    if(dis) hardDisjoint++; else { hardNoDisjoint++;
      let un=0;for(const f2 of fam) un|=f2; let pc=0;let x=un;while(x){x&=x-1;pc++;}
      famSizes[fam.length]=(famSizes[fam.length]||0)+1; unionSizes[pc]=(unionSizes[pc]||0)+1; }
  }
}
console.log('pass2: rhoOrbits=' + JSON.stringify(rhoOrbits) + ' minbOrbits=' + JSON.stringify(minbOrbits));
console.log('pass2: tauHist=' + JSON.stringify(tauHist) + ' maxTau=' + maxTau + ' maxB=' + maxB + ' tau5=' + tau5 + ' tau5fail=' + tau5fail);
console.log('pass2: bHist=' + JSON.stringify(bHist) + ' b1=' + b1);
console.log('pass2: gHist=' + JSON.stringify(gHist) + ' universal=' + universal + ' noTau1=' + noTau1);
console.log('pass2: hardDisjoint=' + hardDisjoint + ' hardNoDisjoint=' + hardNoDisjoint + ' famSizes=' + JSON.stringify(famSizes) + ' unionSizes=' + JSON.stringify(unionSizes));
