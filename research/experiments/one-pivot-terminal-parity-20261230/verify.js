'use strict';
const gate=require('./gate.js');
const assert=(c,msg='assertion')=>{if(!c)throw Error(msg)};
const bits=x=>{const a=[];for(;x;x&=x-1)a.push(x&-x);return a};
const wt=x=>{let n=0;for(;x;x&=x-1)n++;return n};
const parity=x=>wt(x)&1;
function prepare(n,edges){const all=(1<<n)-1;const es=[...new Set(edges)].sort((a,b)=>wt(a)-wt(b)||a-b).filter((e,i,a)=>!a.slice(0,i).some(f=>(f&e)===f));const inc=bits(all).map(v=>es.filter(e=>e&v));
 const choices=s=>bits(all^s).filter(v=>!inc[31-Math.clz32(v)].some(e=>(e&(s|v))===e));const d=new Map();
 function sg(s){if(d.has(s))return d.get(s);const m=choices(s),seen=new Set(m.map(v=>sg(s|v)));let g=0;while(seen.has(g))g++;d.set(s,g);return g}sg(0);return {all,es,inc,choices,d};}
function outcome(s,z,b,moves,next){let v=b^parity(s);if(!z||(s&z)||!moves.includes(z))return v^Number(!!(s&z));if(!v)return 1;return Number(moves.some(a=>a!==z&&!next(s|a).includes(z)))}
function basis(rows){const B=new Map();const reduce=([v,b])=>{for(let i=30;i>=0;i--)if(v&(1<<i)){let r=B.get(i);if(r){v^=r[0];b^=r[1]}}return [v,b]};for(let r of rows){let [v,b]=reduce(r);if(v){B.set(31-Math.clz32(v),[v,b])}else assert(!b,'inconsistent maximality equations')}return reduce}
function classify(g){const {d,choices,all,es,inc}=g;const term=[...d.keys()].filter(s=>!choices(s).length);
 const oracle=(z)=>{const b=parity(term[0])^Number(!!(term[0]&z));return term.every(s=>(parity(s)^Number(!!(s&z)))===b)?b:null};
 const vertices=bits(all), ix=v=>31-Math.clz32(v);const rows=vertices.filter(v=>!inc[ix(v)].length).map(v=>[v,1]);
 // Each admitted edge e has at most one missing element at every maximal face.
 for(const e of es){let ok=true;const a=bits(e);for(let i=0;i<a.length;i++)for(let j=0;j<i;j++){let u=a[i],v=a[j];if(!inc[ix(u)].every(f=>f&v)&&!inc[ix(v)].every(f=>f&u))ok=false}if(ok)rows.push([e,(wt(e)-1)&1])}
 const reduce=basis(rows);const info={states:d.size,terminal:term.length,oracle:'none',local:'none',oracle_marks:0,local_marks:0,checked_predictions:0};
 for(const z of [0,...vertices]){const b=oracle(z),[remainder,lb]=reduce([all^z,0]);if(!remainder){assert(b===lb,'false local certificate');if(!z)info.local='constant';else {info.local_marks++;if(info.local==='none')info.local='one'}}
 if(b===null)continue;if(!z)info.oracle='constant';else{info.oracle_marks++;if(info.oracle==='none')info.oracle='one'}
 for(let [s,g0] of d){assert(outcome(s,z,b,choices(s),choices)===Number(g0!==0),'prediction');info.checked_predictions++}}
 const ed=es.map(e=>bits(e).map(v=>31-Math.clz32(v)));const cert=gate.recognize(vertices.length,ed);assert((cert!==null)===(info.local!=='none'),'stand-alone gate coverage');if(cert){const ans=gate.check(vertices.length,ed,cert);assert(ans.win===(d.get(0)!==0),'stand-alone outcome');if(ans.move!==undefined)assert(d.get(1<<ans.move)===0,'bad witness move');let rejected=false;try{gate.check(vertices.length,ed,{...cert,b:cert.b^1})}catch{rejected=true}assert(rejected,'invalid proof accepted')}return info}
function summarize(a){const out={cases:a.length,states:0,oracle:{constant:0,one:0,none:0},local:{constant:0,one:0,none:0},checked_predictions:0,local_one_mixed_terminals:0};
 for(let x of a){if(x.local==='one'&&x.oracle==='one')out.local_one_mixed_terminals++;out.states+=x.states;out.oracle[x.oracle]++;out.local[x.local]++;out.checked_predictions+=x.checked_predictions}return out}
function fixture(t){const [count,...lines]=t.trim().split(/\r?\n/);assert(lines.length===+count);const roots=[],children=[];for(let line of lines){let [_g,n,q,...es]=line.trim().split(/\s+/).map(Number);assert(es.length===q);let g=prepare(n,es);roots.push(classify(g));for(const a of g.choices(0)){const avail=g.choices(a), next=es.map(e=>e&~a).filter(e=>(e&~avail.reduce((x,y)=>x|y,0))===0).map(e=>avail.reduce((p,v,i)=>p|((e&v)?1<<i:0),0));children.push(classify(prepare(avail.length,next)))}}
 return {roots:summarize(roots),children:summarize(children)}}
function tiny(){let cnt=[];let n=4,all=(1<<n)-1,es=[];for(let e=1;e<=all;e++)if(wt(e)>=2)es.push(e);
 // Every clutter on 4 named vertices of minimum rank >= 2, including empty.
 for(let i=0;i<(1<<es.length);i++){let h=es.filter((_e,j)=>i&(1<<j));if(h.some(e=>h.some(f=>e!==f&&(e&f)===f)))continue;cnt.push(classify(prepare(4,h)))}return summarize(cnt)}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function lift(p){if(!p)return null;const [x,y]=p.map(BigInt);return [x,y,x*x+y*y]}
function zero4(a,b,c,d){if(!d){const [x,y]=a,[u,v]=b,[w,t]=c;return (u-x)*(t-y)===(v-y)*(w-x)}
 const [r,s,t]=d, [x,y,z]=a.map((v,i)=>v-[r,s,t][i]),[u,v,w]=b.map((q,i)=>q-[r,s,t][i]),[h,j,k]=c.map((q,i)=>q-[r,s,t][i]);return x*(v*k-w*j)-y*(u*k-w*h)+z*(u*j-v*h)===0n}
function tangent(n=9){const src=[];for(let y=1;y<=2;y++)for(let x=0;x<n;x++)src.push([x,y]);src.push(null);
 const D=src.filter(Boolean).reduce((d,[x,y])=>{let q=BigInt(x*x+y*y);return d/gcd(d,q)*q},1n);
 const source=src.map(lift),board=src.map(p=>{if(!p)return [0n,0n,0n];let [x,y]=p.map(BigInt),q=x*x+y*y;return lift([x*D/q,y*D/q])});
 const es=[];let mixed=0;for(let d=3;d<src.length;d++)for(let c=2;c<d;c++)for(let b=1;b<c;b++)for(let a=0;a<b;a++){let ids=[a,b,c,d];const det=zero4(...ids.map(i=>board[i]));assert(det===zero4(...ids.map(i=>source[i])),'inversion');if(det){es.push(ids.reduce((v,i)=>v|(1<<i),0));if(a<n&&c>=n&&d<2*n&&b<n)mixed++}}
 const g=prepare(src.length,es),mark=1<<(2*n),terms={},windows={live_no_z_even:0,live_no_z_odd_has_kill:0,live_no_z_odd_no_kill:0,already_chosen:0,already_illegal:0};let exact=0;
 for(let [s,nim] of g.d){let moves=g.choices(s);if(!moves.length){let k=wt(s);terms[k]=(terms[k]||0)+1}
 let q=parity(s),kind=(s&mark)?'already_chosen':!moves.includes(mark)?'already_illegal':!q?'live_no_z_even':moves.some(v=>v!==mark&&!g.choices(s|v).includes(mark))?'live_no_z_odd_has_kill':'live_no_z_odd_no_kill';windows[kind]++;
 const ans=outcome(s,mark,0,moves,g.choices);assert(ans===Number(nim!==0));exact++}
 return {n_per_carrier:n,scale:String(D),source:'inverse of y=1,2 plus origin',mixed_quads:mixed,quads:es.length,terminal_counts:terms,states:exact,cases:windows,root_sg:g.d.get(0),winning_openings:g.choices(0).filter(v=>g.d.get(v)===0).length}}
const choose=(n,k)=>k===2?n*(n-1)/2:k===3?n*(n-1)*(n-2)/6:NaN;
const minimum=m=>{const t=m-1;return 3+2*choose(3*t,2)+2*(choose(3*t,3)-t)};
function three(){const m=3,n=minimum(3),P=[];for(let y=1;y<=m;y++)for(let x=0;x<n;x++)P.push([x,y,x*x+y*y]);P.push(null);
 const Q=(a,b,c,d)=>{if(!d)return (b[0]-a[0])*(c[1]-a[1])===(b[1]-a[1])*(c[0]-a[0]);const [x,y,z]=a.map((v,i)=>v-d[i]),[u,v,w]=b.map((v,i)=>v-d[i]),[h,j,k]=c.map((v,i)=>v-d[i]);return x*(v*k-w*j)-y*(u*k-w*h)+z*(u*j-v*h)===0};
 const safe=(s,x)=>{for(let i=0;i<s.length;i++)for(let j=0;j<i;j++)for(let k=0;k<j;k++){let ids=[s[i],s[j],s[k],x].sort((u,v)=>u-v);if(Q(...ids.map(v=>P[v])))return false}return true};
 let rng=37;const rand=()=>((rng=Math.imul(rng,1664525)+1013904223>>>0)/4294967296);
 let sizes={};for(let k=0;k<60;k++){let order=P.map((_,i)=>i);for(let j=order.length-1;j>0;j--){let i=Math.floor(rand()*(j+1));[order[i],order[j]]=[order[j],order[i]]}if(k%3===0)order=[3*n,...order.filter(v=>v!==3*n)];let s=[];for(let x of order)if(safe(s,x))s.push(x);assert(s.length===(s.includes(3*n)?7:9));sizes[s.length]=(sizes[s.length]||0)+1}
 return {n,seed:37,sampled_terminal_sizes:sizes,root_sg_by_theorem:1}}
function random(){let s=41;const rng=()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296;const a=[];for(let i=0;i<600;i++){let n=5+i%4,es=[];for(let j=1;j<1<<n;j++){let w=wt(j);if(w>=2&&w<=4&&rng()<[0,0,0.085,0.13,0.08][w])es.push(j)}a.push(classify(prepare(n,es)))}return summarize(a)}
function main(a,b){return {schema:1,small:tiny(),random600:random(),fixed27:fixture(a),holdout36:fixture(b),tangent:tangent(),triple_junction:three()}}

const fs=require('node:fs'),path=require('node:path');
const read=f=>fs.readFileSync(path.join(__dirname,f+'.txt'),'utf8');
process.stdout.write(JSON.stringify(main(read('fixed27'),read('holdout36')),null,2)+'\n');
