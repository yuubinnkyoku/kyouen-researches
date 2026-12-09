// f2f3-precision.ts -- verbatim code executed in the 1945z second-host session
// (2026-12-09) for the 1850z closeout kit F2/F3 precision addendum.
// Requires: TypeScript sandbox with tools.github_app connector (get_file_contents
// at a pinned commit). No mount, no repo checkout, no lane data touched.

async function main() {
  function sha256Bytes(bytes: Uint8Array): string {
    const K = new Uint32Array([
      0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
      0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
      0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
      0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
      0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
      0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
      0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
      0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2]);
    const H = new Uint32Array([0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]);
    const l = bytes.length;
    const bitLen = l * 8;
    const padded = new Uint8Array((((l + 8) >> 6) + 1) << 6);
    padded.set(bytes);
    padded[l] = 0x80;
    const dv = new DataView(padded.buffer);
    dv.setUint32(padded.length - 4, bitLen >>> 0, false);
    dv.setUint32(padded.length - 8, Math.floor(bitLen / 0x100000000), false);
    const w = new Uint32Array(64);
    const rr = (x: number, n: number) => (x >>> n) | (x << (32 - n));
    for (let off = 0; off < padded.length; off += 64) {
      for (let i = 0; i < 16; i++) w[i] = dv.getUint32(off + i * 4, false);
      for (let i = 16; i < 64; i++) {
        const s0 = rr(w[i-15],7) ^ rr(w[i-15],18) ^ (w[i-15] >>> 3);
        const s1 = rr(w[i-2],17) ^ rr(w[i-2],19) ^ (w[i-2] >>> 10);
        w[i] = (w[i-16] + s0 + w[i-7] + s1) >>> 0;
      }
      let [a,b,c,d,e,f,g,h] = H;
      for (let i = 0; i < 64; i++) {
        const S1 = rr(e,6) ^ rr(e,11) ^ rr(e,25);
        const ch = (e & f) ^ (~e & g);
        const t1 = (h + S1 + ch + K[i] + w[i]) >>> 0;
        const S0 = rr(a,2) ^ rr(a,13) ^ rr(a,22);
        const maj = (a & b) ^ (a & c) ^ (b & c);
        const t2 = (S0 + maj) >>> 0;
        h=g; g=f; f=e; e=(d+t1)>>>0; d=c; c=b; b=a; a=(t1+t2)>>>0;
      }
      H[0]=(H[0]+a)>>>0; H[1]=(H[1]+b)>>>0; H[2]=(H[2]+c)>>>0; H[3]=(H[3]+d)>>>0;
      H[4]=(H[4]+e)>>>0; H[5]=(H[5]+f)>>>0; H[6]=(H[6]+g)>>>0; H[7]=(H[7]+h)>>>0;
    }
    return Array.from(H).map(x => x.toString(16).padStart(8, '0')).join('');
  }
  const enc = (s: string) => { const u = new Uint8Array(s.length); for (let i=0;i<s.length;i++) u[i]=s.charCodeAt(i)&0xFF; return u; };
  const sha256 = (s: string) => sha256Bytes(enc(s));
  if (sha256('') !== 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855' || sha256('abc') !== 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad') return { ABORT: 'selftest' };

  const base = 'research/experiments/n11-1016-closeout-kit-1850z-20261209';
  const sha = '4f9416365a0e2c6f802fad5c0f9201188963a448';
  const rs = await Promise.all([
    tools.github_app.get_file_contents({ owner: 'yuubinnkyoku', repo: 'kyouen-researches', path: base + '/output/snapshot.txt', sha }),
    tools.github_app.get_file_contents({ owner: 'yuubinnkyoku', repo: 'kyouen-researches', path: base + '/output/hashes-manifest.txt', sha })
  ]);
  const get = (r: any) => { let res: any = r.result !== undefined ? r.result : r; return res.content.find((e: any) => e.resource).resource.text; };
  const snapText: string = get(rs[0]);
  const hashText: string = get(rs[1]);
  // integrity of the two inputs themselves (pins from the 1850z MANIFEST, verified ASIS in the previous call)
  const pins: Record<string,string> = { 'output/snapshot.txt': '4d7bd4aac028', 'output/hashes-manifest.txt': '2dd48d2bbdd3' };
  const snapSha = sha256(snapText).slice(0, 12);
  const hashSha = sha256(hashText).slice(0, 12);
  if (snapSha !== pins['output/snapshot.txt'] || hashSha !== pins['output/hashes-manifest.txt']) {
    return { ABORT: 'input pin mismatch', snapSha, hashSha };
  }

  // ---- parse snapshot: "name size" ----
  const snapLines = snapText.split('\n').filter((l: string) => l.trim());
  const listed = new Map<string, number>();
  for (const l of snapLines) {
    const m = l.match(/^(\S+)\s+(\d+)$/);
    if (!m) return { ABORT: 'unparseable snapshot line', l };
    listed.set(m[1], parseInt(m[2], 10));
  }
  // ---- parse hashes-manifest: "hash  name" ----
  const hLines = hashText.split('\n').filter((l: string) => l.trim());
  const entries: { h: string, name: string }[] = [];
  for (const l of hLines) {
    const m = l.match(/^([0-9a-f]{64})\s\s(\S+)$/);
    if (!m) return { ABORT: 'unparseable manifest line', l };
    entries.push({ h: m[1], name: m[2] });
  }
  const byName = new Map<string, string[]>();
  for (const e of entries) { if (!byName.has(e.name)) byName.set(e.name, []); byName.get(e.name)!.push(e.h); }
  const dupNames = [...byName.entries()].filter(([n, hs]) => hs.length > 1);

  // ---- F2 set arithmetic ----
  const unhashed = [...listed.keys()].filter(n => !byName.has(n));
  const notListed = [...byName.keys()].filter(n => !listed.has(n));
  // categorize unhashed
  const zeroErr = unhashed.filter(n => listed.get(n) === 0 && n.endsWith('.err'));
  const zeroOther = unhashed.filter(n => listed.get(n) === 0 && !n.endsWith('.err'));
  const nonzero = unhashed.filter(n => (listed.get(n) as number) > 0);
  const extCount: Record<string, number> = {};
  for (const n of unhashed) { const e = n.split('.').pop() || '(none)'; extCount[e] = (extCount[e] || 0) + 1; }
  // duplicate-name conflict check (F3)
  const k18 = byName.get('k18cal.third.txt');
  // .err zero-byte total in snapshot (context)
  const allZeroErr = [...listed.keys()].filter(n => listed.get(n) === 0 && n.endsWith('.err'));
  const hashedZeroErr = allZeroErr.filter(n => byName.has(n));

  return {
    snapshot: { lines: snapLines.length, uniqueListed: listed.size },
    manifest: { entries: entries.length, uniqueNames: byName.size },
    f2: {
      listedButUnhashed: unhashed.length,
      hashedButNotListed: notListed,
      unhashedBreakdown: { zeroByteErr: zeroErr.length, zeroByteOther: zeroOther, nonzero: nonzero.map(n => n + ' ' + listed.get(n)) },
      unhashedByExt: extCount,
      context: { totalZeroByteErrInSnapshot: allZeroErr.length, zeroByteErrActuallyHashed: hashedZeroErr }
    },
    f3: { duplicateNames: dupNames.map(([n, hs]) => ({ name: n, hashes: hs, conflict: hs.length > 1 && new Set(hs).size > 1 })), k18calThird: k18 },
    fullUnhashedList: unhashed
  };
}
main();
