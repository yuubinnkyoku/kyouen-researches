// pure-JS SHA-1 (FIPS 180-1), incremental over string input (UTF-8 encoded).
// Register update order in the round function (lesson from 0153z session):
//   e=d; d=c; c=rotl(b,30); b=a; a=t
function makeSha1Inc() {
  function rotl(x, n) { return ((x << n) | (x >>> (32 - n))) | 0; }
  function block(H, bytes, off) {
    const w = new Array(80);
    for (let i = 0; i < 16; i++) w[i] = ((bytes[off + i * 4] << 24) | (bytes[off + i * 4 + 1] << 16) | (bytes[off + i * 4 + 2] << 8) | bytes[off + i * 4 + 3]) | 0;
    for (let i = 16; i < 80; i++) w[i] = (rotl(w[i - 3] ^ w[i - 8] ^ w[i - 14] ^ w[i - 16], 1)) | 0;
    let a = H[0], b = H[1], c = H[2], d = H[3], e = H[4];
    for (let i = 0; i < 80; i++) {
      let f, k;
      if (i < 20) { f = ((b & c) | (~b & d)) | 0; k = 0x5a827999; }
      else if (i < 40) { f = (b ^ c ^ d) | 0; k = 0x6ed9eba1; }
      else if (i < 60) { f = ((b & c) | (b & d) | (c & d)) | 0; k = 0x8f1bbcdc; }
      else { f = (b ^ c ^ d) | 0; k = 0xca62c1d6; }
      const t = (rotl(a, 5) + f + e + k + w[i]) | 0;
      e = d; d = c; c = rotl(b, 30); b = a; a = t;
    }
    H[0] = (H[0] + a) | 0; H[1] = (H[1] + b) | 0; H[2] = (H[2] + c) | 0; H[3] = (H[3] + d) | 0; H[4] = (H[4] + e) | 0;
  }
  return function sha1inc(text) {
    const H = [0x67452301, 0xefcdab89, 0x98badcfe, 0x10325476, 0xc3d2e1f0];
    const buf = new Array(64);
    let bufLen = 0, msgBytes = 0;
    const n = text.length;
    for (let i = 0; i < n; i++) {
      const prev = bufLen;
      const c = text.charCodeAt(i);
      if (c < 0x80) buf[bufLen++] = c;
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
    const lo = bitLen % 4294967296, hi = Math.floor(bitLen / 4294967296);
    buf[bufLen++] = (hi >>> 24) & 255; buf[bufLen++] = (hi >>> 16) & 255; buf[bufLen++] = (hi >>> 8) & 255; buf[bufLen++] = hi & 255;
    buf[bufLen++] = (lo >>> 24) & 255; buf[bufLen++] = (lo >>> 16) & 255; buf[bufLen++] = (lo >>> 8) & 255; buf[bufLen++] = lo & 255;
    block(H, buf, 0);
    return H.map(x => (x >>> 0).toString(16).padStart(8, "0")).join("");
  };
}
