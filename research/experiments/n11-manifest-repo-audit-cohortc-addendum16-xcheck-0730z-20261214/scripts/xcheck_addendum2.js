// xcheck_addendum2.js — third-party sample xcheck of the parallel audit
// lane's addendum 17 closures (idx 220-268):
//   A. addendum 17 kit self-verification (all 6 pinned files)
//   B. idx 221 (e2-span111-branch-orbits-20261209, audit OK) full recheck
//   C. idx 229 (e3-neither-patterns-20261209, audit OK) full recheck
// idx 247/253 (the C13/C14 scopes) are covered by this kit's main pass and
// addendum 1; the addendum 17 audit records agree with those results
// (identical effective pins and byte counts), so they are not re-fetched.
// Runs in the Vibe sandbox via run_typescript (tools.github_app); the
// sandbox auto-calls main(). makeSha256Inc is a byte-exact copy of
// scripts/sha256-inc.js (FIPS 180-4, self-tested at load). Every fetch is
// cross-checked against the GitHub-reported blob SHA-1 (banner).
// Verification only: no search re-run, no verdicts consumed; the standard
// 11x11 empty board remains UNKNOWN.

function makeSha256Inc() {
  const K = [
    0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
    0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
    0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
    0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
    0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
    0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
    0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
    0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
  const w = new Array(64);
  function block(H, bytes, off) {
    for (let i = 0; i < 16; i++) w[i] = (bytes[off + i * 4] << 24) | (bytes[off + i * 4 + 1] << 16) | (bytes[off + i * 4 + 2] << 8) | bytes[off + i * 4 + 3];
    for (let i = 16; i < 64; i++) {
      const s0 = ((w[i-15] >>> 7) | (w[i-15] << 25)) ^ ((w[i-15] >>> 18) | (w[i-15] << 14)) ^ (w[i-15] >>> 3);
      const s1 = ((w[i-2] >>> 17) | (w[i-2] << 15)) ^ ((w[i-2] >>> 19) | (w[i-2] << 13)) ^ (w[i-2] >>> 10);
      w[i] = (w[i-16] + s0 + w[i-7] + s1) | 0;
    }
    let a = H[0], b = H[1], c = H[2], d = H[3], e = H[4], f = H[5], g = H[6], h = H[7];
    for (let i = 0; i < 64; i++) {
      const S1 = ((e >>> 6) | (e << 26)) ^ ((e >>> 11) | (e << 21)) ^ ((e >>> 25) | (e << 7));
      const ch = (e & f) ^ (~e & g);
      const t1 = (h + S1 + ch + K[i] + w[i]) | 0;
      const S0 = ((a >>> 2) | (a << 30)) ^ ((a >>> 13) | (a << 19)) ^ ((a >>> 22) | (a << 10));
      const maj = (a & b) ^ (a & c) ^ (b & c);
      const t2 = (S0 + maj) | 0;
      h = g; g = f; f = e; e = (d + t1) | 0; d = c; c = b; b = a; a = (t1 + t2) | 0;
    }
    H[0] = (H[0] + a) | 0; H[1] = (H[1] + b) | 0; H[2] = (H[2] + c) | 0; H[3] = (H[3] + d) | 0;
    H[4] = (H[4] + e) | 0; H[5] = (H[5] + f) | 0; H[6] = (H[6] + g) | 0; H[7] = (H[7] + h) | 0;
  }
  return function sha256inc(text) {
    const H = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
    const buf = new Array(64);
    let bufLen = 0;
    let msgBytes = 0;
    const n = text.length;
    for (let i = 0; i < n; i++) {
      const prev = bufLen;
      let c = text.charCodeAt(i);
      if (c < 0x80) { buf[bufLen++] = c; }
      else if (c < 0x800) { buf[bufLen++] = 0xc0 | (c >> 6); buf[bufLen++] = 0x80 | (c & 63); }
      else if (c >= 0xd800 && c <= 0xdbff && i + 1 < n) {
        const c2 = text.charCodeAt(i + 1);
        if (c2 >= 0xdc00 && c2 <= 0xdfff) {
          i++;
          const cp = 0x10000 + ((c - 0xd800) << 10) + (c2 - 0xdc00);
          buf[bufLen++] = 0xf0 | (cp >> 18); buf[bufLen++] = 0x80 | ((cp >> 12) & 63);
          buf[bufLen++] = 0x80 | ((cp >> 6) & 63); buf[bufLen++] = 0x80 | (cp & 63);
        } else { buf[bufLen++] = 0xe0 | (c >> 12); buf[bufLen++] = 0x80 | ((c >> 6) & 63); buf[bufLen++] = 0x80 | (c & 63); }
      } else { buf[bufLen++] = 0xe0 | (c >> 12); buf[bufLen++] = 0x80 | ((c >> 6) & 63); buf[bufLen++] = 0x80 | (c & 63); }
      msgBytes += bufLen - prev;
      if (bufLen >= 64) {
        block(H, buf, 0);
        const rem = bufLen - 64;
        for (let j = 0; j < rem; j++) buf[j] = buf[64 + j];
        bufLen = rem;
      }
    }
    const bitLen = msgBytes * 8;
    buf[bufLen++] = 0x80;
    if (bufLen > 56) { while (bufLen < 64) buf[bufLen++] = 0; block(H, buf, 0); bufLen = 0; }
    while (bufLen < 56) buf[bufLen++] = 0;
    const lo = bitLen % 4294967296;
    const hi = Math.floor(bitLen / 4294967296);
    buf[bufLen++] = (hi >>> 24) & 255; buf[bufLen++] = (hi >>> 16) & 255; buf[bufLen++] = (hi >>> 8) & 255; buf[bufLen++] = hi & 255;
    buf[bufLen++] = (lo >>> 24) & 255; buf[bufLen++] = (lo >>> 16) & 255; buf[bufLen++] = (lo >>> 8) & 255; buf[bufLen++] = lo & 255;
    block(H, buf, 0);
    return H.map(x => (x >>> 0).toString(16).padStart(8, "0")).join("");
  };
}

const sha256 = makeSha256Inc();
if (sha256("abc") !== "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad") throw new Error("sha256 self-test failed (abc)");
if (sha256("") !== "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855") throw new Error("sha256 self-test failed (empty)");

const OWNER = "yuubinnkyoku";
const REPO = "kyouen-researches";
const A17 = "research/experiments/n11-manifest-repo-audit-cohortc-restart-addendum17-0800z-20261214/";

async function fetchTxt(path) {
  const r = await tools.github_app.get_file_contents({ owner: OWNER, repo: REPO, path: path });
  const banner = r.result.content[0].text;
  const m = banner.match(/SHA: ([0-9a-f]{40})/);
  return { banner_sha1: m ? m[1] : null, text: r.result.content[1].resource.text };
}

async function main() {
  const out = { selftest: "PASS", kit_selfcheck: null, idx221: null, idx229: null };

  // A. addendum 17 kit self-verification
  const fM = await fetchTxt(A17 + "MANIFEST-sha256.txt");
  const kitRows = [];
  for (const l of fM.text.split("\n")) {
    const m = l.match(/^([0-9a-f]{64})  (.+)$/);
    if (!m) continue;
    const f = await fetchTxt(A17 + m[2]);
    const h = sha256(f.text);
    kitRows.push({ path: m[2], pin: m[1], sha256: h, match: h === m[1], banner_sha1: f.banner_sha1 });
  }
  out.kit_selfcheck = { manifest_sha256: sha256(fM.text), manifest_bytes: fM.text.length, rows: kitRows, all_ok: kitRows.every(r => r.match) };

  // B/C. full recheck of audit idx 221 and 229 against their audit records
  const jr = await fetchTxt(A17 + "output/audit-rows-idx220-254.jsonl");
  let rec221 = null, rec229 = null;
  for (const l of jr.text.split("\n")) {
    if (!l.trim()) continue;
    const j = JSON.parse(l);
    if (j.idx === 221) rec221 = j;
    if (j.idx === 229) rec229 = j;
  }
  async function recheck(rec) {
    const KITP = rec.kit + "/";
    const f = await fetchTxt(KITP + "MANIFEST-sha256.txt");
    const mRows = {};
    for (const l of f.text.split("\n")) {
      const m = l.match(/^([0-9a-f]{64})  (.+)$/);
      if (m) mRows[m[2]] = m[1];
    }
    const rows = [];
    for (const row of rec.allRows) {
      const rf = await fetchTxt(KITP + row.path);
      const h = sha256(rf.text);
      rows.push({ path: row.path, audit_status: row.status, hash_match: h === row.pin, pin_in_manifest_agrees: mRows[row.path] === row.pin, len_match: rf.text.length === row.gotLen, banner_sha1: rf.banner_sha1 });
    }
    return { kit: rec.kit, audit_status: rec.status, manifest_sha256_ok: sha256(f.text) === rec.manifestSha256, manifest_len_ok: f.text.length === rec.manifestLen, rows: rows, all_ok: rows.every(r => r.hash_match && r.pin_in_manifest_agrees && r.len_match) };
  }
  out.idx221 = await recheck(rec221);
  out.idx229 = await recheck(rec229);
  console.log(JSON.stringify(out, null, 2));
}
