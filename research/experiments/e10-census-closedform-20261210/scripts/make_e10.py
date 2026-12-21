#!/usr/bin/env python3
"""Generate e10_census_closedform.js from the pinned e9 script (exact-match patches).

E10 (K2028/K2029): census closed form (Proposition C), point-level valuation
profile (Lemma K' all levels, Lemma V, Lemma E, Corollaries D2/P2), and the
DEAD2 (j2=t) neither-orbit bound sharpening.

The generated script = e9_soft_forcing.js verbatim (S0-S11) with:
  - patch 1: e9.log pinned + parsed (Lemma K class/point lines, j2 histogram,
    trichotomy line) at the end of S0;
  - patch 2: S12 (census closed form), S13 (point-level valuation profile),
    S14 (DEAD2 bound sharpening), S15 (E10 summary) appended after S11.

S0-S11 logic is byte-preserved except the inserted pin/parse block, which only
adds variables (e9Soft, e9Hist, ...) that S0-S11 never references.
"""
import hashlib
import sys

SRC = 'e9_soft_forcing.js'
DST = 'e10_census_closedform.js'
PIN_E9_SCRIPT = '907598eb6915ecfbd15d5323d75c4fac3a8933cf9ce3af82299f6d9956c068a4'
PIN_E9_LOG = '4c7c672239549de70f60435b20adf98ea4c9246994e37dc15703582bb21a81b7'

with open(SRC, 'rb') as f:
    src_bytes = f.read()
got = hashlib.sha256(src_bytes).hexdigest()
if got != PIN_E9_SCRIPT:
    sys.exit('e9 script sha256 mismatch: ' + got)
src = src_bytes.decode('utf-8')

# ---------------- patch 1: e9.log pin + parse (end of S0) ----------------
ANCHOR1 = "console.log('e7.log parsed: S9 rows='+Object.keys(e7S9).length+' S10 rows='+Object.keys(e7S10).length+' allHard='+e7AllHardN+' gList='+e7Glist.length+' accidental='+e7AccN);"
if src.count(ANCHOR1) != 1:
    sys.exit('anchor1 not unique')
BLOCK1 = ANCHOR1 + r"""
// ---------- S0e (E10): pin + parse e9.log ----------
const E9 = path.resolve(__dirname, '..', '..', 'e9-soft-forcing-20261209');
const E9LOG=path.join(E9,'output','run1','e9.log');
const PIN_E9LOG='""" + PIN_E9_LOG + r"""';
{
  const got=sha256(E9LOG);
  console.log(`e9.log sha256 = ${got} ${got===PIN_E9LOG?'[PIN OK]':'[PIN MISMATCH]'}`);
  if(got!==PIN_E9LOG)bad('pin e9.log');
}
const e9text=fs.readFileSync(E9LOG,'utf8');
let e9LkClasses=-1,e9Soft=-1,e9SoftPts=-1,e9HardPts=-1,e9LjBad=-1;
let e9TriHard=-1,e9TriSoftMain=-1,e9TriSoftFlip=-1,e9TriMixed=-1;
const e9Hist={};
for(const line of e9text.split('\n')){
  let m=line.match(/^class-level: j=t-1 classes (\d+) \(z odd \d+, v2\(M\)=3 \d+, 2-unit decided \d+, soft (\d+)\)$/);
  if(m){e9LkClasses=+m[1];e9Soft=+m[2];continue;}
  m=line.match(/^j2 histogram over classes of 2-unit branches: (.*)$/);
  if(m){for(const tok of m[1].split(' ')){const mm=tok.match(/^(\d+):(\d+)$/);if(!mm){bad('e9 histogram token '+tok);continue;}e9Hist[+mm[1]]=+mm[2];}continue;}
  m=line.match(/^point-level: (\d+) points in j=t-1 classes/);
  if(m){e9SoftPts=+m[1];continue;}
  m=line.match(/^Lemma J 2-unit point check: (\d+) points with hard decided 2-unit, blocked-side v2<t violations (\d+)$/);
  if(m){e9HardPts=+m[1];e9LjBad=+m[2];continue;}
  m=line.match(/^trichotomy: hard-neither (\d+) \/ main-forced (\d+) \/ flip-forced (\d+) of MIXED (\d+);/);
  if(m){e9TriHard=+m[1];e9TriSoftMain=+m[2];e9TriSoftFlip=+m[3];e9TriMixed=+m[4];continue;}
}
if(e9LkClasses!==24216||e9Soft!==24216)bad('e9 Lemma K class line parse: '+e9LkClasses+'/'+e9Soft);
if(e9SoftPts!==704)bad('e9 soft point parse: '+e9SoftPts);
if(e9HardPts!==632||e9LjBad!==0)bad('e9 Lemma J parse: '+e9HardPts+'/'+e9LjBad);
if(e9TriHard!==39390||e9TriSoftMain!==2432||e9TriSoftFlip!==2432||e9TriMixed!==44254)bad('e9 trichotomy parse: '+e9TriHard+'/'+e9TriMixed);
{
  let s=0;for(const k in e9Hist)s+=e9Hist[k];
  if(Object.keys(e9Hist).length!==6||s!==79358)bad('e9 histogram parse: levels='+Object.keys(e9Hist).length+' sum='+s);
}
console.log('e9.log parsed: soft classes '+e9Soft+', j2 histogram sum '+Object.keys(e9Hist).reduce((a,k)=>a+e9Hist[k],0)+', soft pts '+e9SoftPts+', hard pts '+e9HardPts+', tri '+e9TriHard+'/'+e9TriMixed);
"""
src = src.replace(ANCHOR1, BLOCK1)

# ---------------- patch 2: append S12-S15 ----------------
ANCHOR2 = "console.log('TOTAL_BAD='+BAD);\nif(BAD!==0)process.exit(1);"
if src.count(ANCHOR2) != 1:
    sys.exit('anchor2 not unique')
BLOCK2 = r"""
// ====================================================================
// E10 additions (K2028/K2029): census closed form (Proposition C),
// point-level valuation profile (Lemma K' all levels / Lemma V / Lemma E,
// Corollaries D2/P2), DEAD2 bound sharpening.
// S0-S11 above are e9 verbatim (plus the e9.log pin/parse in S0e);
// everything below only runs when e9's TOTAL_BAD = 0.
// ====================================================================

// ---------- S12: census closed form (Proposition C) ----------
console.log('=== S12: census closed form (Proposition C: #classes = prod_p S_p; flat unit marginals; sigma balance) ===');
let pcBranchOK=0,levelOK=0,levelTotal=0,structOK=0,structTotal=0;
let margOK=0,sigBalOK=0,typeOK=0;
const histCF={},dead2CF={};
let softCFTotal=0,dead2Grand=0,liveOld=0,liveNew=0;
for(const key of s8keys){
  const T=classTables[key];
  const B=T.B,D=T.D,NN=T.NN,defs=T.defs;
  const facN=factor(NN);
  if(!facN){bad('S12: NN unfactored '+key);continue;}
  const primes=[...facN.keys()].sort((a,b)=>a<b?-1:1);
  const twoDef=defs.find(d=>d.kind==='two')||null;
  const t=twoDef?twoDef.k:0;
  const S={},pred={};
  let structBad=0;
  for(const p of primes){
    const V=facN.get(p);
    const s=vP(D,p,V+2);
    const rs=[];
    const d=defs.find(x=>x.l===p)||null;
    if(d&&d.kind==='two'){
      // Theorem: pq odd, aL odd, D = aL*pq = (pq)^2 = 1 (mod 8); V2 = 1+2t.
      // Level counts: r(j) = 4 for j <= t-1, r(t) = 1; S_2 = 4t+1.
      if(mod(B.P,2n)!==1n){bad('S12: pq even at 2-unit '+key);structBad++;}
      if(vP(B.aL,2n,2)!==0){bad('S12: aL even at 2-unit '+key);structBad++;}
      if(mod(D,8n)!==1n){bad('S12: D != 1 mod 8 at 2-unit '+key);structBad++;}
      if(V!==1+2*t){bad('S12: V2 != 1+2t '+key);structBad++;}
      for(let j=0;2*j<=V;j++)rs.push(j<=t-1?4n:1n);
      structTotal+=t+1;
    } else if(d&&p===3n){
      // Theorem: e3 = v3(aL) = 2 exactly (all 95 branches), 3 !| pq,
      // D = 9P^2 (mod 3^{2k}); V3 = 2k+2; level counts 6 (j <= k-1),
      // 3 (j = k), 1 (j = k+1); S_3 = 6k+4.
      const e3=vP(B.aL,3n,12);
      if(e3!==2){bad('S12: e3 != 2 at 3-unit '+key+' e3='+e3);structBad++;}
      if(mod(B.P,3n)===0n){bad('S12: 3 | pq at 3-unit '+key);structBad++;}
      if(mod(D-9n*B.P*B.P,3n**BigInt(2*d.k))!==0n){bad('S12: D != 9P^2 mod 3^{2k} '+key);structBad++;}
      if(V!==2*d.k+2){bad('S12: V3 != 2k+2 '+key);structBad++;}
      for(let j=0;2*j<=V;j++)rs.push(j<=d.k-1?6n:(j===d.k?3n:1n));
      structTotal+=d.k+2;
    } else if(d){
      // Theorem: l !| pq, D = 9P^2 (mod l^{2k}) (from aL = 9pq +- 2C^2),
      // V = 2k; level counts 2 (j <= k-1), 1 (j = k); S_l = 2k+1.
      const k=d.k;
      if(mod(B.P,p)===0n){bad('S12: l | pq at odd unit '+key+' l='+p);structBad++;}
      if(mod(D-9n*B.P*B.P,p**BigInt(2*k))!==0n){bad('S12: D != 9P^2 mod l^{2k} '+key+' l='+p);structBad++;}
      if(V!==2*k){bad('S12: V != 2k at odd unit '+key+' l='+p);structBad++;}
      for(let j=0;2*j<=V;j++)rs.push(j<=k-1?2n:1n);
      structTotal+=k+1;
    } else if(p===2n){
      // C odd branch: p,q of opposite parity => pq even, so
      // s = v2(D) = v2(aL) + v2(pq) >= 1 + v2(aL) = V: every level has
      // m <= s, so the level counts are geometric 2^{floor(m/2)}.
      if(t!==0){bad('S12: core 2 with t>=1 '+key);structBad++;}
      if(mod(B.P,2n)!==0n){bad('S12: C odd but pq odd '+key);structBad++;}
      if(s<V){bad('S12: v2(D) < V at core 2 '+key+' s='+s+' V='+V);structBad++;}
      for(let j=0;2*j<=V;j++)rs.push(2n**BigInt(Math.floor((V-2*j)/2)));
      structTotal+=Math.floor(V/2)+1;
    } else {
      // Core prime of aL: p !| pq, p^V || aL exactly => v_p(D) = V;
      // level counts p^{floor((V-2j)/2)}; S_p = sum_{i=0}^{floor(V/2)} p^i.
      if(mod(B.P,p)===0n){bad('S12: core p | pq '+key+' p='+p);structBad++;}
      if(s!==V){bad('S12: v_p(D) != V at core '+key+' p='+p+' s='+s+' V='+V);structBad++;}
      if(vP(B.aL,p,V+2)!==V){bad('S12: v_p(aL) != V at core '+key+' p='+p);structBad++;}
      for(let j=0;2*j<=V;j++)rs.push(p**BigInt(Math.floor((V-2*j)/2)));
      structTotal+=Math.floor(V/2)+1;
    }
    for(let j=0;2*j<=V;j++){
      const m=V-2*j;
      const c=m<=0?1n:countPP(D,p,m);
      levelTotal++;
      if(rs[j]===c)levelOK++;
      else bad('S12: closed-form level count mismatch '+key+' p='+p+' j='+j+' pred='+rs[j]+' countPP='+c);
    }
    S[p]=rs.reduce((a,b)=>a+b,0n);
    pred[p]=rs;
  }
  if(structBad===0)structOK++;
  let prod=1n;for(const p of primes)prod*=S[p];
  if(prod===T.bound)pcBranchOK++;else bad('S12: product formula mismatch '+key+' prod='+prod+' bound='+T.bound);
  // per-unit marginals + sigma balance (single pass over classes)
  const margAct={},sigActP={},sigActM={};
  for(const c of T.list){
    for(const [p,a] of c.gfac){const kk=p+'|'+a;margAct[kk]=(margAct[kk]||0)+1;}
    for(let i=0;i<defs.length;i++){
      const sig=c.sigs[i];
      if(sig!=='+1'&&sig!=='-1')continue;
      const p=defs[i].l,j=c.gfac.get(p)||0;
      if(sig==='+1')sigActP[p+'|'+j]=(sigActP[p+'|'+j]||0)+1;
      else sigActM[p+'|'+j]=(sigActM[p+'|'+j]||0)+1;
    }
  }
  for(const p of primes){
    const V=facN.get(p),levels=Math.floor(V/2)+1;
    const others=primes.filter(x=>x!==p).reduce((a,x)=>a*S[x],1n);
    for(let j=0;j<levels;j++){
      const nPred=pred[p][j]*others;
      const act=margAct[p+'|'+j]||0;
      if(BigInt(act)===nPred)margOK++;
      else bad('S12: marginal mismatch '+key+' p='+p+' j='+j+' pred='+nPred+' act='+act);
      const d=defs.find(x=>x.l===p);
      if(!d)continue;
      const isDec=d.kind==='two'?j<=d.k-1:(p===3n?(j>=1&&j<=d.k-1):j<=d.k-1);
      if(!isDec)continue;
      const np=sigActP[p+'|'+j]||0,nm=sigActM[p+'|'+j]||0;
      if(np===nm&&BigInt(np)*2n===pred[p][j]*others)sigBalOK++;
      else bad('S12: sigma balance fail '+key+' p='+p+' j='+j+' +:'+np+' -:'+nm+' want '+(pred[p][j]*others/2n));
    }
  }
  // per-unit decided/neutral/DEAD profile + type closed forms
  const unitProf=defs.map(d=>{
    const V=facN.get(d.l),levels=Math.floor(V/2)+1;
    let decW=0n,neutralM=0n,dead0=0n;
    for(let j=0;j<levels;j++){
      const isDec=d.kind==='two'?j<=d.k-1:(d.l===3n?(j>=1&&j<=d.k-1):j<=d.k-1);
      const isDead=d.l===3n&&j===0;
      if(isDead)dead0=pred[d.l][j];
      else if(isDec)decW+=pred[d.l][j]/2n;
      else neutralM+=pred[d.l][j];
    }
    return {l:d.l,decW,neutralM,dead0,is3:d.l===3n};
  });
  const corePrimes=primes.filter(p=>!defs.some(d=>d.l===p));
  const Kother=corePrimes.reduce((a,p)=>a*S[p],1n);
  const u=unitProf.length;
  const three=unitProf.find(x=>x.is3)||null;
  let deadPred=0n;
  if(three)deadPred=three.dead0*primes.filter(p=>p!==3n).reduce((a,p)=>a*S[p],1n);
  let mixedPred=0n,p1Pred=0n,m1Pred=0n,p0Pred=0n;
  for(let mask=0;mask<(1<<u);mask++){
    let w=Kother,sz=0;
    for(let i=0;i<u;i++){if(mask&(1<<i)){w*=unitProf[i].decW;sz++;}else w*=unitProf[i].neutralM;}
    if(sz===0)p0Pred=w;
    else{p1Pred+=w;m1Pred+=w;mixedPred+=(BigInt(1<<sz)-2n)*w;}
  }
  const c=T.counts;
  if(deadPred===BigInt(c.DEAD))typeOK++;else bad('S12: DEAD closed form mismatch '+key+' pred='+deadPred+' act='+c.DEAD);
  if(mixedPred===BigInt(c.MIXED))typeOK++;else bad('S12: MIXED closed form mismatch '+key+' pred='+mixedPred+' act='+c.MIXED);
  if(p1Pred===BigInt(c['PURE+1']))typeOK++;else bad('S12: PURE+1 closed form mismatch '+key+' pred='+p1Pred+' act='+c['PURE+1']);
  if(m1Pred===BigInt(c['PURE-1']))typeOK++;else bad('S12: PURE-1 closed form mismatch '+key+' pred='+m1Pred+' act='+c['PURE-1']);
  if(p0Pred===BigInt(c.PURE0))typeOK++;else bad('S12: PURE0 closed form mismatch '+key+' pred='+p0Pred+' act='+c.PURE0);
  if(deadPred+mixedPred+p1Pred+m1Pred+p0Pred!==T.bound)bad('S12: type total mismatch '+key);
  if(c.OPEN!==0)bad('S12: OPEN nonzero '+key);
  // 2-unit aggregates: j2 histogram, soft (j2=t-1) total, DEAD2 (j2=t) total
  if(twoDef){
    const others=primes.filter(p=>p!==2n).reduce((a,p)=>a*S[p],1n);
    for(let j=0;j<=t;j++)histCF[j]=(histCF[j]||0)+Number(pred[2n][j]*others);
    softCFTotal+=Number(pred[2n][t-1]*others);
    dead2CF[key]=Number(pred[2n][t]*others);
    dead2Grand+=dead2CF[key];
  }
  liveOld+=Number(T.bound-BigInt(c.DEAD));
  liveNew+=Number(T.bound-BigInt(c.DEAD))-(dead2CF[key]||0);
}
const histKeys=Object.keys(histCF).map(Number).sort((a,b)=>a-b);
console.log('S12: closed-form j2 histogram over 2-unit branches: '+histKeys.map(j=>j+':'+histCF[j]).join(' '));
let histBad=0;
for(const j of histKeys){if(e9Hist[j]!==histCF[j]){histBad++;bad('S12: j2 histogram mismatch level '+j+' closedForm='+histCF[j]+' e9='+e9Hist[j]);}}
for(const k of Object.keys(e9Hist)){if(histCF[+k]===undefined){histBad++;bad('S12: histogram level missing in closed form: '+k);}}
if(softCFTotal!==e9Soft)bad('S12: soft (j2=t-1) closed-form total '+softCFTotal+' != e9 '+e9Soft);
if(histCF[0]!==softCFTotal)bad('S12: flatness identity level0='+histCF[0]+' vs soft total='+softCFTotal);
console.log('S12: product formula '+pcBranchOK+'/95; structure '+structOK+'/95 branches clean ('+structTotal+' checks); per-level predictions '+levelOK+'/'+levelTotal);
console.log('S12: marginal cells '+margOK+', sigma-balance decided cells '+sigBalOK+', type closed forms '+typeOK+'/475');
console.log('S12: j2 histogram reproduced ('+(histBad===0?'OK':'BAD')+'); level-0 total = soft class total = '+softCFTotal+' (flatness identity)');
console.log('S12: DEAD2 (j2=t) classes '+dead2Grand+'; live bound bound-DEAD '+liveOld+' -> '+liveNew);

// ---------- S13: point-level valuation profile ----------
console.log('=== S13: point-level valuation profile (Lemma Kprime / Lemma V / Lemma E / Corollaries D2,P2) ===');
let p2Pts=0,kpLock=0,dead2Pts=0,p2Exact=0,p2J0=0,p2J0Bad=0,hardPts13=0,softPts13=0,lj13=0,lj13Bad=0;
let vLock=0,eBlock=0,eCov=0,a3w=0;
const j0Hist={};
for(const cpt of allCheckPts){
  const key=cpt.sign+'('+cpt.p+','+cpt.q+')';
  const T=classTables[key];
  if(!T)continue;
  const B=T.B;
  const cl=classOfPoint(B,T.NN,T.D,cpt.w,cpt.r);
  const cls=T.map.get(cl.g+'|'+cl.z);
  if(!cls){bad('S13: class not in table '+key);continue;}
  const sp=cpt.r+3n*cpt.w,sm=cpt.r-3n*cpt.w;
  for(let i=0;i<T.defs.length;i++){
    const d=T.defs[i],sig=cls.sigs[i];
    if(d.kind==='two'){
      const t=d.k,j=cls.gfac.get(2n)||0;
      p2Pts++;
      if(j===t){dead2Pts++;bad('S13: Corollary D2 violated: realized point at j2=t '+key+' ('+cpt.w+','+cpt.r+') src='+cpt.src);continue;}
      if(j>t){bad('S13: j2 > t impossible '+key);continue;}
      if(j===t-1)softPts13++;else hardPts13++;
      const vw=vP(cpt.w,2n,t+2),vr=vP(cpt.r,2n,t+2);
      if(vw===j&&vr===j)kpLock++;
      else bad('S13: Lemma Kprime lock fail '+key+' j2='+j+' v2(w)='+vw+' v2(r)='+vr+' src='+cpt.src);
      if(sig!=='+1'&&sig!=='-1'){bad('S13: 2-unit undecided at j2<t '+key);continue;}
      const blocked=sig==='+1'?sp:sm,cov=sig==='+1'?sm:sp;
      if(j>=1){
        // Corollary P2 (j2>=1): w even => v2(w^2+1)=0, T1 total = 1+2t;
        // Lemma B depth cov >= 2t-j2; Kprime parity blocked >= j2+1;
        // the two bounds sum to the total, so both are tight:
        // (cov, blocked) = (2t-j2, j2+1) exactly.
        const vc=vP(cov,2n,2*t+2),vb=vP(blocked,2n,t+2);
        if(vc===2*t-j&&vb===j+1)p2Exact++;
        else bad('S13: Corollary P2 exact profile fail '+key+' j2='+j+' cov='+vc+'/'+(2*t-j)+' blocked='+vb+'/'+(j+1)+' src='+cpt.src);
      }else{
        // Corollary P2 (j2=0), uniform proof via the class contract mod 4:
        // aL*w = z*r (mod 2^{1+2t-j2}) (contract times g), aL = pq (mod 4),
        // z = sigma*3pq (mod 2^{2t-2j2}) with 2t >= 2, so after dividing out
        // 2^{j2}: w1 = sigma*3*r1' (mod 4); blocked side = 2^{j2}(r1' + 3w1)
        // = 2^{j2}*10*r1' (mod 2^{j2+2}) with r1' odd, so
        // v2(blocked) = j2+1 EXACTLY for every j2 in [0, t-1].
        // j2=0: blocked = 1, and w odd => v2(w^2+1)=1 => T1 total = 2t+2,
        // so covered = 2t+1 exactly.
        p2J0++;
        const vb=vP(blocked,2n,4),vc=vP(cov,2n,2*t+3);
        if(vb===1&&vc===2*t+1){
          j0Hist[1]=(j0Hist[1]||0)+1;
          if(j<=t-2){lj13++;if(vb>t-1){lj13Bad++;bad('S13: Lemma J violated at j2=0 '+key+' vb='+vb+' t='+t+' src='+cpt.src);}}
        }else{p2J0Bad++;bad('S13: Corollary P2 j2=0 exact profile fail '+key+' t='+t+' vb='+vb+' vc='+vc+' want 1/'+(2*t+1)+' src='+cpt.src);}
      }
    } else if(sig==='+1'||sig==='-1'){
      const j=cls.gfac.get(d.l)||0;
      const blocked=sig==='+1'?sp:sm,cov=sig==='+1'?sm:sp;
      if(d.l===3n){
        const vw=vP(cpt.w,3n,d.k+2);
        if(vw===j-1)a3w++;
        else bad('S13: v3(w) != j-1 at 3-unit '+key+' j='+j+' v3(w)='+vw+' src='+cpt.src);
      }else{
        const vw=vP(cpt.w,d.l,d.k+2),vr=vP(cpt.r,d.l,d.k+2);
        if(vw===j&&vr===j)vLock++;
        else bad('S13: Lemma V lock fail '+key+' l='+d.l+' j='+j+' v(w)='+vw+' v(r)='+vr+' src='+cpt.src);
        const vb=vP(blocked,d.l,j+1);
        if(vb===j)eBlock++;
        else bad('S13: Lemma E blocked exact fail '+key+' l='+d.l+' j='+j+' vb='+vb+' src='+cpt.src);
        const vp2=vP(cpt.w*cpt.w+1n,d.l,60);
        const vc=vP(cov,d.l,2*d.k-j+vp2+2);
        if(vc===2*d.k-j+vp2)eCov++;
        else bad('S13: Lemma E cov formula fail '+key+' l='+d.l+' j='+j+' vc='+vc+' want '+(2*d.k-j+vp2)+' src='+cpt.src);
      }
    }
  }
}
console.log('S13: 2-unit points '+p2Pts+': Kprime lock '+kpLock+'/'+p2Pts+', P2 exact j2>=1 '+p2Exact+', j2=0 profile ok '+(p2J0-p2J0Bad)+'/'+p2J0+', DEAD2 points '+dead2Pts);
console.log('S13: j2=0 blocked histogram '+Object.keys(j0Hist).sort().map(b=>b+':'+j0Hist[b]).join(' ')+'; Lemma J hard j2=0 instances '+lj13+' violations '+lj13Bad);
console.log('S13: odd units: Lemma V locks '+vLock+', Lemma E blocked exact '+eBlock+', cov formula '+eCov+', 3-unit v3(w)=j-1 '+a3w);
if(softPts13!==e9SoftPts)bad('S13: soft point count '+softPts13+' != e9 '+e9SoftPts);
if(hardPts13!==e9HardPts)bad('S13: hard 2-unit point count '+hardPts13+' != e9 '+e9HardPts);
console.log('S13: point counts vs e9.log: soft '+softPts13+'/'+e9SoftPts+', hard '+hardPts13+'/'+e9HardPts);

// ---------- S14: Corollary D2 bound sharpening ----------
console.log('=== S14: DEAD2 bound sharpening (j2=t classes are unrealizable) ===');
let deltaGrand=0;const deltaList=[],tightenList=[];
for(const key of s8keys){
  const T=classTables[key];
  const twoDef=T.defs.find(d=>d.kind==='two');
  if(!twoDef)continue;
  const t=twoDef.k;
  let del=0;
  for(const c of T.list){
    if(c.type!=='MIXED')continue;
    if((c.gfac.get(2n)||0)!==t)continue;
    if(!capHardOf(c.sigs,T.defs,c.gfac)){bad('S14: MIXED class at j2=t not cap-hard '+key+' g='+c.g);continue;}
    del++;
  }
  if(del>0){
    deltaGrand+=del;
    deltaList.push(key+'('+del+')');
    tightenList.push(key+' '+hardByBranch[key]+'->'+(hardByBranch[key]-del));
  }
}
const newGlobal=triHard-deltaGrand;
console.log('S14: MIXED classes at j2=t inside hardFpp (DEAD2, unrealizable): '+deltaGrand+' on '+deltaList.length+' branches');
if(deltaList.length)console.log('S14: per-branch Delta: '+deltaList.join(' '));
if(tightenList.length)console.log('S14: per-branch neither bounds: '+tightenList.join(' '));
console.log('S14: global neither-orbit bound: #neither <= '+newGlobal+' (sharpened from hardFpp '+triHard+'; window-confirmed realized '+sumRealPP+')');
if(newGlobal<sumRealPP)bad('S14: new bound below realized hard-neither');
if(triHard!==e9TriHard)bad('S14: triHard '+triHard+' != e9 '+e9TriHard);
{
  const key='pos(89,17)';
  const T=classTables[key];
  const t=T.defs.find(d=>d.kind==='two').k;
  let del=0;
  for(const c of T.list){if(c.type==='MIXED'&&(c.gfac.get(2n)||0)===t)del++;}
  if(del!==0)bad('S14: pos(89,17) Delta nonzero: '+del);
  else console.log('S14: pos(89,17) unchanged (sole odd unit 3^2 cannot be sigma-mixed alone): bound stays '+hardByBranch[key]);
}
console.log('S14: live-class bound (bound - DEAD): '+liveOld+' -> '+liveNew+' (subtracting DEAD2 j2=t classes)');

// ---------- S15: E10 summary ----------
console.log('=== S15: E10 summary ===');
console.log('inputs: e3 kit (7 files) + e4.log + e7.log + e8.log + e9.log, all sha256 PIN OK');
console.log('Proposition C (census closed form): #classes = prod_p S_p, S_2 = 4t+1, S_l = 2k+1, S_3 = 6k+4, S_core = geometric; product '+pcBranchOK+'/95, level predictions '+levelOK+'/'+levelTotal+', structure '+structOK+'/95');
console.log('flatness/sigma: unit marginals flat on decided levels, n(j,+1) = n(j,-1) = r/2 ('+sigBalOK+' cells); j2 histogram reproduced; level-0 total = soft total = '+softCFTotal);
console.log('type closed forms DEAD/MIXED/PURE: '+typeOK+'/475 verified');
console.log('valuation profile: Lemma Kprime lock '+kpLock+'/'+p2Pts+'; P2 exact j2>=1 '+p2Exact+'; j2=0 profile '+(p2J0-p2J0Bad)+'/'+p2J0+'; Lemma V '+vLock+'; Lemma E blocked '+eBlock+' cov '+eCov+'; 3-unit v3(w)=j-1 '+a3w);
console.log('Corollary D2 (j2=t unrealizable): '+dead2Grand+' classes, '+dead2Pts+' realized points (expect 0); neither-orbit bound '+triHard+' -> '+newGlobal+' (Delta '+deltaGrand+')');
console.log('E10_TOTAL_BAD='+BAD);
if(BAD!==0)process.exit(1);
"""
src = src.replace(ANCHOR2, ANCHOR2 + BLOCK2)

with open(DST, 'w') as f:
    f.write(src)
print('wrote ' + DST)
print('sha256 ' + hashlib.sha256(src.encode('utf-8')).hexdigest())
