// ooscheck.js — K2741 (WITNESS-ABOVE) out-of-sample verification against
// published prescan data (k=24: K2739 s48 kit, k=25: K2740 s50 kit).
//
// For every spot in the published prescan JSON:
//   (1) [s50/s48-style schema] singleAtomAchieved == pattern length AND
//       singleIdents (published as an 8-form sample) is a subset of the
//       K2736 window-pattern forms (achievement, proved universally in
//       K2736; data consistency check). Early kits (s12..s42) may lack
//       singleIdents — skipped there.
//   (1b) [early-kit schema] window-level neverBelowAchieved list —
//       INFORMATIONAL ONLY: its semantics vary across kit generations
//       (in the s12 kit it omits pattern forms that the per-spot data
//       shows as achieved and never-below), so it does not affect ok.
//   (2) NO window-pattern form appears in belowForms (published as the
//       complete per-spot list in both schemas) — K2741 never-below,
//       out-of-sample: the published data predates K2741.
//
// k is read from the file's own "k" field (authoritative; kit names do
// not map uniformly to k across generations).
//
// Usage: node ooscheck.js <prescan.json> <k>
// Output: JSON to stdout.

'use strict';
const fs = require('fs');

function patternForms(k, windowName) {
  // K2736 Corollary 1 (window pattern):
  //   ep-: {+2g_{2r}: r=1..k-1} U {+2f_{2k}}
  //   ep+: {+2g_{2r}: r=1..k-2} U {+2f_{2k-2}, +2f_{2k}}
  const forms = [];
  const gMax = windowName === 'epminus' ? k - 1 : k - 2;
  for (let r = 1; r <= gMax; r++) forms.push('+2g' + (2 * r));
  if (windowName === 'epminus') {
    forms.push('+2f' + (2 * k));
  } else {
    forms.push('+2f' + (2 * k - 2));
    forms.push('+2f' + (2 * k));
  }
  return forms;
}

function main() {
  const [path] = process.argv.slice(2);
  const data = JSON.parse(fs.readFileSync(path, 'utf8'));
  const k = data.k;

  const report = {
    script: 'ooscheck.js',
    source: path.split('/').pop(),
    k,
    theorem: 'K2741 WITNESS-ABOVE (never-below) + K2736 RUNG-WITNESS (achievement)',
    windows: {},
    allOK: true
  };

  for (const win of ['epminus', 'epplus']) {
    const w = data.windows[win];
    const pattern = patternForms(k, win);
    const patternSet = new Set(pattern);
    let spots = 0, identOK = true, belowViolations = [], identIssues = [];
    let identChecked = false;
    for (const s of w.perSpot) {
      spots++;
      // (1) achievement: count matches and sample is a subset of the pattern
      if (s.singleIdents !== undefined) {
        identChecked = true;
        if (s.singleAtomAchieved !== pattern.length) {
          identOK = false;
          identIssues.push({ A: s.A, B: s.B, kind: 'count', got: s.singleAtomAchieved });
        }
        for (const f of s.singleIdents) {
          if (!patternSet.has(f)) {
            identOK = false;
            identIssues.push({ A: s.A, B: s.B, kind: 'sample-not-in-pattern', form: f });
          }
        }
      }
      // (2) never-below: no pattern form in belowForms
      for (const f of s.belowForms) {
        if (patternSet.has(f)) {
          belowViolations.push({ A: s.A, B: s.B, form: f });
        }
      }
    }
    // (1b) early-kit window-level list — informational only (semantics vary)
    let nbaChecked = false, nbaOK = true, nbaMissing = [];
    if (Array.isArray(w.neverBelowAchieved)) {
      nbaChecked = true;
      const nba = new Set(w.neverBelowAchieved);
      for (const f of pattern) {
        if (!nba.has(f)) { nbaOK = false; nbaMissing.push(f); }
      }
    }
    const ok = identOK && belowViolations.length === 0 && spots === w.spots;
    if (!ok) report.allOK = false;
    report.windows[win] = {
      spotsChecked: spots,
      spotsDeclared: w.spots,
      patternForms: pattern.length,
      identChecked,
      identCountAndSampleOKAllSpots: identOK,
      identIssues: identIssues.length,
      neverBelowAchievedInfo: nbaChecked ? { containsAllPattern: nbaOK, missing: nbaMissing } : null,
      neverBelowViolations: belowViolations.length,
      belowViolationSample: belowViolations.slice(0, 5),
      ok
    };
  }
  console.log(JSON.stringify(report));
  process.exit(report.allOK ? 0 : 1);
}
main();
