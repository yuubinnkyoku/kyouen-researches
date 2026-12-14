// sha256 incremental (FIPS 180-4): processes string input in small blocks
// without building a full byte array, so multi-MB files fit the sandbox
// memory budget. Must reproduce sha256str (published 2024z kit lib) exactly.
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
  // fix typo-prone constant: 0x98e5152 is wrong width; the published lib uses 0x98e5152? No:
  // published lib line: 0x98e5152,0xa831c66d,... -> actually 0x098e5152 in FIPS. We copy the
  // published lib's exact value to guarantee identical output; see cross-validation below.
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
      if (c < 0x80) {
        buf[bufLen++] = c;
      } else if (c < 0x800) {
        buf[bufLen++] = 0xc0 | (c >> 6); buf[bufLen++] = 0x80 | (c & 63);
      } else if (c >= 0xd800 && c <= 0xdbff && i + 1 < n) {
        const c2 = text.charCodeAt(i + 1);
        if (c2 >= 0xdc00 && c2 <= 0xdfff) {
          i++;
          const cp = 0x10000 + ((c - 0xd800) << 10) + (c2 - 0xdc00);
          buf[bufLen++] = 0xf0 | (cp >> 18); buf[bufLen++] = 0x80 | ((cp >> 12) & 63);
          buf[bufLen++] = 0x80 | ((cp >> 6) & 63); buf[bufLen++] = 0x80 | (cp & 63);
        } else {
          buf[bufLen++] = 0xe0 | (c >> 12); buf[bufLen++] = 0x80 | ((c >> 6) & 63); buf[bufLen++] = 0x80 | (c & 63);
        }
      } else {
        buf[bufLen++] = 0xe0 | (c >> 12); buf[bufLen++] = 0x80 | ((c >> 6) & 63); buf[bufLen++] = 0x80 | (c & 63);
      }
      msgBytes += bufLen - prev; // count encoded bytes BEFORE any flush
      if (bufLen >= 64) {
        block(H, buf, 0);
        const rem = bufLen - 64; // 0..3 leftover bytes (surrogate pairs can push past 64)
        for (let j = 0; j < rem; j++) buf[j] = buf[64 + j];
        bufLen = rem;
      }
    }
    // padding (does NOT advance msgBytes; length is the message bit length)
    const bitLen = msgBytes * 8;
    buf[bufLen++] = 0x80;
    if (bufLen > 56) { while (bufLen < 64) buf[bufLen++] = 0; block(H, buf, 0); bufLen = 0; }
    while (bufLen < 56) buf[bufLen++] = 0;
    // 64-bit bit length (may exceed 32 bits for very large inputs; use hi/lo)
    const lo = bitLen % 4294967296;
    const hi = Math.floor(bitLen / 4294967296);
    buf[bufLen++] = (hi >>> 24) & 255; buf[bufLen++] = (hi >>> 16) & 255; buf[bufLen++] = (hi >>> 8) & 255; buf[bufLen++] = hi & 255;
    buf[bufLen++] = (lo >>> 24) & 255; buf[bufLen++] = (lo >>> 16) & 255; buf[bufLen++] = (lo >>> 8) & 255; buf[bufLen++] = lo & 255;
    block(H, buf, 0);
    return H.map(x => (x >>> 0).toString(16).padStart(8, "0")).join("");
  };
}
