// band_stats.js -- per-band eligibility / local-kill / verdict census for A in (1000,2000].
'use strict';
function gcd(a,b){while(b){const t=a%b;a=b;b=t;}return a;}
const PHI3 = Math.sqrt(9+4*Math.sqrt(5));
function slopeCase(A,B){ if(gcd(A,B)!==1) return 0; if(!(3*B<A)) return 0; if(!(B*PHI3<A)) return 0; if(A%27===0) return 2; if(B%9===0) return 3; return 0; }
const fs = require('fs');
const bands = [[1001,1200],[1201,1400],[1401,1600],[1601,1800],[1801,2000]];
const fileOf = b => `sweep_ext_${b[0]}_${b[1]}.jsonl`;
const out = [];
for (const b of bands) {
  const rows = fs.readFileSync(fileOf(b),'utf8').trim().split('\n').map(JSON.parse);
  const verdict = new Map(rows.map(r=>[`${r.A},${r.B},${r.case}`, r.verdict]));
  let elig=0, killed=0; const vc = {};
  for(let A=b[0];A<=b[1];A++) for(let B=1;B<A;B++){
    const c=slopeCase(A,B); if(!c) continue;
    elig++;
    const v = verdict.get(`${A},${B},${c}`);
    if(!v){ killed++; continue; }
    vc[v]=(vc[v]||0)+1;
  }
  out.push({band:`[${b[0]},${b[1]}]`, eligible:elig, local_killed:killed, verdicts:vc, scanned:rows.length});
}
console.log(JSON.stringify(out,null,1));
