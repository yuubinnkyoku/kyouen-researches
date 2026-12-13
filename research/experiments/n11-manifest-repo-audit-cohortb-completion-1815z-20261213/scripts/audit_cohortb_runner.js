// cohortB audit runner v3.3 (pure JS -- executed via new Function from the loader)
// Files: /home/user/cohortB/state.json (queue/started/results), /home/user/cohortB/map.txt (gitSHA -> sha256)
// v3: incremental map save per batch, wall-clock guard, resumable dir listing (dirsTodo),
//     FETCHFAIL retry-once semantics, map moved out of state.json, tiny return value.
// v3.1: directory listings return a BARE ARRAY (r.result does not exist) -- handled.
// v3.2: ../-escaping pin paths normalized (normJoin) for dir listing and fetch.
// v3.3: ../-escaping pins verified by DIRECT FETCH (dir listings are capped at 1000
//       entries, e.g. research/log), classified from entry.escResults.
// The loader appends "\n;return main();" -- do NOT call main() here.
var CAP = 40;
var BATCH = 6;
var DEADLINE_MS = 46000;
var callCount = 0;
var t0 = Date.now();
var map = {};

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
var EMPTY_SHA = 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855';
if (sha256Hex(utf8Bytes('')) !== EMPTY_SHA) throw new Error('selftest1');
if (sha256Hex(utf8Bytes('abc')) !== 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad') throw new Error('selftest2');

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
function listDir(path) {
  callCount++;
  return tools.github_app.get_file_contents({ owner: 'yuubinnkyoku', repo: 'kyouen-researches', path: path, fields: ['name', 'sha', 'size', 'type'] }).then(function (r) {
    // v3.1: directory listings return a BARE ARRAY (Array.isArray(r) === true);
    // r.result does not exist. Handle both shapes defensively.
    var arr = Array.isArray(r) ? r : (r.result || []);
    var m = {};
    for (var i3 = 0; i3 < arr.length; i3++) {
      var f = arr[i3];
      if (f && f.type === 'file') m[f.name] = [f.sha, f.size];
    }
    return { ok: true, entries: m };
  }, function (e) {
    var msg = String((e && e.message) || e);
    return { ok: false, err: /404|does not point|Not Found/i.test(msg) ? 'MISSING' : 'ERR:' + msg.slice(0, 60) };
  });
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
async function readState() {
  return JSON.parse(await readTextFile('/home/user/cohortB/state.json'));
}
async function readMap() {
  try {
    var t = await readTextFile('/home/user/cohortB/map.txt');
    var m = {};
    var lines = t.split('\n');
    for (var i4 = 0; i4 < lines.length; i4++) {
      var ln = lines[i4].trim();
      if (!ln) continue;
      var sp = ln.indexOf(' ');
      if (sp > 0) m[ln.slice(0, sp)] = ln.slice(sp + 1);
    }
    return m;
  } catch (e) { return {}; }
}
async function saveMap() {
  var keys = Object.keys(map);
  var parts = [];
  for (var i5 = 0; i5 < keys.length; i5++) parts.push(keys[i5] + ' ' + map[keys[i5]]);
  await tools.file_system.write_file({ path: '/home/user/cohortB/map.txt', content: parts.join('\n') });
}
async function saveState(st) {
  await tools.file_system.write_file({ path: '/home/user/cohortB/state.json', content: JSON.stringify(st, null, 1) });
}
function timeUp() { return (Date.now() - t0) > DEADLINE_MS || callCount >= CAP; }

// v3.2: resolve a kit-relative path (may contain ../ escapes) to a repo-relative path
function normJoin(a, b) {
  var parts = (a + '/' + b).split('/');
  var st = [];
  for (var pi = 0; pi < parts.length; pi++) {
    var seg = parts[pi];
    if (seg === '' || seg === '.') continue;
    if (seg === '..') st.pop(); else st.push(seg);
  }
  return st.join('/');
}
async function ensureKit(st, kit) {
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
    if (!manifestName) return { error: 'NO-MANIFEST' };
    var pins = [];
    var lines = manifestText.split('\n');
    var pendComments = [];
    for (var j = 0; j < lines.length; j++) {
      var tl = lines[j].trim();
      if (tl === '') { pendComments = []; continue; }
      if (tl.indexOf('#') === 0) { pendComments.push(tl); continue; }
      var m = /^([0-9a-f]{64})\s+(?:\.\/)?(.+?)\s*$/.exec(tl);
      if (m) {
        // v3.4: a pin whose manifest comment block (since the last blank line)
        // discloses non-republication ("NOT republished here" / "regenerable" /
        // "external input pins") is an EXTERNAL pin by the repo's own convention.
        // The comment block covers every pin line until the next blank line.
        var ext = false;
        for (var cj = 0; cj < pendComments.length; cj++) {
          if (/not .*republished|regenerable|regenerate by|external input pins/i.test(pendComments[cj])) { ext = true; break; }
        }
        pins.push({ pin: m[1], rel: m[2], ext: ext });
      } else {
        pendComments = [];
      }
    }
    // v3.2: normalize ../-escaping pin paths (e.g. ../../../research/log/x.md)
    // v3.3: pins whose rel contains ../ escape the kit dir; directory listing of the
    // target dir can be capped (research/log returns only the first 1000 entries),
    // so these pins are verified by DIRECT FETCH of the normalized repo path instead.
    var dirSet = { '': '' };
    var escList = [];
    for (var p = 0; p < pins.length; p++) {
      var rel = pins[p].rel;
      if (rel.indexOf('../') >= 0) { escList.push(rel); continue; }
      var idx = rel.lastIndexOf('/');
      var d = idx >= 0 ? rel.slice(0, idx) : '';
      dirSet[d] = normJoin(base, d);
    }
    var dirsTodo = Object.keys(dirSet).sort();
    entry = { manifestName: manifestName, pins: pins, tree: {}, dirFail: [], dirsTodo: dirsTodo, dirMap: dirSet, escList: escList, escResults: {}, escTodo: escList.slice(), pending: null };
    st.started[kit] = entry;
  }
  if (entry.dirsTodo === undefined) entry.dirsTodo = [];
  if (entry.pending === undefined) entry.pending = null;
  if (entry.escList === undefined) { entry.escList = []; entry.escResults = {}; entry.escTodo = []; }
  if (entry.escTodo === undefined) entry.escTodo = entry.escList.slice();
  if (entry.dirMap === undefined) {
    // v3.2: legacy entry (pre-normalization) or resume: rebuild dirMap
    var dm = { '': '' };
    for (var p2 = 0; p2 < entry.pins.length; p2++) {
      var rel2b = entry.pins[p2].rel;
      var idx2 = rel2b.lastIndexOf('/');
      var dd = idx2 >= 0 ? rel2b.slice(0, idx2) : '';
      dm[dd] = normJoin(base, dd);
    }
    entry.dirMap = dm;
  }
  while (entry.dirsTodo.length > 0 && !timeUp()) {
    var d = entry.dirsTodo.shift();
    var dpath = entry.dirMap[d];
    var lr = await listDir(dpath === '' ? base : dpath);
    if (lr.ok) {
      for (var name in lr.entries) {
        var rel2 = (d ? d + '/' : '') + name;
        if (entry.tree[rel2] === undefined) entry.tree[rel2] = lr.entries[name];
      }
    } else {
      entry.dirFail.push(d + ':' + lr.err);
    }
  }
  if (entry.dirsTodo.length > 0) return 'deferred';
  // v3.3: direct-fetch verification of ../-escaping pins (dir listings can be capped)
  while (entry.escTodo.length > 0 && !timeUp()) {
    var erel = entry.escTodo.shift();
    var epin = '';
    for (var q0 = 0; q0 < entry.pins.length; q0++) if (entry.pins[q0].rel === erel) epin = entry.pins[q0].pin;
    var ef = await fetchText(normJoin(base, erel));
    if (!ef.ok) entry.escResults[erel] = 'MISSING:' + ef.err;
    else {
      var eh = sha256Hex(utf8Bytes(ef.text));
      entry.escResults[erel] = (eh === epin) ? 'OK' : ('MISMATCH:actual=' + eh.slice(0, 12));
    }
  }
  if (entry.escTodo.length > 0) return 'deferred';
  // v3.1: guard against silently-empty listings (transient API shape/empty result)
  var matched = 0;
  for (var i9 = 0; i9 < entry.pins.length; i9++) if (entry.tree[entry.pins[i9].rel]) matched++;
  if (matched === 0 && entry.pins.length > 0 && entry.dirFail.length === 0 && entry.escList.length === 0) entry.dirFail.push('EMPTY_TREE_SUSPECT');
  if (entry.pending === null) {
    var pending = [];
    var seen = {};
    for (var q = 0; q < entry.pins.length; q++) {
      var pin = entry.pins[q];
      var info = entry.tree[pin.rel];
      if (!info) continue;
      if (pin.pin === EMPTY_SHA && info[1] === 0) { map[info[0]] = EMPTY_SHA; continue; }
      var known = map[info[0]];
      if (known !== undefined && known.indexOf('FETCHFAIL:') !== 0) continue;
      if (seen[info[0]]) continue;
      seen[info[0]] = 1;
      pending.push({ g: info[0], rel: pin.rel });
    }
    entry.pending = pending;
  }
  return true;
}
function classify(entry) {
  var ok = 0, missing = 0, mismatch = 0, unverified = 0, external = 0;
  var details = [];
  for (var i7 = 0; i7 < entry.pins.length; i7++) {
    var p = entry.pins[i7];
    // v3.3: ../-escaping pins are classified from escResults (direct fetch)
    if (p.rel.indexOf('../') >= 0 && entry.escResults && entry.escResults[p.rel] !== undefined) {
      var ev = entry.escResults[p.rel];
      if (ev === 'OK') ok++;
      else if (ev.indexOf('MISMATCH') === 0) { mismatch++; details.push('ESC-' + ev + ' ' + p.rel); }
      else { missing++; details.push('ESC-' + ev + ' ' + p.rel); }
      continue;
    }
    var info = entry.tree[p.rel];
    if (!info) {
      if (p.ext) { external++; details.push('EXTERNAL ' + p.rel); }
      else if (entry.dirFail.indexOf('EMPTY_TREE_SUSPECT') >= 0) { unverified++; details.push('NOTREE ' + p.rel); }
      else { missing++; details.push('MISSING ' + p.rel); }
      continue;
    }
    if (p.pin === EMPTY_SHA && info[1] === 0) { ok++; continue; }
    var known = map[info[0]];
    if (known === undefined) { unverified++; details.push('UNVERIFIED ' + p.rel); continue; }
    if (known.indexOf('FETCHFAIL') === 0) { unverified++; details.push(known.slice(0, 20) + ' ' + p.rel); continue; }
    if (known === p.pin) ok++;
    else { mismatch++; details.push('MISMATCH ' + p.rel + ' pin=' + p.pin.slice(0, 12) + ' actual=' + known.slice(0, 12)); }
  }
  return { ok: ok, missing: missing, mismatch: mismatch, unverified: unverified, external: external, details: details };
}
async function main() {
  var st = await readState();
  var m = await readMap();
  var mk = Object.keys(m);
  for (var i8 = 0; i8 < mk.length; i8++) if (map[mk[i8]] === undefined) map[mk[i8]] = m[mk[i8]];
  if (st.map) {
    var sk = Object.keys(st.map);
    for (var j2 = 0; j2 < sk.length; j2++) if (map[sk[j2]] === undefined) map[sk[j2]] = st.map[sk[j2]];
    delete st.map;
  }
  var log = [];
  while (st.queue.length > 0 && !timeUp()) {
    var kit = st.queue[0];
    var res = await ensureKit(st, kit);
    if (res && res.error) {
      st.results.push({ kit: kit, error: res.error });
      st.queue.shift();
      await saveState(st); await saveMap();
      log.push(kit + ' -> ' + res.error);
      continue;
    }
    if (res === 'deferred') { log.push(kit + ' deferred'); break; }
    var entry = st.started[kit];
    while (entry.pending.length > 0 && !timeUp()) {
      var batch = entry.pending.splice(0, BATCH);
      var todo = [];
      for (var b = 0; b < batch.length; b++) {
        var v = map[batch[b].g];
        if (v === undefined || v.indexOf('FETCHFAIL:') === 0) todo.push(batch[b]);
      }
      if (todo.length > 0) {
        await Promise.all(todo.map(function (nf) {
          return fetchText(normJoin('research/experiments/' + kit, nf.rel)).then(function (r) {
            if (!r.ok) {
              var prev = map[nf.g];
              map[nf.g] = (prev && prev.indexOf('FETCHFAIL:') === 0) ? ('FETCHFAIL2:' + r.err) : ('FETCHFAIL:' + r.err);
              return;
            }
            map[nf.g] = sha256Hex(utf8Bytes(r.text));
          });
        }));
      }
      await saveMap();
    }
    if (entry.pending.length === 0) {
      var cls = classify(entry);
      st.results.push({ kit: kit, manifestName: entry.manifestName, pinCount: entry.pins.length, ok: cls.ok, missing: cls.missing, mismatch: cls.mismatch, unverified: cls.unverified, external: cls.external, details: cls.details, dirFail: entry.dirFail });
      delete st.started[kit];
      st.queue.shift();
      await saveState(st);
      log.push(kit + ' DONE ok=' + cls.ok + ' miss=' + cls.missing + ' mism=' + cls.mismatch + ' unver=' + cls.unverified + ' ext=' + cls.external);
    } else {
      log.push(kit + ' progress: ' + entry.pending.length + ' left');
      break;
    }
  }
  await saveState(st);
  await saveMap();
  var last = st.results.length ? st.results[st.results.length - 1] : null;
  return JSON.stringify({ calls: callCount, ms: Date.now() - t0, log: log, queueLeft: st.queue.length, results: st.results.length, mapSize: Object.keys(map).length, last: last ? (last.error ? last.kit + ' ' + last.error : last.kit + ' ok=' + last.ok + ' miss=' + last.missing + ' mism=' + last.mismatch + ' unver=' + last.unverified + ' ext=' + (last.external || 0)) : '' });
}