// Map all 60 probe configs to the 20 canonical settings; cross-check with reduced_six.json verdict.
'use strict';
const fs = require('fs');
// reference: published probe verdict (sibling experiment in-repo)
const refPath = process.argv[2] || '../../four-row-tangent-seven-point-universal-20261205/output/reduced_six.json';
const raw = JSON.parse(fs.readFileSync(refPath,'utf8'));

function canonKey(j){
  const key = a => a.slice().sort((x,y)=>x-y).join(',');
  const k1 = key(j), k2 = key(j.map(x=>-x));
  return k1 < k2 ? k1 : k2;
}
const CERTS = new Map([['-1,1,2',8],['-1,1,3',8],['-1,1,4',8],['-1,2,3',9],['-1,2,4',16],
  ['-1,3,4',9],['-2,-1,2',16],['-2,-1,3',7],['-2,1,3',8],['-2,2,3',9],
  ['-3,-2,-1',8],['-4,-2,-1',7],['-4,-3,-1',8],['-4,-3,-2',9],['-5,-3,-1',8],
  ['-5,-3,-2',8],['-5,-4,-2',16],['-5,-4,-3',8]]);

const perSetting = new Map();
let aliveCfgs=0, l1l2Cfgs=0, searchDeadCfgs=0;
for(const c of raw.configs){
  const key = canonKey(c.j);
  if(!perSetting.has(key)) perSetting.set(key, {configs:[], l1l2:0, searchDead:0, alive:0});
  const s = perSetting.get(key);
  s.configs.push(`${c.k}|${c.rows.join('/')}`);
  if(c.provenDead){ s.l1l2++; l1l2Cfgs++; }
  else if(c.deadBySearch){ s.searchDead++; searchDeadCfgs++; }
  else { s.alive++; aliveCfgs++; }
}
const rows=[];
let inconsistent=[];
for(const [key,s] of perSetting){
  const cert = CERTS.has(key) ? ('mod'+CERTS.get(key)) : (key==='-5,-2,-1' ? 'Pell-intersection(H=10 only, u1<=1e40)' : (key==='-5,-4,-1' ? 'factorization (u1-v)(u1+v)=3' : 'NONE'));
  rows.push({setting:key, cert, nConfigs:s.configs.length, l1l2:s.l1l2, searchDead:s.searchDead, alive:s.alive, configs:s.configs});
  // consistency: settings with a cert must have 0 alive configs
  if(CERTS.has(key) && s.alive>0) inconsistent.push(key);
  if(key==='-5,-4,-1' && s.alive>0) inconsistent.push(key);
  if(key==='-5,-2,-1' && s.alive!==2) inconsistent.push(key+' alive!=2');
}
rows.sort((a,b)=>a.setting.localeCompare(b.setting));
console.log(JSON.stringify({totalConfigs: raw.configs.length, l1l2Cfgs, searchDeadCfgs, aliveCfgs,
  nSettings: perSetting.size, inconsistent, rows}, null, 1));