// Parametric regime-3 base construction (b, 3b+2), N=6b, 2b triple rows.
// Claim (round18, to be verified): for every b >= 1 there is a packing whose
// pair sums are exactly [1, 6b+1] minus one value:
//   P2(b): missing 2   (exists for odd b)
//   P5(b): missing 5   (exists for even b)
// Induction:
//   P2(1) = [[0,1,3],[2,3,4]]                       (sums [1,7]\{2})
//   P5(b) = shift3(P2(b-1))  + [[0,1,2],[1,3,5]]    (b even >= 2)
//   P2(b) = shift3(P5(b-1))  + [[0,1,3],[0,5,6]]    (b odd >= 3)
// shift3 = add 3 to every point (sums shift by +6).
// Filler sums: {1,2,3}+{4,6,8} covers [1,6]u{8}\{5}; {1,3,4}+{5,6,11} covers [1,6]u{11}\{2}.

function pairSums(row) {
  const s = [];
  for (let i = 0; i < row.length; i++)
    for (let j = i + 1; j < row.length; j++) s.push(row[i] + row[j]);
  return s;
}

function verifyBase(b, rows, expectMissing) {
  const m = 3 * b + 2, N = 6 * b, top = 2 * m - 3; // top = 6b+1
  const errs = [];
  if (rows.length !== 2 * b) errs.push("row count " + rows.length + " != " + 2 * b);
  let pts = 0;
  for (const r of rows) {
    if (r.length !== 3) errs.push("row size " + r.length);
    pts += r.length;
    for (const z of r) if (z < 0 || z > m - 1) errs.push("point " + z + " out of [0," + (m - 1) + "]");
    const s = pairSums(r);
    for (const v of s) if (v < 1 || v > top) errs.push("sum " + v + " out of [1," + top + "]");
  }
  if (pts !== N) errs.push("total points " + pts + " != " + N);
  const all = [];
  for (const r of rows) all.push(...pairSums(r));
  if (all.length !== 6 * b) errs.push("sum count " + all.length);
  const set = new Set(all);
  if (set.size !== all.length) {
    const dup = all.filter((v, i) => all.indexOf(v) !== i);
    errs.push("duplicate sums: " + JSON.stringify([...new Set(dup)].slice(0, 5)));
  }
  // occupied = [1, top] minus exactly one value
  const missing = [];
  for (let v = 1; v <= top; v++) if (!set.has(v)) missing.push(v);
  if (missing.length !== 1) errs.push("missing values: " + JSON.stringify(missing));
  else if (missing[0] !== expectMissing) errs.push("missing " + missing[0] + " expected " + expectMissing);
  return errs;
}

function buildBase(b) {
  // returns {rows, missing}
  if (b === 1) return { rows: [[0, 1, 3], [2, 3, 4]], missing: 2 }; // P2(1)
  const prev = buildBase(b - 1);
  const shifted = prev.rows.map((r) => r.map((z) => z + 3));
  if (b % 2 === 0) {
    // P5(b) from P2(b-1)
    return { rows: [...shifted, [0, 1, 2], [1, 3, 5]], missing: 5 };
  } else {
    // P2(b) from P5(b-1)
    return { rows: [...shifted, [0, 1, 3], [0, 5, 6]], missing: 2 };
  }
}

const B = parseInt(process.argv[2] || "200", 10);
let bad = 0;
for (let b = 1; b <= B; b++) {
  const { rows, missing } = buildBase(b);
  const errs = verifyBase(b, rows, missing);
  if (errs.length) {
    bad++;
    console.log("b=" + b + " FAIL: " + errs.join("; "));
    if (bad > 3) break;
  }
}
console.log(bad === 0 ? "ALL PASS b=1.." + B : bad + " FAILURES");
// structural spot checks: missing pattern
const b7 = buildBase(7), b8 = buildBase(8);
console.log("b=7 missing=" + b7.missing + " rows=" + b7.rows.length + " (expect 2, 14)");
console.log("b=8 missing=" + b8.missing + " rows=" + b8.rows.length + " (expect 5, 16)");
