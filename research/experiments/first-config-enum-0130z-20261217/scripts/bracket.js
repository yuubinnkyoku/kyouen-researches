// bracket.js q0 lo hi --json out : find exact first via monotone CONFIG property
const { execFileSync } = require('child_process');
const fs = require('fs');
const [q0, lo, hi0] = [Number(process.argv[2]), Number(process.argv[3]), Number(process.argv[4])];
const tmp='/tmp/huntcfg'; fs.mkdirSync(tmp,{recursive:true});
function run(s) {
  const f=`${tmp}/b${q0}-s${s}.json`;
  execFileSync(process.execPath, ['config_enum.js','--q0',String(q0),'--s',String(s),'--json',f],{stdio:['ignore','ignore','ignore']});
  return JSON.parse(fs.readFileSync(f,'utf8'));
}
let lo_ = lo, hi = hi0; // config at hi0 (from minSpanOver), none at lo
while (hi - lo_ > 1) { const mid=(lo_+hi)>>1; const jm=run(mid); if (jm.verdict==='CONFIG_FOUND') hi=mid; else lo_=mid; }
const jc=run(hi);
const row={q0, first:hi+1, configMSet:[...new Set(jc.configs.map(c=>c.M))].sort((a,b)=>a-b), noConfigAt:lo_, configAt:hi};
fs.writeFileSync(process.argv[6]||'/dev/null', JSON.stringify(row,null,1)+'\n');
console.log(JSON.stringify(row));
