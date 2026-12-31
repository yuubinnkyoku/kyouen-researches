// Canonical family: uv = a2^2+4, a1=(a2-u)/2, s = a2+(v-u)/2
// Constraints: u|a2^2+4, u<=a2, u===a2 (mod 2), a2 < s/2 (non-degenerate), a1>=0
// Also exclude a2 = s/2 degenerate pairs.
const found = new Map();
for (let a2 = 1; a2 <= 400; a2++) {
  const n = a2*a2 + 4;
  for (let u = 1; u <= a2; u++) {
    if (n % u !== 0) continue;
    if ((u - a2) % 2 !== 0) continue;
    const v = n / u;
    if ((v - u) % 2 !== 0) continue;
    const a1 = (a2 - u) / 2;
    const s = a2 + (v - u) / 2;
    if (s < 3) continue;
    if (2*a2 >= s) continue; // degenerate pair a2 = s/2
    if (2*a1 >= s) continue; // a1 must be < s/2 too
    if (!found.has(s)) found.set(s, []);
    found.get(s).push({a1, a2, u, v});
  }
}
const spans = [...found.keys()].sort((x,y)=>x-y);
console.log('spans<=200:', JSON.stringify(spans.filter(s=>s<=200)));
console.log('count<=200:', spans.filter(s=>s<=200).length);
console.log('count<=400:', spans.length);
// detail for s<=120
for (const s of spans.filter(s=>s<=120)) console.log(s, JSON.stringify(found.get(s)));
