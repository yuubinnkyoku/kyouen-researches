'use strict';
const FAMILIES = [[1,3,3,1],[35,51,63,73],[1331,1935,2391,2773],[50543,73479,90795,105301],[445465,715719,908883,1067653],[98119,1096275,1547259,1893727]];
const TPL=[{name:'local',W:FAMILIES[0]}];
for(let i=1;i<FAMILIES.length;i++){const W=FAMILIES[i];TPL.push({name:'f'+i+'T',W});TPL.push({name:'f'+i+'M',W:[W[3],W[2],W[1],W[0]]});}
const NT=TPL.length;
for(let a=0;a<NT;a++)for(let b=0;b<NT;b++){
  const m=new Map();const Wa=TPL[a].W,Wb=TPL[b].W;
  for(let r=0;r<4;r++)for(const d2 of[Wa[r]+Wb[r],Wa[r]-Wb[r],-(Wa[r]+Wb[r]),-(Wa[r]-Wb[r])]){if(a===b&&d2===0)continue;m.set(d2,(m.get(d2)||0)+1);}
  const w2=[...m.entries()].filter(([d,w])=>w===2).map(([d])=>d);
  const wmax=Math.max(0,...m.values());
  console.log(TPL[a].name+' x '+TPL[b].name+': maxw='+wmax+' w2offsets='+JSON.stringify(w2));
}
