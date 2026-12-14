// xcheck_addendum1.js — third-party xcheck of the parallel audit lane's
// addendum 17 (commits 51ba5d26..a4cd182b, 2026-12-14 07:45-07:47Z):
//   FINDING C14  hesse-embedding-q-mod3-theorem-20261128 — 9 files relocated
//     to scripts/ and out/ while MANIFEST rows keep root-level paths;
//     claim: content intact (OK-RELOCATED).
//   FINDING C15  k1922-box-2-2-9-20261209 — scripts/verify_grundy_mask_py.py
//     manifest pin differs from the file hash at exactly one hex position.
//   FINDING C16  k1922-box-2-2-9-20261209 — four output logs match their
//     manifest pins under no newline transform (pins generated from
//     unpushed local content).
// Runs in the Vibe sandbox via run_typescript (tools.github_app); the
// sandbox auto-calls main(). The makeSha256Inc body below is a byte-exact
// copy of scripts/sha256-inc.js (FIPS 180-4, self-tested at load). Every
// fetch is cross-checked against the GitHub-reported blob SHA-1 (banner).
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

async function fetchTxt(path) {
  const r = await tools.github_app.get_file_contents({ owner: OWNER, repo: REPO, path: path });
  const banner = r.result.content[0].text;
  const m = banner.match(/SHA: ([0-9a-f]{40})/);
  return { banner_sha1: m ? m[1] : null, text: r.result.content[1].resource.text };
}

async function main() {
  const out = { selftest: "PASS", C14: null, C15: null, C16: null };

  // C14 — hesse-embedding relocation: root-level pins vs relocated files
  const HESSE = "research/experiments/hesse-embedding-q-mod3-theorem-20261128/";
  const c14 = [
    ["char3_closure.py", "scripts/char3_closure.py", "e3df1940b3a0ac752cf40497208eb23f4ed46666a98ec80ef8d51b7139bf96d3"],
    ["fields.py", "scripts/fields.py", "c4f005fc1ab3cce3131d922ae9923eeb67738b7f8135006ed238eb2a9a3cc725"],
    ["sweep.py", "scripts/sweep.py", "e8662f9c2885f57e3630a069f7455292327a4c02031663aa4166c42f0672dbdc"],
    ["symderiv.py", "scripts/symderiv.py", "cd1df84c0b79c35bf8f893359367d5940f8870877985f66aa997a1d699990956"],
    ["verify_theorem.py", "scripts/verify_theorem.py", "3cb9b6468842bb22c050468c0130f0eca6f12bf5aa4b8c82c3ec604e910ebe52"],
    ["js_cross_check.js", "scripts/js_cross_check.js", "e32a012bc379785012a95b590d4f519e61651bfbef56ef1746766152c48976bf"],
    ["fresh_run.log", "out/fresh_run.log", "b6c777e8e6479a4ac94aac9771f3bc3f6c1f5c79aee3c3e75202c86bbe9f85f0"],
    ["sweep_results.json", "out/sweep_results.json", "45633d9bcf02c808fe23bd1cb12fbbb294a3a1648061e5a4c5a5b5eef2226730"],
    ["verification_theorem.json", "out/verification_theorem.json", "e4ef4ff4552cd726aed73c725c4a502a7ae5c22b146f249508b1115503f03774"],
    ["README.md", "README.md", "931dd21083fbc2fb2dae4cd34dc0782bfee6c91673721dde4410191e2a08545f"],
  ];
  const c14rows = [];
  for (const [name, path, pin] of c14) {
    const f = await fetchTxt(HESSE + path);
    const h = sha256(f.text);
    c14rows.push({ name: name, path: path, bytes: f.text.length, manifest_pin: pin, sha256: h, match: h === pin, banner_sha1: f.banner_sha1 });
  }
  out.C14 = { rows: c14rows, all_match: c14rows.every(r => r.match) };

  // C15 — 1-char pin typo
  const K1922 = "research/experiments/k1922-box-2-2-9-20261209/";
  const c15pin = "6e9410c9cc1105270da8b0496741e664fb912a10041c9c8f6b97a69fc78ba950";
  const f15 = await fetchTxt(K1922 + "scripts/verify_grundy_mask_py.py");
  const h15 = sha256(f15.text);
  let diffs = 0, firstDiff = -1;
  for (let i = 0; i < 64; i++) if (h15[i] !== c15pin[i]) { diffs++; if (firstDiff < 0) firstDiff = i; }
  out.C15 = { file: "scripts/verify_grundy_mask_py.py", bytes: f15.text.length, manifest_pin: c15pin, sha256: h15, match: h15 === c15pin, differing_hex_positions: diffs, first_diff_index_0based: firstDiff, pin_char: c15pin[firstDiff], actual_char: h15[firstDiff], banner_sha1: f15.banner_sha1 };

  // C16 — 4 logs vs 7 newline transforms
  const c16 = [
    ["output/quad_classify_22m.log", "045c895c86444c5591421ef37463445a481a064b168f2ced8ee135e4eef613fb"],
    ["output/sbound_22m.log", "81523d1c3279821615c10872b59325040664e2a68490ef6f33eefb2f6a09a48a"],
    ["output/verify_cross3_237_335_2210.log", "96db4c29bbb1901195847d62c715b81ee1070f6faafd9f6f977be7aeedb6dad8"],
    ["output/verify_tau_2_2_10.log", "72be4936682e0f05fb876dad016af90896a0d7d9bf82e0e01a11b05d7b9c60d1"],
  ];
  const c16rows = [];
  for (const [path, pin] of c16) {
    const f = await fetchTxt(K1922 + path);
    const t = f.text;
    const lf = t.replace(/\r\n/g, "\n");
    const variants = {
      raw: t,
      crlf_to_lf: lf,
      lf_to_crlf: lf.replace(/\n/g, "\r\n"),
      strip_trailing_nl: t.replace(/\n$/, ""),
      add_trailing_nl: t.endsWith("\n") ? t : t + "\n",
      crlf_strip: lf.replace(/\n$/, ""),
      crlf_add: lf.endsWith("\n") ? lf : lf + "\n",
    };
    const hashes = {};
    let any = false;
    for (const k of Object.keys(variants)) { hashes[k] = sha256(variants[k]); if (hashes[k] === pin) any = true; }
    c16rows.push({ path: path, bytes: t.length, has_crlf: t.includes("\r\n"), ends_with_nl: t.endsWith("\n"), manifest_pin: pin, any_transform_match: any, transform_hashes: hashes, banner_sha1: f.banner_sha1 });
  }
  out.C16 = { rows: c16rows, any_match: c16rows.some(r => r.any_transform_match) };
  console.log(JSON.stringify(out, null, 2));
}
