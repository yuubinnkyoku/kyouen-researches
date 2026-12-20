// patnorm.js — rung-pattern k-universality check for inv4 constructive derivation.
//
// Reads outputs/inv4-results.json (produced by inv4.js, k=8..15, both windows)
// and verifies that the constructive pass pattern, written in RELATIVE rung
// coordinates (R = K - rung, where rung = floor((idx-2)/4)+1 for idx >= 2,
// i.e. R0 is the top rung containing the window endpoint) and with form
// indices written relative to X = 2K, is IDENTICAL for every k and window.
//
// Output: one line per (k, window) plus the reference pattern and the
// allSame verdict. Exit code 1 on mismatch.
//
// Usage: node patnorm.js  (from the experiment directory)

const fs = require("fs");
const path = require("path");

const resultsPath = path.join(__dirname, "outputs", "inv4-results.json");
const r = JSON.parse(fs.readFileSync(resultsPath, "utf8"));

// Relative-rung name of a model point index.
// Points 0,1 are the two special pole points P0, P1; every other point
// idx has rung = floor((idx-2)/4)+1 and phase p = (idx-2) mod 4.
function pairRungs(idx, K) {
  if (idx < 2) return "P" + idx;
  const t = idx - 2;
  const rung = (t >> 2) + 1;
  return "R" + (K - rung) + "p" + (t & 3);
}

// Form name normalised to X-relative notation: index j becomes {X} if j == X
// else {X-(X-j)}. Coefficients (leading 2) and f/g letters are preserved.
function normName(nm, K) {
  const X = 2 * K;
  const terms = nm.match(/[+-](?:2)?[fg]\d+/g);
  if (!terms) return nm;
  return terms
    .map((t) => {
      const m = t.match(/^([+-])(2?)([fg])(\d+)$/);
      const idx = parseInt(m[4], 10);
      const rel = idx === X ? "{X}" : "{X-" + (X - idx) + "}";
      return m[1] + (m[2] || "") + m[3] + rel;
    })
    .join("");
}

// The full pass pattern of one (k, window): every identity pair with
// nPass > 0, in relative coordinates, sorted for canonical comparison.
function patNorm(F, wn) {
  const K = F.k;
  const lines = [];
  for (const [nm, f] of Object.entries(F.windows[wn].forms)) {
    for (const p of f.pairInfo) {
      if (p.nPass > 0) {
        lines.push(
          normName(nm, K) +
            "[" +
            p.branch +
            "](" +
            pairRungs(p.a, K) +
            "," +
            pairRungs(p.b, K) +
            ")p" +
            p.nPass +
            "u" +
            p.nUV
        );
      }
    }
  }
  return lines.sort().join(" | ");
}

const ref8m = patNorm(r.F[0], "ep-");
const ref8p = patNorm(r.F[0], "ep+");
let allSame = true;
for (const F of r.F) {
  for (const wn of ["ep-", "ep+"]) {
    const p = patNorm(F, wn);
    const ref = wn === "ep-" ? ref8m : ref8p;
    const same = p === ref;
    if (!same) {
      allSame = false;
      console.log("DIFF k=" + F.k + " " + wn);
      console.log("  ref: " + ref);
      console.log("  got: " + p);
    }
  }
}

console.log(
  "relative-rung pattern identical across k=" +
    r.F[0].k +
    ".." +
    r.F[r.F.length - 1].k +
    " both windows: " +
    allSame
);
if (allSame) {
  console.log("ep- pattern (" + ref8m.split(" | ").length + " lines):");
  console.log(ref8m);
  console.log("ep+ pattern (" + ref8p.split(" | ").length + " lines):");
  console.log(ref8p);
}
process.exit(allSame ? 0 : 1);
