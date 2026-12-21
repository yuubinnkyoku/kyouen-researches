let s = require('fs').readFileSync('w99.js','utf8');
s = s.slice(s.indexOf('\n')+1).split("const mode = process.argv[2];")[0];
new Function(s + '; globalThis.X={splitD,nsDK,lcmArr,coprimeClasses,patternN,patternG,analyze,flipN,flipG,npglClasses,gsplitClasses,carmichael};')();
const X = globalThis.X;
console.log('k | lam(L),lam(2L) | f1 raw N/G | f3 raw N/G | f3 merged N/G');
for (let k = 29; k <= 35; k++) {
  const sD = X.splitD(k), nD = X.nsDK(k), L = X.lcmArr([...new Set([...sD,...nD])]);
  const a1n = X.analyze(X.npglClasses(k,1).classes, L, p=>X.flipN(k,sD,nD,p));
  const a3n = X.analyze(X.npglClasses(k,3).classes, L, p=>X.flipN(k,sD,nD,p));
  const a1g = X.analyze(X.gsplitClasses(k,1).classes, 2*L, p=>X.flipG(k,sD,nD,p));
  const a3g = X.analyze(X.gsplitClasses(k,3).classes, 2*L, p=>X.flipG(k,sD,nD,p));
  console.log(`${k} | ${X.carmichael(L)},${X.carmichael(2*L)} | ${a1n.rawCollapse}/${a1g.rawCollapse} | ${a3n.rawCollapse}/${a3g.rawCollapse} | ${a3n.mergedCollapse}/${a3g.mergedCollapse}`);
}
