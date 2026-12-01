'use strict';
const fs=require('fs');
const q=parseInt(process.argv[2]);
const keysFile=process.argv[3], orbFile=process.argv[4];
// published n_i (K1499) in rep order of orbit file
const pub = {4:[14,0,0,31,107,107,107,31,115,115,115],
             5:[165,0,0,150,615,615,150,454,454],
             7:[3955,0,0,1638,8869,8869,8869,1638,4058,4058,4058],
             8:[13794,0,0,4539,27411,27411,27411,27411,27411,27411,27411,4539,10699,10699,10699,10699,10699,10699,10699]}[q];
const reps=[];
for(const line of fs.readFileSync(orbFile,'utf8').trim().split('\n')){
  const m=line.match(/^REP (\d+),(\d+) SIZE (\d+)$/);
  if(m) reps.push({a:+m[1],b:+m[2],size:+m[3]});
}
// unique sets with class
const seen=new Map(); // hex -> class (min k)
for(const l of fs.readFileSync(keysFile,'utf8').trim().split('\n')){
  const sp=l.indexOf(' '); const k=+l.slice(0,sp), hex=l.slice(sp+1);
  const c=Math.min(k,q-k);
  if(!seen.has(hex)) seen.set(hex,c);
}
const sets=[...seen.entries()].map(([hex,c])=>{
  const m=new Uint32Array(Math.ceil(1)); // parse lazily
  return {hex,c};
});
const bit=(hex,p)=>{
  const w=(p/32)|0, off=p%32;
  return (parseInt(hex.substr(w*8,8),16)>>>off)&1;
};
// n_i per class
const ncls = reps.map(()=>({}));
for(const {hex,c} of sets){
  for(let i=0;i<reps.length;i++){
    if(bit(hex,reps[i].a)&&bit(hex,reps[i].b)) ncls[i][c]=(ncls[i][c]||0)+1;
  }
}
const K=q*q+q-1;
const b={}; // class -> count
for(const {hex,c} of sets) b[c]=(b[c]||0)+1;
let ok1=0,bad1=0,ok2=0,bad2=0;
for(let i=0;i<reps.length;i++){
  const tot=Object.values(ncls[i]).reduce((s,v)=>s+v,0);
  if(tot===pub[i]) ok1++; else {bad1++; console.log('n_i MISMATCH rep '+reps[i].a+','+reps[i].b+' got '+tot+' pub '+pub[i]);}
}
// identity per class: sum_i |O_i| n_i^(c) = b_c * C(K-1,2)
const cnk=(n,r)=>{let x=1;for(let i=0;i<r;i++)x=x*(n-i)/(i+1);return Math.round(x);};
const classes=Object.keys(b).map(Number).sort((a,b2)=>a-b2);
for(const c of classes){
  let sum=0;
  for(let i=0;i<reps.length;i++) sum+=reps[i].size*(ncls[i][c]||0);
  const rhs=b[c]*cnk(K-1,2);
  if(sum===rhs) ok2++; else {bad2++; console.log('class identity MISMATCH c='+c+' sum='+sum+' rhs='+rhs);}
  console.log('q='+q+' class k='+c+' (pairs with q-k='+ (q-c) +') b='+b[c]+' sum|O_i|n_i^c='+sum+' b*C(K-1,2)='+rhs);
  const per=reps.map((r,i)=>r.a+','+r.b+':'+(ncls[i][c]||0)).join(' ');
  console.log('   n_i^(c): '+per);
}
console.log('q='+q+' sets='+sets.length+' n_i_reconstruct '+(bad1===0?'ALL_OK('+ok1+')':'FAILED('+bad1+')')+' class_identity '+(bad2===0?'ALL_OK('+ok2+')':'FAILED('+bad2+')'));
