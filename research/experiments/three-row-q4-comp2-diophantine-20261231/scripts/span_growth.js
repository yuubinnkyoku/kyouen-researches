// Count distinct Diophantine spans s <= S, for several S, with a2 <= 2*S+10 (complete for s<=S)
function spansUpTo(S) {
  const a2max = 2*S + 10;
  const set = new Set();
  for (let a2 = 1; a2 <= a2max; a2++) {
    const n = a2*a2 + 4;
    for (let u = 1; u <= a2; u++) {
      if (n % u !== 0) continue;
      if ((u - a2) % 2 !== 0) continue;
      const v = n / u;
      if ((v - u) % 2 !== 0) continue;
      const a1 = (a2 - u) / 2;
      const s = a2 + (v - u) / 2;
      if (s < 3 || 2*a2 >= s || 2*a1 >= s) continue;
      if (s <= S) set.add(s);
    }
  }
  return set;
}
for (const S of [200, 400, 800, 1600, 3200]) {
  const t0 = Date.now();
  const set = spansUpTo(S);
  console.log('S=' + S, 'count=' + set.size, 'density=' + (set.size/S).toFixed(3), 'ms=' + (Date.now()-t0));
}
