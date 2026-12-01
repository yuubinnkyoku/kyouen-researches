'use strict';
// Closed-form check: b_class and X(q) vs enumeration (q=2..8) and published values (incl. q=9)
const C=(n,r)=>{if(r<0||r>n)return 0;let x=1;for(let i=0;i<r;i++)x=x*(n-i)/(i+1);return Math.round(x);};
const rows=[];
// published / enumerated data (this session, fam_q*/keys0k.txt dedupe):
const enumX={2:2,3:99,4:1444,5:9425,7:175175,8:612872};
const pubX9=1977669;
const with0k={}; // from keys0k per-k counts, filled from files
const fs=require('fs');
for(const q of [2,3,4,5,7,8]){
  const cnt={};
  for(const l of fs.readFileSync('fam_q'+q+'/keys0k.txt','utf8').trim().split('\n')){
    const k=+l.slice(0,l.indexOf(' ')); cnt[k]=(cnt[k]||0)+1;
  }
  with0k[q]=cnt;
}
for(const q of [2,3,4,5,7,8]){
  // formula with0_k = (q^2+q) C(q,k) (q^2+q-1)
  let ok=true;
  for(let k=1;k<=q-1;k++){
    const f=(q*q+q)*C(q,k)*(q*q+q-1);
    if(f!==with0k[q][k]){ok=false;rows.push('q='+q+' with0_k MISMATCH k='+k+' enum='+with0k[q][k]+' formula='+f);}
  }
  rows.push('q='+q+' with0_k formula vs enumeration: '+(ok?'ALL_OK':'FAIL')+'  per-k enum='+JSON.stringify(with0k[q]));
}
// class counts b: formula vs enumeration
const enumB={3:{1:99},4:{1:304,2:1140},5:{1:725,2:8700},7:{1:2695,2:64680,3:107800},8:{1:4544,2:143136,3:286272,4:178920}};
for(const q of [3,4,5,7,8]){
  for(let k=1;k<=Math.floor(q/2);k++){
    let b;
    if(k===1) b=q*q*(q*q+q-1);
    else if(2*k===q) b=(q*q+q)*(q*q+q-1)*C(q,k)/2;
    else b=(q*q+q)*(q*q+q-1)*C(q,k);
    const e=enumB[q][k];
    rows.push('q='+q+' class{'+k+','+(q-k)+'} formula='+b+' enum='+e+' '+(b===e?'OK':'MISMATCH'));
  }
}
// X(q) closed form
for(const q of [3,4,5,7,8,9]){
  const X=Math.round((q*q+q)*(q*q+q-1)*(Math.pow(2,q-1)-1-q+q/(q+1)));
  const e=(q===9)?pubX9:enumX[q];
  rows.push('q='+q+' X formula='+X+' '+(q===9?'published':'enumerated')+'='+e+' '+(X===e?'OK':'MISMATCH'));
}
// q=9 class sums vs published K1503 derived values
const pub9={'1':7209,'2':288360,'3':672840,'4':1009260};
for(const [k,p] of Object.entries(pub9)){
  const kk=+k; let b;
  if(kk===1) b=81*89; else b=90*89*C(9,kk);
  rows.push('q=9 class{'+kk+','+(9-kk)+'} formula='+b+' published='+p+' '+(b===p?'OK':'MISMATCH'));
}
// q=2 degenerate
rows.push('q=2: X=2 (degenerate, excluded from closed form: formula gives 10; q=2 has mu=30 per set)');
console.log(rows.join('\n'));
