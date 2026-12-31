// mult(k) distribution: solutions per span, first mult>=3 spans, empirical mu*rho
function solutionsUpTo(S) {
  const sols = new Map();
  for (let a2 = 1; a2 <= 2*S + 10; a2++) {
    const n = a2*a2 + 4;
    for (let u = 1; u <= a2 && u*u <= n; u++) {
      if (n % u !== 0 || (u - a2) % 2 !== 0) continue;
      const v = n / u;
      if ((v - u) % 2 !== 0) continue;
      const a1 = (a2 - u) / 2, s = a2 + (v - u) / 2;
      if (s < 3 || 2*a2 >= s || 2*a1 >= s || s > S) continue;
      if (!sols.has(s)) sols.set(s, []);
      sols.get(s).push([a1, a2]);
    }
  }
  return sols;
}
for (const S of [2000, 10000]) {
  const t0 = Date.now();
  const sols = solutionsUpTo(S);
  const spans = [...sols.keys()];
  const hist = new Map();
  let total = 0;
  for (const s of spans) { const m = sols.get(s).length; hist.set(m, (hist.get(m)||0)+1); total += m; }
  const first3 = spans.filter(s => sols.get(s).length >= 3).sort((a,b)=>a-b).slice(0, 10)
    .map(s => s + ":" + sols.get(s).length);
  console.log("S=" + S, "spans=" + spans.length, "total solutions=" + total, "avg mult=" + (total/spans.length).toFixed(3));
  console.log("  mult hist:", JSON.stringify([...hist.entries()].sort((a,b)=>a[0]-b[0])));
  console.log("  first mult>=3 spans:", JSON.stringify(first3));
  console.log("  mu*rho (solutions per unit s) =", (total/S).toFixed(4), " ms:", Date.now()-t0);
}
