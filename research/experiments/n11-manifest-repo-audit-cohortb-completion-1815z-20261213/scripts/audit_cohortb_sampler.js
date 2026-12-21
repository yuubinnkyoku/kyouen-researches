// cohortB sampling audit runner v1 (pure JS -- executed via new Function from the loader)
// For the 2 giant livecheck kits (1000 / 470 pins): verify ALL non-input pins
// (README, scripts, output, verify, manifests) plus a deterministic ~20-pin sample
// of input/ raws, by direct fetch + sha256 (the same hash the main runner uses).
// State: /home/user/cohortB/sample-state.json  { queue: [kit...], started: {kit: {sel:[], todo:[], res:{}}}, results: [] }
// The loader appends "\n;return main();" -- do NOT call main() here.
var CAP = 38;
var DEADLINE_MS = 46000;
var callCount = 0;
var t0 = Date.now();
var EMPTY_SHA = 'e3b0c44298fc1c149afbf4c3fa995b7837af180d9018f62608e5d598acd037c9';

function utf8Bytes(str) {
  var b = [];
  for (var i0 = 0; i0 < str.length; i0++) {
    var c = str.charCodeAt(i0);
    if (c < 0x80) b.push(c);
    else if (c < 0x800) b.push(0xc0 | (c >> 6), 0x80 | (c & 63));
    else if (c >= 0xd800 && c <= 0xdbff) {
      var c2 = str.charCodeAt(i0 + 1);
      if (c2 >= 0xdc00 && c2 <= 0xdfff) {
        var cp = 0x10000 + ((c - 0xd800) << 10) + (c2 - 0xdc00);
        i0++;
        b.push(0xf0 | (cp >> 18), 0x80 | ((cp >> 12) & 63), 0x80 | ((cp >> 6) & 63), 0x80 | (cp & 63));
      } else b.push(0xef, 0xbf, 0xbd);
    } else if (c >= 0xdc00 && c <= 0xdfff) b.push(0xef, 0xbf, 0xbd);
    else b.push(0xe0 | (c >> 12), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63));
  }
  return b;
}
var K = [0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
  0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
  0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
  0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
  0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
  0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
  0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
  0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
function sha256Hex(bytes) {
  function rotr(x, n) { return (x >>> n) | (x << (32 - n)); }
  var l = bytes.length;
  var msg = bytes.slice(); msg.push(0x80);
  while (msg.length % 64 !== 56) msg.push(0);
  var bitLen = l * 8;
  var hi = Math.floor(bitLen / 4294967296);
  msg.push((hi >>> 24) & 255, (hi >>> 16) & 255, (hi >>> 8) & 255, hi & 255,
    (bitLen >>> 24) & 255, (bitLen >>> 16) & 255, (bitLen >>> 8) & 255, bitLen & 255);
  var H = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19];
  var w = new Array(64);
  for (var off = 0; off < msg.length; off += 64) {
    for (var t = 0; t < 16; t++) {
      var j = off + t * 4;
      w[t] = ((msg[j] << 24) | (msg[j + 1] << 16) | (msg[j + 2] << 8) | msg[j + 3]) | 0;
    }
    for (var t2 = 16; t2 < 64; t2++) {
      var s0 = rotr(w[t2 - 15], 7) ^ rotr(w[t2 - 15], 18) ^ (w[t2 - 15] >>> 3);
      var s1 = rotr(w[t2 - 2], 17) ^ rotr(w[t2 - 2], 19) ^ (w[t2 - 2] >>> 10);
      w[t2] = (w[t2 - 16] + s0 + w[t2 - 7] + s1) | 0;
    }
    var a = H[0], b = H[1], c = H[2], d = H[3], e = H[4], f = H[5], g = H[6], h = H[7];
    for (var t3 = 0; t3 < 64; t3++) {
      var S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25);
      var ch = (e & f) ^ (~e & g);
      var t1 = (h + S1 + ch + K[t3] + w[t3]) | 0;
      var S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22);
      var mj = (a & b) ^ (a & c) ^ (b & c);
      var t2b = (S0 + mj) | 0;
      h = g; g = f; f = e; e = (d + t1) | 0; d = c; c = b; b = a; a = (t1 + t2b) | 0;
    }
    H[0] = (H[0] + a) | 0; H[1] = (H[1] + b) | 0; H[2] = (H[2] + c) | 0; H[3] = (H[3] + d) | 0;
    H[4] = (H[4] + e) | 0; H[5] = (H[5] + f) | 0; H[6] = (H[6] + g) | 0; H[7] = (H[7] + h) | 0;
  }
  var out = '';
  for (var i1 = 0; i1 < 8; i1++) out += (H[i1] >>> 0).toString(16).padStart(8, '0');
  return out;
}
function extractText(obj) {
  var best = null;
  var stack = [obj];
  while (stack.length) {
    var o = stack.pop();
    if (o && typeof o === 'object') {
      if (typeof o.text === 'string' && typeof o.uri === 'string' && typeof o.mimeType === 'string') {
        if (best === null || o.text.length > best.length) best = o.text;
      }
      var ks = Object.keys(o);
      for (var i2 = 0; i2 < ks.length; i2++) stack.push(o[ks[i2]]);
    }
  }
  return best;
}
function fetchText(path) {
  callCount++;
  var attempt = 0;
  function tryOnce() {
    return tools.github_app.get_file_contents({ owner: 'yuubinnkyoku', repo: 'kyouen-researches', path: path }).then(function (r) {
      var t = extractText(r);
      if (t !== null) return { ok: true, text: t };
      return { ok: false, err: 'NO_TEXT_SHAPE' };
    }, function (e) {
      var msg = String((e && e.message) || e);
      if (/404|does not point|Not Found/i.test(msg)) return { ok: false, err: 'MISSING' };
      if (attempt >= 2) return { ok: false, err: 'ERR:' + msg.slice(0, 60) };
      attempt++;
      return tryOnce();
    });
  }
  return tryOnce();
}
async function readTextFile(path) {
  var text = '';
  var offset = 0;
  while (true) {
    var r = await tools.file_system.read_file({ path: path, offset: offset, limit: 4000 });
    text += r.content;
    if (!r.was_truncated) break;
    offset = r.next_offset;
  }
  return text;
}
function timeUp() { return (Date.now() - t0) > DEADLINE_MS || callCount >= CAP; }

async function main() {
  var st = JSON.parse(await readTextFile('/home/user/cohortB/sample-state.json'));
  var log = [];
  while (st.queue.length > 0 && !timeUp()) {
    var kit = st.queue[0];
    var base = 'research/experiments/' + kit;
    var entry = st.started[kit];
    if (!entry) {
      var manifestName = '';
      var manifestText = '';
      var names = ['MANIFEST-sha256', 'MANIFEST-sha256.txt'];
      for (var i6 = 0; i6 < names.length; i6++) {
        var r = await fetchText(base + '/' + names[i6]);
        if (r.ok) { manifestName = names[i6]; manifestText = r.text; break; }
      }
      if (!manifestName) {
        st.results.push({ kit: kit, error: 'NO-MANIFEST' });
        st.queue.shift();
        await tools.file_system.write_file({ path: '/home/user/cohortB/sample-state.json', content: JSON.stringify(st, null, 1) });
        log.push(kit + ' -> NO-MANIFEST');
        continue;
      }
      var pins = [];
      var lines = manifestText.split('\n');
      for (var j = 0; j < lines.length; j++) {
        var m = /^([0-9a-f]{64})\s+(?:\.\/)?(.+?)\s*$/.exec(lines[j].trim());
        if (m) pins.push({ pin: m[1], rel: m[2] });
      }
      // selection: all non-input pins + deterministic ~20 input pins
      var nonInput = [], inputPins = [];
      for (var p = 0; p < pins.length; p++) {
        if (pins[p].rel.indexOf('input/') === 0) inputPins.push(pins[p]); else nonInput.push(pins[p]);
      }
      var step = inputPins.length <= 20 ? 1 : Math.ceil(inputPins.length / 20);
      var sel = nonInput.slice();
      for (var q = 0; q < inputPins.length; q += step) sel.push(inputPins[q]);
      entry = { manifestName: manifestName, pinCount: pins.length, nonInputCount: nonInput.length, inputCount: inputPins.length, inputStep: step, sel: sel, todo: sel.slice(), res: {} };
      st.started[kit] = entry;
    }
    while (entry.todo.length > 0 && !timeUp()) {
      var batch = entry.todo.splice(0, 4);
      await Promise.all(batch.map(function (pin) {
        return fetchText(base + '/' + pin.rel).then(function (r) {
          if (!r.ok) { entry.res[pin.rel] = 'MISSING:' + r.err; return; }
          var h = sha256Hex(utf8Bytes(r.text));
          entry.res[pin.rel] = (h === pin.pin) ? 'OK' : ('MISMATCH:actual=' + h.slice(0, 12));
        });
      }));
      await tools.file_system.write_file({ path: '/home/user/cohortB/sample-state.json', content: JSON.stringify(st, null, 1) });
    }
    if (entry.todo.length === 0) {
      var ok = 0, miss = 0, mism = 0;
      var details = [];
      var rk = Object.keys(entry.res);
      for (var r2 = 0; r2 < rk.length; r2++) {
        var v = entry.res[rk[r2]];
        if (v === 'OK') ok++;
        else if (v.indexOf('MISMATCH') === 0) { mism++; details.push(v + ' ' + rk[r2]); }
        else { miss++; details.push(v + ' ' + rk[r2]); }
      }
      st.results.push({ kit: kit, manifestName: entry.manifestName, pinCount: entry.pinCount, nonInputCount: entry.nonInputCount, inputCount: entry.inputCount, inputStep: entry.inputStep, sampled: entry.sel.length, ok: ok, missing: miss, mismatch: mism, details: details });
      delete st.started[kit];
      st.queue.shift();
      await tools.file_system.write_file({ path: '/home/user/cohortB/sample-state.json', content: JSON.stringify(st, null, 1) });
      log.push(kit + ' SAMPLED sel=' + entry.sel.length + ' ok=' + ok + ' miss=' + miss + ' mism=' + mism);
    } else {
      log.push(kit + ' progress: ' + entry.todo.length + ' left');
      break;
    }
  }
  await tools.file_system.write_file({ path: '/home/user/cohortB/sample-state.json', content: JSON.stringify(st, null, 1) });
  var last = st.results.length ? st.results[st.results.length - 1] : null;
  return JSON.stringify({ calls: callCount, ms: Date.now() - t0, log: log, queueLeft: st.queue.length, results: st.results.length, last: last ? (last.error ? last.kit + ' ' + last.error : last.kit + ' sel=' + last.sampled + ' ok=' + last.ok + ' miss=' + last.missing + ' mism=' + last.mismatch) : '' });
}