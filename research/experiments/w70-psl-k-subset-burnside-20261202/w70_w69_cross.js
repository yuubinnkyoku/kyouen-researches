'use strict';
// w70_w69_cross.js — machine cross-check of the w70 PSL closed form (and G_split)
// against the published w69 PSL census values, parsed from w69 output files.
const w69 = {"2":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":1,"bfsPSL":1,"split":0}],"3":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":4,"burnsidePSL":1,"bfsPSL":1,"split":0}],"5":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":2,"bfsPSL":2,"split":1},{"k":4,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":5,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":6,"burnsidePSL":1,"bfsPSL":1,"split":0}],"7":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":4,"burnsidePSL":3,"bfsPSL":3,"split":1},{"k":5,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":6,"burnsidePSL":1,"bfsPSL":1,"split":0}],"8":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":4,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":5,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":6,"burnsidePSL":1,"bfsPSL":1,"split":0}],"9":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":2,"bfsPSL":2,"split":1},{"k":4,"burnsidePSL":3,"bfsPSL":3,"split":1},{"k":5,"burnsidePSL":4,"bfsPSL":4,"split":2},{"k":6,"burnsidePSL":3,"bfsPSL":3,"split":1}],"11":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":4,"burnsidePSL":2,"bfsPSL":2,"split":0},{"k":5,"burnsidePSL":2,"bfsPSL":2,"split":0},{"k":6,"burnsidePSL":6,"bfsPSL":6,"split":2}],"13":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":2,"bfsPSL":2,"split":1},{"k":4,"burnsidePSL":4,"bfsPSL":4,"split":1},{"k":5,"burnsidePSL":5,"bfsPSL":5,"split":2},{"k":6,"burnsidePSL":7,"bfsPSL":7,"split":2}],"16":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":4,"burnsidePSL":3,"bfsPSL":3,"split":0},{"k":5,"burnsidePSL":4,"bfsPSL":4,"split":0},{"k":6,"burnsidePSL":8,"bfsPSL":8,"split":0}],"17":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":2,"bfsPSL":2,"split":1},{"k":4,"burnsidePSL":4,"bfsPSL":4,"split":1},{"k":5,"burnsidePSL":8,"bfsPSL":8,"split":4},{"k":6,"burnsidePSL":15,"bfsPSL":15,"split":5}],"19":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":4,"burnsidePSL":5,"bfsPSL":5,"split":1},{"k":5,"burnsidePSL":6,"bfsPSL":6,"split":1},{"k":6,"burnsidePSL":19,"bfsPSL":19,"split":6}],"23":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":4,"burnsidePSL":5,"bfsPSL":5,"split":1},{"k":5,"burnsidePSL":7,"bfsPSL":7,"split":1},{"k":6,"burnsidePSL":34,"bfsPSL":34,"split":12}],"25":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":2,"bfsPSL":2,"split":1},{"k":4,"burnsidePSL":7,"bfsPSL":7,"split":2},{"k":5,"burnsidePSL":16,"bfsPSL":16,"split":8},{"k":6,"burnsidePSL":45,"bfsPSL":45,"split":17}],"27":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":4,"burnsidePSL":6,"bfsPSL":6,"split":1},{"k":5,"burnsidePSL":10,"bfsPSL":10,"split":2},{"k":6,"burnsidePSL":54,"bfsPSL":54,"split":20}],"29":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":2,"bfsPSL":2,"split":1},{"k":4,"burnsidePSL":6,"bfsPSL":6,"split":1},{"k":5,"burnsidePSL":19,"bfsPSL":19,"split":9},{"k":6,"burnsidePSL":68,"bfsPSL":68,"split":26}],"31":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":4,"burnsidePSL":8,"bfsPSL":8,"split":2},{"k":5,"burnsidePSL":15,"bfsPSL":15,"split":4},{"k":6,"burnsidePSL":83,"bfsPSL":83,"split":32}],"32":[{"k":2,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":3,"burnsidePSL":1,"bfsPSL":1,"split":0},{"k":4,"burnsidePSL":5,"bfsPSL":5,"split":0},{"k":5,"burnsidePSL":11,"bfsPSL":11,"split":0},{"k":6,"burnsidePSL":53,"bfsPSL":53,"split":0}]};
// load closed forms from w70.js
const path=require('path');
const src=require('fs').readFileSync(__dirname+'/w70.js','utf8');
const cut=src.indexOf('// ---------- main ----------');
const lib=src.slice(0,cut);
eval(lib+`
;globalThis.NkPSLx=NkPSL; globalThis.NkPGLx=NkPGL; globalThis.GsplitCFx=GsplitCF;
`);
const NkPSL=globalThis.NkPSLx, GsplitCF=globalThis.GsplitCFx;
let n=0, bad=0;
const lines=[];
for(const qs of Object.keys(w69)){
  const q=+qs; let p=2; { let x=q, f=2; while(f*f<=x){ if(x%f===0){ p=f; break; } f++; } if(f*f>x) p=(x===1?2:x); }
  for(const row of w69[qs]){
    if(row.k===0) continue;
    const cf=NkPSL(q,p,row.k); const gs=GsplitCF(q,p,row.k);
    const ok = (cf===BigInt(row.burnsidePSL)) && (cf===BigInt(row.bfsPSL)) && (gs===BigInt(row.split));
    n++; if(!ok){ bad++; lines.push(`q=${q} k=${row.k} w69=${row.burnsidePSL}/${row.bfsPSL}/${row.split} w70cf=${cf} gsplit=${gs} MISMATCH`); }
    else lines.push(`q=${q} k=${row.k} w69=${row.burnsidePSL} w70cf=${cf} gsplit=${gs} OK`);
  }
}
console.log(lines.join('\n'));
console.log(`total=${n} mismatch=${bad} ${bad===0?'ALL MATCH':'!!FAIL!!'}`);

