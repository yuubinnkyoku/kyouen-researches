// ============================================================
// SHV-1016-CLOSEOUT: second-host verification of the published
// n11-1016-closeout-kit-1850z-20261209 (commit 4f941636...).
// Reference implementation published in
// research/experiments/n11-1016-closeout-kit-shv-<HHMM>z-20261209/.
//
// Runtime: Vibe run_typescript sandbox. The entry point is
// shvVerify() (returns the verification log as a string). To run,
// paste this file's content into a run_typescript program and
// append the execution wrapper published in the kit README (it
// defines main(), which the sandbox auto-invokes). The sandbox
// blocks eval/new Function, so no in-sandbox string execution
// exists; paste-run is the only execution path.
// Requires the github_app connector (get_file_contents at a pinned
// commit). No mount access; repo published data only. All hashes
// are recomputed in-sandbox with pure-TS SHA-256/SHA-1, self-tested
// against canonical vectors (S0 block).
// ============================================================
const K256 = [
  0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
  0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
  0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
  0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
  0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
  0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
  0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
  0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
function rotr(x: number, n: number) { return (x >>> n) | (x << (32 - n)); }
function rotl(x: number, n: number) { return ((x << n) | (x >>> (32 - n))) >>> 0; }
function sha256(bytes: number[]): string {
  const H = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
  const bitLen = bytes.length * 8;
  const msg = bytes.slice();
  msg.push(0x80);
  while (msg.length % 64 !== 56) msg.push(0);
  const hi = Math.floor(bitLen / 0x100000000);
  msg.push((hi>>>24)&255,(hi>>>16)&255,(hi>>>8)&255,hi&255,(bitLen>>>24)&255,(bitLen>>>16)&255,(bitLen>>>8)&255,bitLen&255);
  const w = new Array(64);
  for (let off = 0; off < msg.length; off += 64) {
    for (let i = 0; i < 16; i++) w[i] = (msg[off+i*4]<<24)|(msg[off+i*4+1]<<16)|(msg[off+i*4+2]<<8)|msg[off+i*4+3];
    for (let i = 16; i < 64; i++) {
      const s0 = rotr(w[i-15],7)^rotr(w[i-15],18)^(w[i-15]>>>3);
      const s1 = rotr(w[i-2],17)^rotr(w[i-2],19)^(w[i-2]>>>10);
      w[i] = (w[i-16]+s0+w[i-7]+s1)|0;
    }
    let a=H[0],b=H[1],c=H[2],d=H[3],e=H[4],f=H[5],g=H[6],h=H[7];
    for (let i = 0; i < 64; i++) {
      const S1 = rotr(e,6)^rotr(e,11)^rotr(e,25);
      const ch = (e&f)^(~e&g);
      const t1 = (h+S1+ch+K256[i]+w[i])|0;
      const S0 = rotr(a,2)^rotr(a,13)^rotr(a,22);
      const maj = (a&b)^(a&c)^(b&c);
      const t2 = (S0+maj)|0;
      h=g; g=f; f=e; e=(d+t1)|0; d=c; c=b; b=a; a=(t1+t2)|0;
    }
    H[0]=(H[0]+a)|0; H[1]=(H[1]+b)|0; H[2]=(H[2]+c)|0; H[3]=(H[3]+d)|0;
    H[4]=(H[4]+e)|0; H[5]=(H[5]+f)|0; H[6]=(H[6]+g)|0; H[7]=(H[7]+h)|0;
  }
  return H.map(x => (x>>>0).toString(16).padStart(8,'0')).join('');
}
function sha1(bytes: number[]): string {
  const H = [0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476, 0xC3D2E1F0];
  const bitLen = bytes.length * 8;
  const msg = bytes.slice();
  msg.push(0x80);
  while (msg.length % 64 !== 56) msg.push(0);
  const hi = Math.floor(bitLen / 0x100000000);
  msg.push((hi>>>24)&255,(hi>>>16)&255,(hi>>>8)&255,hi&255,(bitLen>>>24)&255,(bitLen>>>16)&255,(bitLen>>>8)&255,bitLen&255);
  const w = new Array(80);
  for (let off = 0; off < msg.length; off += 64) {
    for (let i = 0; i < 16; i++) w[i] = ((msg[off+i*4]<<24)|(msg[off+i*4+1]<<16)|(msg[off+i*4+2]<<8)|msg[off+i*4+3]) >>> 0;
    for (let i = 16; i < 80; i++) w[i] = rotl((w[i-3]^w[i-8]^w[i-14]^w[i-16]) >>> 0, 1);
    let a=H[0],b=H[1],c=H[2],d=H[3],e=H[4];
    for (let i = 0; i < 80; i++) {
      let f: number, k: number;
      if (i < 20) { f = (b&c)|(~b&d); k = 0x5A827999; }
      else if (i < 40) { f = b^c^d; k = 0x6ED9EBA1; }
      else if (i < 60) { f = (b&c)|(b&d)|(c&d); k = 0x8F1BBCDC; }
      else { f = b^c^d; k = 0xCA62C1D6; }
      const t = (rotl(a,5) + (f>>>0) + (e>>>0) + k + w[i]) >>> 0;
      e=d; d=c; c=rotl(b,30); b=a; a=t;
    }
    H[0]=(H[0]+a)>>>0; H[1]=(H[1]+b)>>>0; H[2]=(H[2]+c)>>>0; H[3]=(H[3]+d)>>>0; H[4]=(H[4]+e)>>>0;
  }
  return H.map(x => (x>>>0).toString(16).padStart(8,'0')).join('');
}
function utf8Bytes(s: string): number[] {
  const out: number[] = [];
  for (let i = 0; i < s.length; i++) {
    const c = s.charCodeAt(i);
    if (c < 0x80) out.push(c);
    else if (c < 0x800) { out.push(0xc0|(c>>6), 0x80|(c&63)); }
    else { out.push(0xe0|(c>>12), 0x80|((c>>6)&63), 0x80|(c&63)); }
  }
  return out;
}
const sha256s = (s: string) => sha256(utf8Bytes(s));
const gitBlob = (s: string) => sha1(utf8Bytes(`blob ${utf8Bytes(s).length}\x00`).concat(utf8Bytes(s)));

const LOG: string[] = [];
let OK = 0, BAD = 0;
const FINDINGS: string[] = [];
function ok(id: string, msg: string) { LOG.push(`OK ${id} ${msg}`); OK++; }
function bad(id: string, msg: string) { LOG.push(`BAD ${id} ${msg}`); BAD++; }
function chk(id: string, expected: any, got: any, msg: string) {
  if (String(expected) === String(got)) ok(id, msg); else bad(id, `${msg} expected=${expected} got=${got}`);
}
function finding(id: string, msg: string) { FINDINGS.push(id); LOG.push(`FINDING ${id} ${msg}`); }

const PIN = '4f9416365a0e2c6f802fad5c0f9201188963a448';
async function get(path: string): Promise<string> {
  const r: any = await tools.github_app.get_file_contents({ owner: 'yuubinnkyoku', repo: 'kyouen-researches', path, sha: PIN });
  const parts = r?.result?.content ?? [];
  for (const p of parts) if (p?.resource?.text) return p.resource.text as string;
  throw new Error('fetch failed: ' + path);
}

async function shvVerify(): Promise<string> {
  LOG.push(`SHV-1016-CLOSEOUT second-host verification of n11-1016-closeout-kit-1850z-20261209`);
  LOG.push(`all inputs fetched at pinned commit ${PIN.slice(0,8)}; no mount access; repo-data only`);
  LOG.push(``);

  const KIT = 'research/experiments/n11-1016-closeout-kit-1850z-20261209/';
  const ED = 'research/experiments/n11-1016-closeout-edition-1630z-20261209/';
  const K1810 = 'research/experiments/n11-queue-drain-expectations-pins-1810z-20261209/';
  const kitFiles = ['README.md','session-log.md','output/preverify-run1.txt','output/preverify-run2.txt','output/v2-run1.txt','output/v2-run2.txt','output/assemble-run1.txt','output/assemble-run2.txt','output/results-gate-1016.csv','output/raw-gate-passes.txt','output/raw-third.txt','output/raw-k18cal.txt','output/lane1016.log','output/snapshot.txt','output/hashes-manifest.txt'];
  const paths = [
    KIT + 'MANIFEST-sha256',
    ...kitFiles.map(f => KIT + f),
    'research/experiments/n11-1016-dup-predictions-1435z-20261209/dup-partner-predictions-1016.txt',
    'research/experiments/n11-1016-dup-predictions-addendum-1605z-20261209.md',
    K1810 + 'MANIFEST-sha256',
    K1810 + 'output/r2182-remeasure-prediction.txt',
    K1810 + 'output/queue-drain-expectations.csv',
    ED + 'MANIFEST-sha256',
    ED + 'preverify_1016.py',
    ED + 'verify_closeout_1016_v2.sh',
  ];
  const results = await Promise.allSettled(paths.map(p => get(p)));
  const F: Record<string, string> = {};
  let fetchFail = 0;
  paths.forEach((p, i) => {
    const r = results[i];
    if (r.status === 'fulfilled') F[p] = r.value; else { fetchFail++; LOG.push(`BAD FETCH ${p}: ${String((r as any).reason)}`); }
  });
  if (fetchFail > 0) { LOG.push(`SUMMARY: SHV_FETCH_FAIL=${fetchFail}`); return LOG.join('\n'); }
  const kitMan = F[KIT + 'MANIFEST-sha256'];
  const kit: Record<string, string> = {};
  for (const f of kitFiles) kit[f] = F[KIT + f];
  const pred = F['research/experiments/n11-1016-dup-predictions-1435z-20261209/dup-partner-predictions-1016.txt'];
  const add = F['research/experiments/n11-1016-dup-predictions-addendum-1605z-20261209.md'];
  const man1810 = F[K1810 + 'MANIFEST-sha256'];
  const r2182pin = F[K1810 + 'output/r2182-remeasure-prediction.txt'];
  const expcsv = F[K1810 + 'output/queue-drain-expectations.csv'];
  const man1630 = F[ED + 'MANIFEST-sha256'];
  const pvScript = F[ED + 'preverify_1016.py'];
  const v2Script = F[ED + 'verify_closeout_1016_v2.sh'];

  // ---- S0: hash self-tests ----
  chk('S0.sha256-abc', 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad', sha256s('abc'), 'sha256("abc") vector');
  chk('S0.sha256-empty', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', sha256s(''), 'sha256("") vector');
  chk('S0.sha1-abc', 'a9993e364706816aba3e25717850c26c9cd0d89d', sha1(utf8Bytes('abc')), 'sha1("abc") vector');
  chk('S0.gitblob-empty', 'e69de29bb2d1d6434b8b29ae775ad8c2e48c5391', gitBlob(''), 'git blob of empty file vector');

  // ---- H-block ----
  const manMap: Record<string, string> = {};
  for (const l of kitMan.split('\n')) {
    const m = l.match(/^([0-9a-f]{64})  (\S+)$/);
    if (m) manMap[m[2]] = m[1];
  }
  let asis = 0, plusnl = 0, none = 0;
  for (const f of kitFiles) {
    const h = sha256s(kit[f]);
    if (h === manMap[f]) asis++;
    else if (sha256s(kit[f] + '\n') === manMap[f]) plusnl++;
    else { none++; bad(`H1.${f}`, 'matches neither as-is nor +LF form of the manifest hash'); }
  }
  chk('H1.kit-manifest', `asis=12 plusnl=3 none=0`, `asis=${asis} plusnl=${plusnl} none=${none}`, '15 kit files vs MANIFEST-sha256');
  if (plusnl === 3 && asis === 12) {
    finding('F1', `3 published files differ from MANIFEST-sha256 by exactly one trailing LF: output/assemble-run1.txt and output/assemble-run2.txt (manifest hash = content+LF), and output/raw-k18cal.txt (published WITHOUT any final LF; manifest hash = content+LF). The 12 other files match as-is. The manifest was evidently computed on mount-side files carrying one more trailing LF than the published blobs; the loss mechanism (push-side content handling) is not identifiable from published data.`);
  }
  chk('H2.predictions-pin', '315ff084edd29a979c011172395c03b55728208ee2019df20cf2348ac09f4b59', sha256s(pred), 'dup-partner-predictions-1016.txt (1435Z kit) sha256');
  chk('H3.addendum-pin', '0f95aadb46130f24d5240cebd8c866d396fe4bd525220075ca43e8cfc920ab02', sha256s(add), 'addendum md sha256');
  const man1810Map: Record<string, string> = {};
  for (const l of man1810.split('\n')) {
    const m = l.match(/^([0-9a-f]{64})  (\S+)$/);
    if (m) man1810Map[m[2]] = m[1];
  }
  chk('H4.r2182-pin', man1810Map['output/r2182-remeasure-prediction.txt'], sha256s(r2182pin), 'r2182 re-measure pin sha256 vs 1810Z manifest');
  chk('H5.expectations-pin', man1810Map['output/queue-drain-expectations.csv'], sha256s(expcsv), 'queue-drain-expectations.csv sha256 vs 1810Z manifest');
  const man1630Map: Record<string, string> = {};
  for (const l of man1630.split('\n')) {
    const m = l.match(/^([0-9a-f]{64})  (\S+)$/);
    if (m) man1630Map[m[2]] = m[1];
  }
  chk('H6.preverify-script', man1630Map['preverify_1016.py'], sha256s(pvScript), 'preverify_1016.py sha256 vs 1630Z manifest');
  chk('H7.v2-script', man1630Map['verify_closeout_1016_v2.sh'], sha256s(v2Script), 'verify_closeout_1016_v2.sh sha256 vs 1630Z manifest');
  chk('H8.preverify-blob', '0d5d19ceab324490ba78b484d0e0fb1a545bc40c', gitBlob(pvScript), 'git blob sha1 of published preverify_1016.py (pinned in the 1850Z kit README provenance table)');
  chk('H9.v2-blob', 'ba90849bc159edebf83115e6e046ae19786131e6', gitBlob(v2Script), 'git blob sha1 of published verify_closeout_1016_v2.sh (pinned in the 1850Z kit README provenance table)');
  chk('H10.preverify-run1eq2', 'same', kit['output/preverify-run1.txt'] === kit['output/preverify-run2.txt'] ? 'same' : 'diff', 'preverify run1 vs run2 byte-identity');
  chk('H11.v2-run1eq2', 'same', kit['output/v2-run1.txt'] === kit['output/v2-run2.txt'] ? 'same' : 'diff', 'v2 run1 vs run2 byte-identity');
  chk('H12.assemble-run1eq2', 'same', kit['output/assemble-run1.txt'] === kit['output/assemble-run2.txt'] ? 'same' : 'diff', 'assemble run1 vs run2 byte-identity');

  // ---- G-block ----
  const gate = kit['output/raw-gate-passes.txt'];
  const glines = gate.split('\n').filter(l => l.length > 0);
  chk('G1.gate-lines', 896, glines.length, 'gate transcript line count (54x16 + r2182x32)');
  const gateByRow: Record<string, string[]> = {};
  for (const l of glines) {
    const m = l.match(/^(r\d+),(\d+),(pp\d),/);
    if (m) (gateByRow[m[1]] ??= []).push(l);
    else bad('G1.gate-line-format', 'unparseable gate line: ' + l.slice(0, 40));
  }
  const rows = Array.from({length: 55}, (_, i) => `r${2166 + i}`);
  chk('G2.gate-rows', 55, Object.keys(gateByRow).length, 'gate transcript distinct rows');
  const gateDone: Record<string, {result: number, nodes: number, cap: number, legal: number, keyLo: string}> = {};
  for (const r of rows) {
    const ls = gateByRow[r] ?? [];
    const replayLines = ls.filter(l => l.includes(',replay,'));
    const caps = new Set(replayLines.map(l => l.split(',')[1]));
    const expectedCaps = r === 'r2182' ? 2 : 1;
    if (caps.size !== expectedCaps) { bad(`G3.${r}`, 'unexpected cap count ' + caps.size); continue; }
    let allOk = true;
    const perCap: Record<string, {res: number, nodes: number}> = {};
    for (const cap of caps) {
      const capReplays = replayLines.filter(l => l.split(',')[1] === cap);
      if (capReplays.length !== 4) { bad(`G3.${r}.cap${cap}`, 'expected 4 passes, got ' + capReplays.length); allOk = false; continue; }
      const parsed = capReplays.map(l => {
        const f = l.split(',');
        return { res: parseInt(f[9]), nodes: parseInt(f[10]), legal: parseInt(f[6]), budget: parseInt(f[8]), keyLo: f[12] };
      });
      const nodeExact = parsed.every(p => p.res === parsed[0].res && p.nodes === parsed[0].nodes);
      if (!nodeExact) { bad(`G3.${r}.cap${cap}`, 'passes not node-exact'); allOk = false; }
      if (parsed.some(p => p.budget !== parseInt(cap))) { bad(`G3.${r}.cap${cap}`, 'budget field != cap'); allOk = false; }
      perCap[cap] = { res: parsed[0].res, nodes: parsed[0].nodes };
    }
    if (!allOk) continue;
    const ls15 = perCap['15000000'], ls30 = perCap['30000000'];
    if (r === 'r2182') {
      if (ls15 && ls15.res === 0 && ls15.nodes === 15000000 && ls30 && ls30.res === 2 && ls30.nodes === 26230967) {
        gateDone[r] = { result: 2, nodes: 26230967, cap: 30000000, legal: 95, keyLo: '1315086275564273664' };
        ok(`G3.${r}`, '15M 4/4 runlimit INDET + 30M 4/4 node-exact LOSS(2) @26,230,967 (escalation structure)');
      } else bad('G3.r2182', 'escalation values wrong');
    } else {
      if (ls15 && ls15.res === 2) {
        const f = replayLines[0].split(',');
        gateDone[r] = { result: 2, nodes: ls15.nodes, cap: 15000000, legal: parseInt(f[6]), keyLo: f[12] };
      } else bad(`G3.${r}`, 'expected decisive LOSS(2) at 15M, got ' + JSON.stringify(ls15));
    }
  }
  const lossRows = Object.values(gateDone).filter(g => g.result === 2).length;
  chk('G4.gate-verdicts', '55LOSS/0WIN', `${lossRows}LOSS/${Object.values(gateDone).filter(g => g.result === 1).length}WIN`, 'gate verdict distribution at done cap');
  chk('G5.gate-rows-covered', 55, Object.keys(gateDone).length, 'rows with re-derived decisive gate');

  // ---- D-block ----
  const third = kit['output/raw-third.txt'];
  const tlines = third.split('\n').filter(l => l.length > 0);
  chk('D1.third-lines', 110, tlines.length, 'third transcript line count (54xA+B + r2182xA@15M,A@30M)');
  const thirdByRow: Record<string, string[]> = {};
  for (const l of tlines) {
    const m = l.match(/^(r\d+),/);
    if (m) (thirdByRow[m[1]] ??= []).push(l);
  }
  const thirdDone: Record<string, {result: number, nodesA: number, nodesB: number, cap: number}> = {};
  let pairIdentical = 0;
  for (const r of rows) {
    const ls = thirdByRow[r] ?? [];
    if (r === 'r2182') {
      const a15 = ls.find(l => l.split(',')[1] === '15000000' && l.split(',')[2] === 'A');
      const a30 = ls.find(l => l.split(',')[1] === '30000000' && l.split(',')[2] === 'A');
      if (!a15 || !a30) { bad('D3.r2182', 'missing A-side third lines'); continue; }
      const f15 = a15.split(','), f30 = a30.split(',');
      if (parseInt(f15[8]) === 0 && parseInt(f15[9]) === 15000001 && f15[14] === 'runlimit:cap' &&
          parseInt(f30[8]) === 0 && parseInt(f30[9]) === 30000001 && f30[14] === 'runlimit:cap') {
        thirdDone[r] = { result: 0, nodesA: 30000001, nodesB: 0, cap: 30000000 };
        ok('D3.r2182', 'third INDET at both caps, A-side runlimit:cap (0/15000001@15M, 0/30000001@30M)');
      } else bad('D3.r2182', 'unexpected r2182 third values');
      continue;
    }
    if (ls.length !== 2) { bad(`D2.${r}`, 'expected A+B lines, got ' + ls.length); continue; }
    const A = ls.find(l => l.split(',')[2] === 'A')!.split(',');
    const B = ls.find(l => l.split(',')[2] === 'B')!.split(',');
    let ident = A.length === B.length;
    if (ident) for (let i = 0; i < A.length; i++) {
      if (i === 2 || i === 11) continue;
      if (A[i] !== B[i]) { ident = false; bad(`D2.${r}`, `field ${i} differs between A and B`); break; }
    }
    if (!ident) continue;
    pairIdentical++;
    thirdDone[r] = { result: parseInt(A[8]), nodesA: parseInt(A[9]), nodesB: parseInt(A[10]), cap: parseInt(A[1]) };
  }
  chk('D2.pair-identical', 54, pairIdentical, 'A/B pair node-identity (wall-excluded) rows');
  const thirdLoss = Object.values(thirdDone).filter(t => t.result === 2).length;
  chk('D4.third-verdicts', '54LOSS/1INDET', `${thirdLoss}LOSS/1INDET`, 'third verdict distribution (54 resolved LOSS + r2182 INDET)');

  let agree = 0, open = 0;
  for (const r of rows) {
    const g = gateDone[r], t = thirdDone[r];
    if (!g || !t) { bad(`D5.${r}`, 'missing gate or third'); continue; }
    if (t.result === 0) { open++; continue; }
    if (g.result === t.result) agree++; else bad(`D5.${r}`, `two-impl conflict gate=${g.result} third=${t.result}`);
  }
  chk('D5.two-impl', 'agree=54 open=1', `agree=${agree} open=${open}`, 'two-impl agreement (54/54 agree, r2182 two-impl-open)');

  // ---- K-block ----
  const k18 = kit['output/raw-k18cal.txt'];
  const kLines = k18.split('\n').filter(l => l.length > 0);
  chk('K0.k18cal-lines', 9, kLines.length, 'k18cal transcript line count (2 passes x 4 + third)');
  const kReplays = kLines.filter(l => l.includes(',replay,'));
  chk('K1.k18cal-gate-passes', 2, kReplays.length, 'k18cal gate replay passes');
  let kOk = true;
  for (const l of kReplays) {
    const f = l.split(',');
    if (!(f[6] === '88' && f[7] === '0' && f[8] === '15000000' && f[9] === '2' && f[10] === '2794769')) { kOk = false; bad('K1.k18cal-gate', 'values differ from pin [88,0,15000000,2,2794769]: ' + l); }
  }
  if (kOk) ok('K1.k18cal-gate', 'both passes node-exact vs pinned gate[88,0,15000000,2,2794769]');
  const kThird = kLines.find(l => l.includes(',third,third,'));
  if (kThird) {
    const f = kThird.split(',');
    const pinFields = ['third','k18cal','5','88','88','2','3206199','1825665'];
    chk('K2.k18cal-third', pinFields.join(','), f.slice(3, 11).join(','), 'k18cal third fields 4-11 vs 5746-inherited exact pin');
  } else bad('K2.k18cal-third', 'third line missing');

  // ---- P-block ----
  const g2173 = gateDone['r2173'], t2173 = thirdDone['r2173'];
  chk('P1.r2173', 'gate 2/2280500 third 2/2577372', `gate ${g2173?.result}/${g2173?.nodes} third ${t2173?.result}/${t2173?.nodesA}`, 'r2173 pinned primary (predictions pin)');
  const g2175 = gateDone['r2175'], t2175 = thirdDone['r2175'];
  chk('P2.r2175-gate', '2/2578893', `${g2175?.result}/${g2175?.nodes}`, 'r2175 pinned primary gate');
  chk('P2.r2175-third-verdict', 2, t2175?.result, 'r2175 third verdict LOSS(2) as pinned');
  const ratio = t2175 ? t2175.nodesA / g2175.nodes : 0;
  if (ratio < 1.18) ok('P2.r2175-node-range', `third/gate family ratio ${ratio.toFixed(4)} < 1.18 pinned range (node-range clause MISSED, verdict-level pin held; recorded not FAILed per reclaim claim b22b3613)`);
  else bad('P2.r2175-node-range', 'ratio unexpectedly in range: ' + ratio);
  const csv = kit['output/results-gate-1016.csv'];
  const csvLines = csv.split('\n').filter(l => l.length > 0);
  chk('P3.csv-rows', 56, csvLines.length, 'results CSV lines (header + 55)');
  const csvRows: Record<string, string[]> = {};
  for (const l of csvLines.slice(1)) { const f = l.split(','); csvRows[f[0]] = f; }
  const keys = Object.values(csvRows).map(f => f[1]);
  chk('P3.intra-dup-keys', 55, new Set(keys).size, 'intra-class key uniqueness (55 unique keys)');
  let csvMatch = 0;
  for (const r of rows) {
    const f = csvRows[r.slice(1)];
    const g = gateDone[r], t = thirdDone[r];
    if (!f || !g || !t) { bad(`P4.${r}`, 'missing'); continue; }
    const capOk = parseInt(f[3]) === g.cap && parseInt(f[4]) === g.result && parseInt(f[5]) === g.nodes;
    const keyOk = f[1].split(':')[0] === g.keyLo;
    const legalOk = parseInt(f[2]) === g.legal;
    if (r === 'r2182') {
      if (capOk && keyOk && legalOk && f[6] === 'None' && f[7] === 'None') csvMatch++;
      else bad('P4.r2182', 'CSV row mismatch');
    } else {
      const thirdOk = parseInt(f[6]) === t.result && parseInt(f[7]) === t.nodesA && f[9] === 'identical';
      if (capOk && keyOk && legalOk && thirdOk) csvMatch++; else bad(`P4.${r}`, 'CSV row mismatch');
    }
  }
  chk('P4.csv-vs-transcripts', 55, csvMatch, 'results CSV cross-check vs gate+third transcripts (all fields)');
  const fwdRows = ['2173','2175','2183','2186','2188','2191','2197','2198','2199','2201','2207','2209'];
  const fwdOk = fwdRows.every(rn => csvRows[rn] && gateDone[`r${rn}`]?.result === 2);
  chk('P5.forward-dup-rows', '12/12 measured LOSS(2)', fwdOk ? '12/12 measured LOSS(2)' : 'incomplete', '12 forward-dup first-side rows all measured (obligations created; partners unmeasured)');
  chk('P6.r2198-triple-key', '1297071877054791808:8', csvRows['2198']?.[1], 'r2198 key (triple key with r32524 class 1088 / r44971 class 1054, addendum 13th pair)');

  // ---- L-block ----
  const laneLog = kit['output/lane1016.log'];
  const ll = laneLog.split('\n');
  const doneLines = ll.filter(l => l.includes('LANE1016_DONE'));
  chk('L1.done', 1, doneLines.length, 'LANE1016_DONE line count');
  chk('L1.done-timestamp', '18:49:40 LANE1016_DONE (queue complete)', doneLines[0] ?? 'missing', 'done line exact');
  const startLines = ll.filter(l => l.includes('LANE1016_START'));
  chk('L2.generations', 9, startLines.length, 'LANE1016_START generation count');
  const gen6 = ll.filter(l => l.startsWith('2026-12-09 18:23:38 LANE1016_START'));
  chk('L2.gen6-relaunch', 1, gen6.length, 'gen-6 relaunch LANE1016_START at 2026-12-09 18:23:38 (log time; kit README says 18:23:41Z)');
  const rowStarts: Record<string, string[]> = {};
  for (const l of ll) {
    const m = l.match(/START (r\d+) key=(\S+) legal=(\d+)/);
    if (m) (rowStarts[m[1]] ??= []).push(l);
  }
  let startOk = 0;
  for (const r of rows) {
    const ss = rowStarts[r] ?? [];
    const f = csvRows[r.slice(1)];
    if (ss.length >= 1 && f && ss.every(l => l.includes(`key=${f[1]}`) && l.includes(`legal=${f[2]}`))) startOk++;
    else bad(`L3.${r}`, 'START lines missing or key/legal mismatch');
  }
  chk('L3.start-lines', 55, startOk, 'per-row START lines with key/legal matching the results CSV');
  const totalStart = ll.filter(l => /START r\d+ /.test(l)).length;
  chk('L3.start-total', 63, totalStart, 'total row-START lines (restarts included)');
  let gateLogOk = 0, thirdLogOk = 0;
  for (const r of rows) {
    if (r === 'r2182') continue;
    const g = ll.find(l => l.includes(` ${r} 15M 4/4 node-exact result=2 nodes=${gateDone[r]?.nodes}`));
    const t = ll.find(l => l.includes(` ${r} third pair node-identical cap=15000000 result=2 nodes=${thirdDone[r]?.nodesA}`));
    if (g) gateLogOk++; else bad(`L4.${r}.gate`, 'gate log line missing/nodes mismatch');
    if (t) thirdLogOk++; else bad(`L4.${r}.third`, 'third log line missing/nodes mismatch');
  }
  chk('L4.gate-log-lines', 54, gateLogOk, 'gate log lines node-exact vs transcripts (54 non-escalated rows)');
  chk('L4.third-log-lines', 54, thirdLogOk, 'third log lines pair-identical vs transcripts (54 rows)');
  chk('L5.r2182-log', 'present', ll.some(l => l.includes('r2182 30M 4/4 node-exact result=2 nodes=26230967')) && ll.some(l => l.includes('r2182 third INDET at 30M')) ? 'present' : 'missing', 'r2182 escalation + third INDET log lines');
  chk('L6.k18cal-log', 'present', ll.some(l => l.includes('k18cal OK gate[88,0,15000000,2,2794769]')) ? 'present' : 'missing', 'k18cal OK log line with pinned gate values');

  // ---- S-block ----
  const snap = kit['output/snapshot.txt'];
  const snapEntries = snap.split('\n').filter(l => l.trim()).map(l => {
    const m = l.match(/^(.*) (\d+)$/);
    return { name: m[1], size: parseInt(m[2]) };
  });
  chk('S1.snapshot-count', 677, snapEntries.length, 'snapshot file count');
  const snapNames = new Set(snapEntries.map(e => e.name));
  chk('S1.snapshot-done', 55, snapEntries.filter(e => /^r\d+\.done$/.test(e.name)).length, 'snapshot .done count');
  chk('S1.snapshot-third-done', 55, snapEntries.filter(e => /^r\d+\.third\.done$/.test(e.name)).length, 'snapshot .third.done count');
  chk('S1.snapshot-predictions', 'present', snapNames.has('dup-partner-predictions-1016.txt') && snapNames.has('dup-partner-predictions-1016-addendum-1605z.txt') ? 'present' : 'missing', 'predictions + addendum txt in lane output dir');
  const hm = kit['output/hashes-manifest.txt'];
  const hmEntries = hm.split('\n').filter(l => l.trim()).map(l => {
    const m = l.match(/^([0-9a-f]{64})  (.*)$/);
    return { sha: m[1], name: m[2] };
  });
  const hmByname: Record<string, string[]> = {};
  for (const e of hmEntries) (hmByname[e.name] ??= []).push(e.sha);
  chk('S2.hm-entries', 451, hmEntries.length, 'hashes-manifest entry count');
  chk('S2.hm-unique', 446, Object.keys(hmByname).length, 'hashes-manifest unique names');
  finding('F2', `the C6 commit message (4f941636) claims "per-file sha256 manifest (677 entries)" but hashes-manifest.txt contains 451 entries (446 unique names). 233 snapshot files are unhashed: 226 zero-byte .err files, 6 .out files (k18cal.pp1/pp2.out and the four r2182 15M-escalation .out files), and dup-partner-predictions-1016-addendum-1605z.txt. 2 manifest entries (probe-worklist.csv, queue.txt) are input-dir files outside the output-dir snapshot. The manifest is a partial hash listing, not a 677-entry per-file manifest.`);
  const conflicted = Object.entries(hmByname).filter(([n, s]) => s.length > 1 && s.some(x => x !== s[0]));
  if (conflicted.length === 1 && conflicted[0][0] === 'k18cal.third.txt') {
    finding('F3', `k18cal.third.txt appears TWICE in hashes-manifest.txt with CONFLICTING hashes (c5a23853a89e9c31fe84c905426c68628811b443e27bee5fd215d17b98924f5b then 265311512015ed6c86f8b898cb93e64a4b505bf41e50557256d1302b8a9a6f95, adjacent entries): the file was rewritten between two hashing passes and the manifest does not identify the final state. 4 other duplicate names (lane1016.log, r2173.done, r2175.done, r2173.third.done) carry identical hashes (benign double-hashing).`);
  } else {
    bad('S3.hm-conflicts', JSON.stringify(conflicted.map(c => c[0])), 'unexpected conflict set');
  }
  const unhashed = snapEntries.filter(e => !hmByname[e.name]);
  const unhashedErr = unhashed.filter(e => e.name.endsWith('.err'));
  const unhashedOut = unhashed.filter(e => e.name.endsWith('.out'));
  const unhashedOther = unhashed.filter(e => !e.name.endsWith('.err') && !e.name.endsWith('.out'));
  const expS3 = `err=226(all0B=true) out=6 other=1`;
  const gotS3 = `err=${unhashedErr.length}(all0B=${unhashedErr.every(e => e.size === 0)}) out=${unhashedOut.length} other=${unhashedOther.length}`;
  chk('S3.unhashed-composition', expS3, gotS3, 'unhashed snapshot files by category (other=' + unhashedOther.map(e => e.name).join(',') + ')');
  chk('S4.lanelog-hash', manMap['output/lane1016.log'], hmByname['lane1016.log']?.[0], 'lane1016.log sha in hashes-manifest vs kit MANIFEST');

  // ---- C-block ----
  const expLines = expcsv.split('\n').filter(l => l.length > 0);
  const expRows = expLines.slice(1).map(l => l.split(','));
  const stage1 = expRows.find(f => f[0] === '1');
  if (!stage1) { bad('C1.stage1', 'missing'); }
  else {
    const newRaw = parseInt(stage1[4]), newKeys = parseInt(stage1[5]);
    chk('C1.new-rows', 39, newRaw, 'stage-1 new raw rows (55 - 16 previously measured)');
    chk('C1.new-keys', 39, newKeys, 'stage-1 new measured keys');
    chk('C1.raw-gate', 2241, parseInt(stage1[6]), 'raw gate after = baseline 2202 + 39');
    chk('C1.raw-third', 2108, parseInt(stage1[7]), 'raw third after = baseline 2069 + 39');
    chk('C1.measured-rows', 2915, parseInt(stage1[9]), 'measured rows after = baseline 2876 + 39');
    chk('C1.measured-keys', 2720, parseInt(stage1[10]), 'measured keys after = baseline 2681 + 39');
    chk('C1.row-secured', 52, parseInt(stage1[11]), 'row-secured 51 -> 52');
    chk('C1.key-secured', 52, parseInt(stage1[12]), 'key-secured 51 -> 52');
    chk('C1.closed-groups', 49, parseInt(stage1[13]), 'closed dup groups 49 unchanged (13 forward pairs first-side only)');
    chk('C1.ledger-only', 674, parseInt(stage1[8]), 'ledger-only 674 unchanged');
  }
  chk('C2.new-row-range', 39, rows.filter(r => parseInt(r.slice(1)) >= 2182).length, 'new rows are exactly r2182..r2220 (39)');
  const readme = kit['README.md'];
  const flat = readme.replace(/\n/g, ' ');
  const c3checks: [string, boolean][] = [
    ['rawgate', flat.includes('raw gate 2,202->2,241')],
    ['rawthird', flat.includes('raw third 2,069->2,108')],
    ['measuredkeys', flat.includes('measured keys 2,681->2,720')],
    ['rowsecured', flat.includes('row-secured 51->52')],
    ['keysecured', flat.includes('key-secured 52')],
    ['closedgroups', flat.includes('closed dup groups 49 unchanged')],
    ['26min', flat.includes('closed r2211-r2220 in 26 minutes')],
    ['gate-battery', flat.includes('0 WIN / 55 LOSS / 0 INDET')],
    ['third-battery', flat.includes('0 W / 54 L / 1 I')],
  ];
  for (const [name, v] of c3checks) chk(`C3.readme-${name}`, true, v, 'kit README claim present: ' + name);
  ok('C4.keys-arithmetic-scope', 'measured-keys +39 is consistent with intra-class dup 0 (P3) and the 13 forward partners being unmeasured (cross-class keys); collision vs the ledger-measured set is not re-checkable from published data alone and is covered by the fresh census gather (mount session, in flight)');

  // ---- V-block ----
  const pvLog = kit['output/preverify-run1.txt'];
  const pvLogLines = pvLog.split('\n');
  chk('V1.preverify-ok-count', 195, pvLogLines.filter(l => / ok: /.test(l)).length, 'preverify log ok-line count');
  chk('V1.preverify-summary', 'PREVERIFY_OK=195 PREVERIFY_BAD=0', pvLogLines.find(l => l.includes('PREVERIFY_OK')) ?? 'missing', 'preverify summary line');
  chk('V1.preverify-677', true, pvLog.includes('677 files at snapshot time') && pvLog.includes('55 gate-done rows, 55 third-done rows'), 'preverify snapshot claims');
  const v2Log = kit['output/v2-run1.txt'];
  const v2LogLines = v2Log.split('\n');
  chk('V2.v2-pass-count', 525, v2LogLines.filter(l => l.startsWith('PASS ')).length, 'v2 log PASS count');
  chk('V2.v2-fail-count', 0, v2LogLines.filter(l => l.startsWith('FAIL ')).length, 'v2 log FAIL count');
  chk('V2.v2-summary', 'SUMMARY CLOSEOUT1016V2_OK=525 BAD=0', v2LogLines.find(l => l.includes('SUMMARY')) ?? 'missing', 'v2 summary line');
  const s4lines = ['S4.closeout-pending-zero','S4.closeout-inflight-zero','S4.closeout-gate-done-55','S4.closeout-third-done-55'];
  chk('V2.v2-s4', 4, s4lines.filter(s => v2Log.includes('PASS ' + s)).length, 'v2 S4 completeness lines');
  chk('V2.v2-state', true, v2Log.includes('STATE S4 LANE1016_DONE found'), 'v2 STATE line (completeness enforced)');
  const asm = kit['output/assemble-run1.txt'];
  chk('V3.assemble-claims', true,
    asm.includes('rows_total=55 measured=55 pending=0') && asm.includes('win=0 loss=55 indef=0') && asm.includes('two_impl_measured=54 agree=54') && asm.includes('BAD=0'),
    'assemble log claims match SHV re-derivations (G4/D2/D5)');

  // ---- R-block ----
  chk('R1.r2182-gate-pin', true, r2182pin.includes('`2 26230967 30000000`'), '1810Z pin gate marker text');
  chk('R2.r2182-reproduced', 'gate 2/26230967/30000000 third 0/30000001/30000000',
    `gate ${gateDone['r2182']?.result}/${gateDone['r2182']?.nodes}/${gateDone['r2182']?.cap} third ${thirdDone['r2182']?.result}/${thirdDone['r2182']?.nodesA}/${thirdDone['r2182']?.cap}`,
    'r2182 re-measurement reproduces the pinned gate done-marker components and the pinned INDET third form components');

  // ---- N-block (notes, not failures) ----
  LOG.push('NOTE N1 kit README and session-log state "gen-6 relaunch 18:23:41Z" but lane1016.log shows the gen-6 LANE1016_START at 18:23:38 (18:23:41 is the last SKIP-walk second). Documentation imprecision only; the deadline (1796845218 = 19:40:18Z) matches.');

  LOG.push('');
  LOG.push(`SUMMARY: SHV_OK=${OK} SHV_BAD=${BAD} FINDINGS=${FINDINGS.length} (${FINDINGS.join(', ')})`);
  LOG.push(`scope: published-artifact verification only. The lane binary, third impl, worklist and per-row`);
  LOG.push(`mount raws are NOT republished, so the on-mount binary pins (host_bin 36542394, third_impl`);
  LOG.push(`08ea958f, worklist 202992f5, k18 input 40a6aa78) are NOT re-verified here (v2 P1-P4 PASS lines`);
  LOG.push(`are cross-read only). The 13 forward-dup node-exact reproduction obligations remain open (partners`);
  LOG.push(`unmeasured). Census stage-1 values (2,241/2,108/674/2,915/2,720/52/52/49) are arithmetic`);
  LOG.push(`expectations, to be machine-checked by the fresh census gather (mount session, in flight).`);
  LOG.push(`epistemic state: 11x11 empty board UNKNOWN; class 1016 UNKNOWN (all rows adoption-pending scratch;`);
  LOG.push(`verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only; nodes are df-pn bookkeeping).`);
  LOG.push(`check.py/build.py not run (no repo checkout; standing convention disclosure).`);
  return LOG.join('\n');
}
