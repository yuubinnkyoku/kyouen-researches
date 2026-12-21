#!/bin/bash
# make_worklists.sh : build band3-rem (5e9<e<=1e10, minus 1230z published 67) and
# tier4x-rem (4e10<e<=1e11, minus 1445z published 12) from plan65.jsonl, then 2-lane
# parity split (band3 first, then tier4x, e-ascending within each band).
# requires plan65.jsonl, band3-records-published.jsonl, tier4x-records-published.jsonl in cwd
node -e '
const fs=require("fs");
const plan=fs.readFileSync("plan65.jsonl","utf8").trim().split("\n").map(JSON.parse);
const b3done=new Set(fs.readFileSync("band3-records-published.jsonl","utf8").trim().split("\n").map(l=>JSON.parse(l).rep));
const t4xdone=new Set(fs.readFileSync("tier4x-records-published.jsonl","utf8").trim().split("\n").map(l=>JSON.parse(l).rep));
const inB3=e=>e>5000000000n&&e<=10000000000n, inT4x=e=>e>40000000000n&&e<=100000000000n;
const b3=[],t4x=[];
for(const p of plan){const e=BigInt(p.e);
 if(inB3(e)&&!b3done.has(p.rep))b3.push(p);
 if(inT4x(e)&&!t4xdone.has(p.rep))t4x.push(p);}
const A=[],B=[];let i=0;
for(const p of [...b3,...t4x]){(i%2===0?A:B).push(p.rep);i++;}
fs.writeFileSync("laneA.reps",A.join("\n")+"\n");
fs.writeFileSync("laneB.reps",B.join("\n")+"\n");
fs.writeFileSync("band3-rem.reps",b3.map(p=>p.rep).join("\n")+"\n");
fs.writeFileSync("tier4x-rem.reps",t4x.map(p=>p.rep).join("\n")+"\n");
console.log(JSON.stringify({b3rem:b3.length,t4xrem:t4x.length,laneA:A.length,laneB:B.length}));
'
