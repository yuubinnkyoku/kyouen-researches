// n11audit6 runner v5: per-row persisted, single-worker, gateway-rate-limit friendly.
// Derived from the published runner4 (addendum-8 kit) with these changes:
//  - sha256 via incremental hasher (sha256-inc.js, cross-validated against the
//    published sha256str on 20 vectors incl. FIPS/CRLF/surrogates): multi-MB rows
//    no longer blow the 16MiB program limit
//  - per-row key is (path + ":" + pin), fixing RUNNER-EDGE-1 duplicate-path key clashes
//  - '*'-prefixed paths (VARIANT-D/D2) are recorded VARIANT-D-DEFERRED with 0 fetches
//    (kitDir + '/' + '*...' always 404s; the variant verifiers own those rows)
//  - too-large responses (>1MB display limit) are recorded TOOLARGE with the git blob
//    SHA from the banner, instead of a transient error
// Everything else (parseManifest, mcache, per-row persistence, finalize) is verbatim
// runner4 logic.
const EMPTY_SHA = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855";

function extractText(r) {
  const scan = (o, d) => {
    if (d > 4 || o === null || typeof o !== "object") return null;
    if (Array.isArray(o)) { let best = null; for (const c of o) { const t = scan(c, d + 1); if (t !== null) best = t; } return best; }
    if (o.resource && typeof o.resource.text === "string") return o.resource.text;
    let best = null;
    for (const k of Object.keys(o)) { if (k === "result" || k === "content") { const t = scan(o[k], d + 1); if (t !== null) best = t; } }
    return best;
  };
  const t = scan(r, 0);
  if (t !== null) return t;
  if (typeof r === "string") return r;
  return null;
}

async function fetchRaw(tools, path) {
  try {
    const r = await tools.github_app.get_file_contents({ owner: "yuubinnkyoku", repo: "kyouen-researches", path });
    const arr = (r && r.result && r.result.content) || [];
    let banner = "";
    for (const it of arr) { if (it && typeof it.text === "string" && !it.resource) banner += it.text + "\n"; }
    const res = arr.find(x => x && x.resource && typeof x.resource.text === "string");
    if (res) return { ok: true, text: res.resource.text };
    const tlM = banner.match(/too large to display \((\d+) bytes\)/);
    if (tlM) {
      const shaM = banner.match(/SHA: ([0-9a-f]{40})/);
      return { ok: false, toolarge: true, bytes: parseInt(tlM[1], 10), blobSha: shaM ? shaM[1] : null, error: "too-large" };
    }
    return { ok: false, missing: false, transient: true, error: "no-text " + banner.slice(0, 100) };
  } catch (e) {
    const msg = String((e && e.message) || e);
    if (/does not point to a file|does not exist|not found|no such file/i.test(msg)) return { ok: false, missing: true, error: msg };
    if (/rate limit/i.test(msg)) return { ok: false, ratelimited: true, error: msg };
    if (/too large|exceeds|memory limit/i.test(msg)) return { ok: false, toolarge: true, error: msg };
    return { ok: false, transient: true, error: msg };
  }
}

function normPath(p) { return String(p).replace(/^\.\//, ""); }

function parseManifest(text) {
  const rows = [];
  const trimmed = text.trim();
  if (trimmed.startsWith("{") || trimmed.startsWith("[")) {
    try {
      const j = JSON.parse(trimmed);
      const arr = Array.isArray(j) ? j : (Array.isArray(j.entries) ? j.entries : (Array.isArray(j.files) ? j.files : null));
      if (arr) {
        for (const it of arr) {
          if (it && typeof it.path === "string") rows.push({ fmt: "json", path: normPath(it.path), pin: String(it.sha256 || it.sha || it.hash || "").toLowerCase(), pin2: null, size: (it.size !== undefined ? it.size : null), pinonly: false, annotated: false });
          else rows.push({ fmt: "unparsed", unparsed: JSON.stringify(it).slice(0, 200) });
        }
        return { rows, badjson: false };
      }
    } catch (e) {}
    return { rows: [], badjson: true };
  }
  for (const rawLine of text.split("\n")) {
    const line = rawLine.replace(/\r$/, "");
    if (!line.trim() || line.trim().startsWith("#")) continue;
    let annotated = false, pinonly = false, work = line;
    const annM = line.match(/\s{2,}\((.+)\)\s*$/);
    if (annM) {
      annotated = true;
      if (/UNPUBLISHED|NOT republished|pin only/i.test(annM[1])) pinonly = true;
      work = line.slice(0, line.length - annM[0].length);
    } else {
      const pinM = line.match(/\s{2,}\(UNPUBLISHED[^)]*\)\s*$/i);
      if (pinM) { pinonly = true; annotated = true; work = line.slice(0, line.length - pinM[0].length); }
    }
    const toks = work.trim().split(/\s+/);
    let pin = null, pin2 = null, size = null, pi = 0;
    if (toks.length && /^[0-9a-f]{64}$/i.test(toks[0])) { pin = toks[0].toLowerCase(); pi = 1; }
    else { rows.push({ fmt: "unparsed", unparsed: line.slice(0, 200) }); continue; }
    if (pi < toks.length && /^[0-9a-f]{64}$/i.test(toks[pi])) { pin2 = toks[pi].toLowerCase(); pi++; }
    else if (pi < toks.length && /^\d+$/.test(toks[pi])) { size = parseInt(toks[pi], 10); pi++; }
    if (pi < toks.length && /^[0-9a-f]{40}$/i.test(toks[pi])) pi++;
    else if (pi < toks.length && /^\d+$/.test(toks[pi])) { size = parseInt(toks[pi], 10); pi++; }
    const path = normPath(toks.slice(pi).join(" "));
    if (!path) { rows.push({ fmt: "unparsed", unparsed: line.slice(0, 200) }); continue; }
    rows.push({ fmt: "line", path, pin, pin2, size, pinonly, annotated });
  }
  return { rows, badjson: false };
}

async function wr(tools, p, c) { await tools.file_system.write_file({ path: p, content: c }); }

async function mainBatch(tools, opts) {
  const o = opts || {};
  const maxRows = o.maxRows || 14;
  const maxFetches = o.maxFetches || 14;
  const BASE = "/home/user/n11audit6";
  const incSrc = (await rd(tools, BASE + "/sha256-inc.js", null));
  if (!incSrc) return { error: "sha256-inc.js missing" };
  const makeInc = new Function(incSrc + "\nreturn makeSha256Inc;")();
  const shaOf = makeInc();
  const wl = (await rd(tools, BASE + "/cc-worklist.tsv", "")).split("\n").filter(Boolean);
  const doneSet = new Set((await rd(tools, BASE + "/cc-done.txt", "")).split("\n").filter(Boolean));
  const heavyList = (await rd(tools, BASE + "/cc-heavy.txt", "")).split("\n").filter(Boolean);
  const heavySet = new Set(heavyList);

  let idx = -1;
  for (let i = 0; i < wl.length; i++) { if (!doneSet.has(String(i))) { idx = i; break; } }
  if (idx < 0) return { complete: true, summary: { doneEntries: doneSet.size, totalEntries: wl.length } };

  const summary = { doneEntries: doneSet.size, totalEntries: wl.length, worked: [] };
  let fetches = 0;

  while (idx < wl.length && fetches < maxFetches) {
    if (doneSet.has(String(idx))) { idx++; continue; }
    const mpath = wl[idx];
    if (heavySet.has(mpath)) { idx++; continue; }
    const kitDir = mpath.slice(0, mpath.lastIndexOf("/"));
    const kind = mpath.slice(mpath.lastIndexOf("/") + 1);
    const id = String(idx).padStart(4, "0");

    let mcache = null;
    const mraw = await rd(tools, BASE + "/cc-mcache/" + id + ".json", null, true);
    if (mraw) { try { mcache = JSON.parse(mraw); } catch (e) {} }
    if (!mcache) {
      if (fetches >= maxFetches) { summary.note = "budget stop before manifest fetch " + mpath; break; }
      const mf = await fetchRaw(tools, mpath);
      fetches++;
      if (!mf.ok && (mf.missing || mf.toolarge)) {
        const res = { idx, manifest: mpath, kit: kitDir, status: mf.toolarge ? "MANIFEST-TOOLARGE" : "MANIFEST-MISSING", counts: {}, allRows: [] };
        await wr(tools, BASE + "/cc-results/" + id + "-final.json", JSON.stringify(res));
        doneSet.add(String(idx));
        await wr(tools, BASE + "/cc-done.txt", [...doneSet].sort((a, b) => +a - +b).join("\n") + "\n");
        summary.worked.push({ idx, status: res.status });
        idx++;
        continue;
      }
      if (!mf.ok) { summary.note = "manifest fetch failed: " + (mf.error || "").slice(0, 100); break; }
      const parsed = parseManifest(mf.text);
      mcache = { idx, manifest: mpath, kit: kitDir, kind, manifestSha256: shaOf(mf.text), manifestLen: mf.text.length, badjson: parsed.badjson, rows: parsed.rows };
      await wr(tools, BASE + "/cc-mcache/" + id + ".json", JSON.stringify(mcache));
    }
    if (mcache.badjson) {
      const res = { idx, manifest: mpath, kit: kitDir, kind, manifestSha256: mcache.manifestSha256, status: "MANIFEST-BADJSON", counts: {}, allRows: [] };
      await wr(tools, BASE + "/cc-results/" + id + "-final.json", JSON.stringify(res));
      doneSet.add(String(idx));
      await wr(tools, BASE + "/cc-done.txt", [...doneSet].sort((a, b) => +a - +b).join("\n") + "\n");
      summary.worked.push({ idx, status: "MANIFEST-BADJSON" });
      idx++;
      continue;
    }
    const isHeavy = mcache.rows.some((r) => r && typeof r.path === "string" && /\.cache$/i.test(r.path));
    if (isHeavy) {
      if (!heavySet.has(mpath)) { heavySet.add(mpath); await wr(tools, BASE + "/cc-heavy.txt", [...heavySet].join("\n") + "\n"); }
      summary.worked.push({ idx, status: "DEFERRED-HEAVY" });
      idx++;
      continue;
    }

    let st = await loadState(tools, BASE, id, { idx, manifest: mpath, kit: kitDir, kind, manifestSha256: mcache.manifestSha256, totalRows: mcache.rows.length });
    const seen = new Set(st.rows.map((r) => r._k));
    let rowsDone = st.rows.length;
    let rlHit = false;
    let processedThisCall = 0;

    for (const row of mcache.rows) {
      if (rowsDone >= mcache.rows.length) break;
      if (fetches >= maxFetches) { summary.note = "fetch budget stop at " + rowsDone + "/" + mcache.rows.length + " rows of " + mpath; break; }
      const key = row.fmt === "unparsed" ? "unparsed:" + (row.unparsed || "") : (row.path + ":" + (row.pin || ""));
      if (seen.has(key)) continue;
      let pr;
      if (row.fmt === "unparsed") pr = { _k: key, path: null, unparsed: row.unparsed, status: "UNPARSED" };
      else if (row.pinonly) pr = { _k: key, path: row.path, pin: row.pin, status: row.annotated ? "PIN-ANNOTATED-NOT-REPUBLISHED" : "PIN-ONLY" };
      else if (!row.pin) pr = { _k: key, path: row.path, status: "NO-PIN" };
      else if (row.pin === EMPTY_SHA) pr = { _k: key, path: row.path, pin: row.pin, status: "OK-EMPTY" };
      else if (row.path.indexOf("*") === 0) pr = { _k: key, path: row.path, pin: row.pin, status: "VARIANT-D-DEFERRED" };
      else {
        let fr = await fetchRaw(tools, kitDir + "/" + row.path);
        fetches++;
        let resolved = null;
        if (!fr.ok && fr.missing) {
          for (const sub of ["scripts/", "output/", "out/", "reaudit/scripts/", "reaudit/output/"]) {
            if (fetches >= maxFetches + 4) break;
            const fr2 = await fetchRaw(tools, kitDir + "/" + sub + row.path);
            fetches++;
            if (fr2.ok) { fr = fr2; resolved = sub; break; }
            if (!fr2.missing) { fr = fr2; break; }
          }
        }
        if (fr.ok) {
          const got = shaOf(fr.text);
          let s2;
          if (got === row.pin) s2 = resolved ? "OK-RELOCATED" : "OK";
          else if (row.pin2 && got === row.pin2) s2 = "OK-DUAL";
          else s2 = "MISMATCH";
          pr = { _k: key, path: row.path, pin: row.pin, status: s2, size: row.size, gotLen: fr.text.length };
          if (resolved) pr.resolved = resolved + row.path;
          if (s2 === "MISMATCH") pr.got = got;
        } else if (fr.missing) pr = { _k: key, path: row.path, pin: row.pin, status: "MISSING" };
        else if (fr.toolarge) pr = { _k: key, path: row.path, pin: row.pin, status: "TOOLARGE", bytes: fr.bytes || null, blobSha: fr.blobSha || null };
        else if (fr.ratelimited) { rlHit = true; break; }
        else pr = { _k: key, path: row.path, pin: row.pin, status: fr.toolarge ? "TOOLARGE" : "TRANSIENT", err: (fr.error || "").slice(0, 100) };
      }
      st.rows.push(pr);
      seen.add(key);
      rowsDone++;
      processedThisCall++;
      await saveState(tools, BASE, id, st);
      if (processedThisCall >= maxRows && rowsDone < mcache.rows.length) {
        summary.note = "row budget stop at " + rowsDone + "/" + mcache.rows.length + " rows of " + mpath;
        break;
      }
    }

    if (rlHit) { summary.note = "RATELIMIT at " + rowsDone + "/" + mcache.rows.length + " rows of " + mpath; break; }

    if (st.rows.length >= mcache.rows.length) {
      const allRows = st.rows.map((r) => { const c = { ...r }; delete c._k; return c; });
      allRows.sort((a, b) => String(a.path).localeCompare(String(b.path)));
      const counts = {};
      for (const r of allRows) counts[r.status] = (counts[r.status] || 0) + 1;
      const res = { idx, manifest: mpath, kit: kitDir, kind, manifestSha256: mcache.manifestSha256, manifestLen: mcache.manifestLen, totalRows: mcache.rows.length, status: (counts.MISMATCH ? "MISMATCH" : "OK"), counts, allRows };
      await wr(tools, BASE + "/cc-results/" + id + "-final.json", JSON.stringify(res));
      doneSet.add(String(idx));
      await wr(tools, BASE + "/cc-done.txt", [...doneSet].sort((a, b) => +a - +b).join("\n") + "\n");
      summary.worked.push({ idx, kit: kitDir.split("/").pop(), status: res.status, counts });
      idx++;
    } else {
      break;
    }
  }
  summary.doneEntries = doneSet.size;
  return { complete: false, summary };
}
// runner6 rd(): retrying read. Diff vs runner5: rd() retries 4x; on
// persistent failure it THROWS (aborting the batch) instead of returning
// dflt, so per-row state files (cc-rows/cc-done/cc-heavy/mcache) are never
// silently re-initialized by a transient file_system.read_file failure
// (observed twice this session: ~270 and ~350 verified rows lost).
// Callers that relied on dflt for optional files pass allowMissing=true
// (first call for a fresh scope's cc-rows/mcache).
async function rd(tools, p, dflt, allowMissing) {
  for (let i = 0; i < 4; i++) {
    try {
      const r = await tools.file_system.read_file({ path: p });
      if (typeof r.content === "string") return r.content;
    } catch (e) {}
  }
  if (allowMissing) return dflt;
  throw new Error("RUNNER6-RD-UNREADABLE: " + p);
}
// runner7 state helpers, loaded after runner6 body.
// Diff vs runner6 (which fixed rd()); runner7 additionally fixes the
// 64KB read truncation reset: cc-rows state is stored in chunks of 80
// rows (main file + <id>-c2.json, -c3.json, ...), each well under the
// 64KB read_file cutoff that silently truncated the single-file state
// (observed twice this session at ~285 and ~350 rows / ~72KB and ~89KB).
// Load: main file + all chunks present. Save: rewrite only the chunk
// containing the newly appended row.
const CHUNK = 80;

function chunkSuffix(n) { // n = row position
  const c = Math.floor(n / CHUNK);
  return c === 0 ? "" : "-c" + (c + 1);
}

async function loadState(tools, BASE, id, hdr) {
  let st = null;
  const sraw = await rd(tools, BASE + "/cc-rows/" + id + ".json", null, true);
  if (sraw) { try { st = JSON.parse(sraw); } catch (e) {} }
  if (!st) st = Object.assign({}, hdr, { rows: [] });
  if (!Array.isArray(st.rows)) st.rows = [];
  for (let c = 2; ; c++) {
    const craw = await rd(tools, BASE + "/cc-rows/" + id + "-c" + c + ".json", null, true);
    if (!craw) break;
    let cj = null;
    try { cj = JSON.parse(craw); } catch (e) { break; }
    if (!cj || !Array.isArray(cj.rows)) break;
    st.rows = st.rows.concat(cj.rows);
  }
  return st;
}

async function saveState(tools, BASE, id, st) {
  const n = st.rows.length - 1; // position of the last appended row
  if (n < 0) return;
  const c = Math.floor(n / CHUNK);
  if (c === 0) {
    await wr(tools, BASE + "/cc-rows/" + id + ".json", JSON.stringify(st));
  } else {
    const payload = { rows: st.rows.slice(c * CHUNK, (c + 1) * CHUNK) };
    await wr(tools, BASE + "/cc-rows/" + id + "-c" + (c + 1) + ".json", JSON.stringify(payload));
  }
}
