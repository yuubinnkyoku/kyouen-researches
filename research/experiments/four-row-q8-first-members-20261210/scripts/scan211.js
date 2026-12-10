// 211-slope full class scan (z-root complete method), checkpointed ndjson output.
const { solveSlopeComplete } = require('./fm.js');
const fs = require('fs');
const slopes = JSON.parse(fs.readFileSync('slopes211.json', 'utf8'));
const OUT = 'scan211.ndjson';
const done = new Set();
if (fs.existsSync(OUT)) for (const line of fs.readFileSync(OUT, 'utf8').split('\n')) {
  if (!line.trim()) continue;
  try { const r = JSON.parse(line); done.add(r.A + '/' + r.B + '/' + r.case); } catch (e) { }
}
const t0 = Date.now();
let n = 0;
for (const s of slopes) {
  const key = s.A + '/' + s.B + '/' + s.case;
  if (done.has(key)) continue;
  const ts = Date.now();
  let rec;
  try {
    const r = solveSlopeComplete(s.A, s.B, s.case);
    rec = {
      A: s.A, B: s.B, case: s.case, P: r.P, Q: r.Q, nLam: r.nLam, nZ: r.nZ, nScan: r.nScan,
      capped: r.cappedScans, nDropped: r.nDropped, sec: +((Date.now() - ts) / 1000).toFixed(1),
      nclasses: r.classes.length,
      classes: r.classes.map(c => ({
        L: c.L.toString(), M: c.M.toString(), lam: c.lam, z: c.z, pos: String(c.pos),
        branch: c.branch, walked: c.walked || 0, maxchord: c.maxchord.toString(),
        sig27: c.sig27.map(Number), chords: [c.a, c.b, c.c, c.d].map(String)
      }))
    };
  } catch (e) { rec = { A: s.A, B: s.B, case: s.case, error: String(e.message || e) }; }
  fs.appendFileSync(OUT, JSON.stringify(rec) + '\n');
  n++;
  if (rec.error) console.log('ERR', key, rec.error);
  else if (rec.capped > 0) console.log('CAPPED', key, 'capped=' + rec.capped);
  else if (rec.nDropped > 0) console.log('DROPPED', key, 'nDropped=' + rec.nDropped);
  if (Date.now() - t0 > 250000) { console.log('time budget reached after', n); break; }
}
console.log('chunk ran', n, '; total done', done.size + n, 'of', slopes.length);
