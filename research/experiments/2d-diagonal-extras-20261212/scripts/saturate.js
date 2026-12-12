'use strict';
// saturate.js — count single-point extension positions for published witnesses.
// compat=0 means the witness is saturated (locally maximal): no single point
// can be added. Usage: node saturate.js
const { forbidden4, forbidden4_rat } = require('./ablib.js');
const W = {
  7:  [0,1,5,8,9,19,20,24,26,28,38,39,41,42],
  8:  [0,1,5,9,10,21,22,23,27,29,32,43,44,48,60],
  9:  [0,1,5,10,11,24,25,30,32,36,48,49,53,54,67,75],
  10: [0,1,5,11,12,27,33,35,40,53,54,58,60,69,74,76,83],
  11: [0,1,5,12,13,29,36,38,44,58,59,63,66,75,81,83,87,91],
  12: [0,1,5,13,14,31,35,39,41,48,63,64,68,72,81,88,90,94,99],
  13: [0,1,5,14,15,37,38,42,44,52,68,69,73,78,87,95,97,101,107,136],
  14: [0,1,5,15,16,39,40,45,47,56,73,74,78,84,93,97,102,104,108,115,146],
  15: [0,1,5,16,17,41,42,48,50,60,78,79,83,90,99,103,109,111,115,123,156,164],
  16: [0,1,5,17,18,43,44,47,51,53,64,83,84,88,96,105,109,116,118,122,131,166,174],
  17: [0,1,5,18,19,45,46,49,54,56,68,88,89,93,102,111,115,123,125,129,139,176,184,218],
};
for (const a of Object.keys(W).map(Number).sort((x,y)=>x-y)) {
  const pts = W[a].map(i => [Math.floor(i/a), i%a, 0]);
  const set = new Set(pts.map(p => p[0]*1000+p[1]));
  let compat = 0;
  for (let x = 0; x < a; x++) for (let y = 0; y < a; y++) {
    if (set.has(x*1000+y)) continue;
    const e = [x, y, 0];
    let ok = true;
    for (let i = 0; i < pts.length && ok; i++)
      for (let j = i+1; j < pts.length && ok; j++)
        for (let k = j+1; k < pts.length && ok; k++)
          if (forbidden4(pts[i], pts[j], pts[k], e) || forbidden4_rat(pts[i], pts[j], pts[k], e)) ok = false;
    if (ok) compat++;
  }
  console.log(`(${a},${a}) T=${pts.length} compatible-single-extensions=${compat}${compat===0?' SATURATED':''}`);
}
