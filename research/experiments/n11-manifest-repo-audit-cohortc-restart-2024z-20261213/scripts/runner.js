// n11audit2 runner: cohort C v2 manifest-repo pin audit
const BASE = "/home/user/n11audit2";
const CHUNK = 25;
const EMPTY_SHA = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855";

function extractText(r) {
  const scan = (o, d) => {
    if (d > 4 || o === null || typeof o !== "object") return null;
    if (Array.isArray(o)) {
      let best = null;
      for (const c of o) { const t = scan(c, d + 1); if (t !== null) best = t; }
      return best;
    }
    if (o.resource && typeof o.resource.text === "string") return o.resource.text;
    let best = null;
    for (const k of Object.keys(o)) {
      if (k === "result" || k === "content") { const t = scan(o[k], d + 1); if (t !== null) best = t; }
    }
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
    const text = extractText(r);
    if (text === null) return { ok: false, missing: false, transient: true, error: "no-text " + JSON.stringify(r).slice(0, 120) };
    return { ok: true, text };
  } catch (e) {
    const msg = String((e && e.message) || e);
    if (/does not point to a file|does not exist|not found|no such file/i.test(msg)) return { ok: false, missing: true, error: msg };
    if (/rate limit/i.test(msg)) return { ok: false, ratelimited: true, error: msg };
    if (/too large|exceeds|memory limit/i.test(msg)) return { ok: false, toolarge: true, error: msg };
    return { ok: false, transient: true, error: msg };
  }
}

function normPath(p) { return String(p).replace(/^\.\//, ""); }

function parseManifest(text, kind) {
  const rows = [];
  const badjson = false;
  const trimmed = text.trim();
  if (trimmed.startsWith("{") || trimmed.startsWith("[")) {
    // JSON-form manifest: try to extract entries
    try {
      const j = JSON.parse(trimmed);
      const arr = Array.isArray(j) ? j : (Array.isArray(j.entries) ? j.entries : (Array.isArray(j.files) ? j.files : null));
      if (arr) {
        for (const it of arr) {
          if (it && typeof it.path === "string") {
            rows.push({ fmt: "json", path: normPath(it.path), pin: String(it.sha256 || it.sha || it.hash || "").toLowerCase(), pin2: null, size: (it.size !== undefined ? it.size : null), pinonly: false, annotated: false });
          } else { rows.push({ fmt: "unparsed", unparsed: JSON.stringify(it).slice(0, 200) }); }
        }
        return { rows, badjson: false };
      }
    } catch (e) {}
    return { rows: [], badjson: true };
  }
  for (const rawLine of text.split("\n")) {
    const line = rawLine.replace(/\r$/, "");
    if (!line.trim() || line.trim().startsWith("#")) continue;
    // annotation: >=2 spaces followed by "( ... )" at end
    let annotated = false;
    let pinonly = false;
    let work = line;
    const annM = line.match(/\s{2,}\((.+)\)\s*$/);
    if (annM) {
      annotated = true;
      const inner = annM[1];
      if (/UNPUBLISHED|NOT republished|pin only/i.test(inner)) pinonly = true;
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
    if (pi < toks.length && /^[0-9a-f]{40}$/i.test(toks[pi])) pi++; // git blob sha1 col
    else if (pi < toks.length && /^\d+$/.test(toks[pi])) { size = parseInt(toks[pi], 10); pi++; }
    const path = normPath(toks.slice(pi).join(" "));
    if (!path) { rows.push({ fmt: "unparsed", unparsed: line.slice(0, 200) }); continue; }
    rows.push({ fmt: "line", path, pin, pin2, size, pinonly, annotated });
  }
  return { rows, badjson };
}

async function mainBatch(tools, opts) {
  const maxFetches = (opts && opts.maxFetches) || 70;
  const heavyMode = !!(opts && opts.heavy);
  const byteCap = (opts && opts.byteCap) || (heavyMode ? 8000000 : 60000);
  const libSrc = (await tools.file_system.read_file({ path: BASE + "/sha256.js" })).content;
  const shaOf = new Function(libSrc + "\nreturn sha256str;")();
  const wl = (await tools.file_system.read_file({ path: BASE + "/cc-worklist.tsv" })).content.split("\n").filter(Boolean);
  let chunkState = {};
  try { chunkState = JSON.parse((await tools.file_system.read_file({ path: BASE + "/cc-chunk-progress.json" })).content) || {}; } catch (e) {}
  // reconcile chunkState from persisted part files (crash between part write and state write)
  try {
    const listing = (await tools.file_system.read_file({ path: BASE + "/cc-results" })).content.split("\n").filter(Boolean);
    for (const f of listing) {
      const m = f.match(/^(\d{4})-part(\d+)\.json$/);
      if (!m) continue;
      const pidx = parseInt(m[1], 10);
      if (doneSet.has(String(pidx)) || pidx >= wl.length) continue;
      const k = wl[pidx];
      const next = parseInt(m[2], 10) + 1;
      if (chunkState[k] === undefined || chunkState[k] < next) chunkState[k] = next;
    }
  } catch (e) {}
  const doneSet = new Set((await tools.file_system.read_file({ path: BASE + "/cc-done.txt" })).content.split("\n").filter(Boolean));
  let heavySet = new Set();
  try { heavySet = new Set((await tools.file_system.read_file({ path: BASE + "/cc-heavy.txt" })).content.split("\n").filter(Boolean)); } catch (e) {}
  let fetchCount = 0;
  let fetchedBytes = 0;
  const summary = { auditedEntries: 0, rows: 0, notes: [], doneEntries: doneSet.size, totalEntries: wl.length };
  let idx = -1;
  for (let i = 0; i < wl.length; i++) { if (!doneSet.has(String(i))) { idx = i; break; } }
  if (idx < 0) return { complete: true, summary };

  while (idx < wl.length && fetchCount < maxFetches && fetchedBytes < byteCap) {
    if (doneSet.has(String(idx))) { idx++; continue; }
    const mpath = wl[idx];
    const kitDir = mpath.slice(0, mpath.lastIndexOf("/"));
    const kind = mpath.slice(mpath.lastIndexOf("/") + 1);
    if (heavyMode !== heavySet.has(mpath)) { idx++; continue; }
    let part = (chunkState[mpath] !== undefined) ? chunkState[mpath] : 0;
    const mf = await fetchRaw(tools, mpath);
    fetchCount++;
    if (mf.ok === false && (mf.missing || mf.toolarge)) {
      const res = { idx, manifest: mpath, kit: kitDir, status: mf.toolarge ? "MANIFEST-TOOLARGE" : "MANIFEST-MISSING", counts: {}, allRows: [] };
      await tools.file_system.write_file({ path: BASE + "/cc-results/" + String(idx).padStart(4, "0") + "-final.json", content: JSON.stringify(res) });
      doneSet.add(String(idx));
      await tools.file_system.write_file({ path: BASE + "/cc-done.txt", content: [...doneSet].sort((a, b) => +a - +b).join("\n") + "\n" });
      summary.auditedEntries++; idx++; continue;
    }
    if (mf.ok === false) { summary.notes.push("manifest fetch failed " + mpath + " : " + JSON.stringify(mf.error || null).slice(0, 120)); break; }
    fetchedBytes += mf.text.length;
    const manifestSha = shaOf(mf.text);
    const parsed = parseManifest(mf.text, kind);
    const rows = parsed.rows;
    const isHeavy = rows.some((r) => r && typeof r.path === "string" && /\.cache$/i.test(r.path));
    if (isHeavy !== heavyMode) {
      heavySet.add(mpath);
      if (isHeavy) {
        try { const prev = (await tools.file_system.read_file({ path: BASE + "/cc-heavy.txt" })).content; if (prev.indexOf(mpath) < 0) await tools.file_system.write_file({ path: BASE + "/cc-heavy.txt", content: prev + (prev.endsWith("\n") ? "" : "\n") + mpath + "\n" }); }
        catch (e) { await tools.file_system.write_file({ path: BASE + "/cc-heavy.txt", content: mpath + "\n" }); }
      }
      idx++; continue;
    }
    if (parsed.badjson) {
      const res = { idx, manifest: mpath, kit: kitDir, kind, manifestSha256: manifestSha, status: "MANIFEST-BADJSON", counts: {}, allRows: [] };
      await tools.file_system.write_file({ path: BASE + "/cc-results/" + String(idx).padStart(4, "0") + "-final.json", content: JSON.stringify(res) });
      doneSet.add(String(idx));
      await tools.file_system.write_file({ path: BASE + "/cc-done.txt", content: [...doneSet].sort((a, b) => +a - +b).join("\n") + "\n" });
      summary.auditedEntries++; idx++; continue;
    }
    const startPart = part;
    const allResults = [];
    let aborted = false;
    let rlHit = false;
    for (let p = startPart; p * CHUNK < rows.length && fetchCount < maxFetches && fetchedBytes < byteCap; p++) {
      const lo = p * CHUNK, hi = Math.min(rows.length, lo + CHUNK);
      const partRows = [];
      let ci = lo;
      const workers = [];
      const N = 7;
      const runWorker = async () => {
        while (true) {
          if (rlHit) return; // stop burning fetches once rate limit is observed
          const my = ci++;
          if (my >= hi) return;
          const row = rows[my];
          if (!row || row.fmt === "unparsed") { partRows.push({ path: null, unparsed: (row && row.unparsed) || null, status: "UNPARSED" }); continue; }
          if (row.pinonly) { partRows.push({ path: row.path, pin: row.pin, status: (row.annotated ? "PIN-ANNOTATED-NOT-REPUBLISHED" : "PIN-ONLY") }); continue; }
          if (!row.pin) { partRows.push({ path: row.path, status: "NO-PIN" }); continue; }
          if (row.pin === EMPTY_SHA) { partRows.push({ path: row.path, pin: row.pin, status: "OK-EMPTY" }); continue; }
          const fpath = kitDir + "/" + row.path;
          let fr = await fetchRaw(tools, fpath);
          fetchCount++;
          fetchedBytes += (fr.text ? fr.text.length : 0);
          let resolved = null;
          if (!fr.ok && fr.missing) {
            for (const sub of ["scripts/", "output/", "reaudit/scripts/", "reaudit/output/"]) {
              const fr2 = await fetchRaw(tools, kitDir + "/" + sub + row.path);
              fetchCount++;
              fetchedBytes += (fr2.text ? fr2.text.length : 0);
              if (fr2.ok) { fr = fr2; resolved = sub; break; }
              if (!fr2.missing) { fr = fr2; break; }
            }
          }
          if (fr.ok) {
            const got = shaOf(fr.text);
            let st;
            if (got === row.pin) st = resolved ? "OK-RELOCATED" : "OK";
            else if (row.pin2 && got === row.pin2) st = "OK-DUAL";
            else st = "MISMATCH";
            const pr = { path: row.path, pin: row.pin, status: st, size: row.size, gotLen: fr.text.length };
            if (resolved) pr.resolved = resolved + row.path;
            if (st === "MISMATCH") pr.got = got;
            partRows.push(pr);
          } else if (fr.missing) { partRows.push({ path: row.path, pin: row.pin, status: "MISSING" }); }
          else if (fr.ratelimited) { partRows.push({ path: row.path, pin: row.pin, status: "RATELIMIT" }); rlHit = true; }
          else { partRows.push({ path: row.path, pin: row.pin, status: (fr.toolarge ? "TOOLARGE" : "TRANSIENT"), err: (fr.error || "").slice(0, 100) }); }
        }
      };
      for (let k = 0; k < N; k++) workers.push(runWorker());
      await Promise.all(workers);
      if (rlHit || partRows.some((r) => r.status === "RATELIMIT")) aborted = "ratelimit";
      partRows.sort((a, b) => String(a.path).localeCompare(String(b.path)));
      if (aborted) break;
      await tools.file_system.write_file({ path: BASE + "/cc-results/" + String(idx).padStart(4, "0") + "-part" + p + ".json", content: JSON.stringify({ idx, manifest: mpath, kit: kitDir, kind, manifestSha256: manifestSha, totalRows: rows.length, status: "PART", part: p, lo, hi, rows: partRows }) });
      allResults.push({ part: p, lo, hi, rows: partRows });
      chunkState[mpath] = p + 1;
      await tools.file_system.write_file({ path: BASE + "/cc-chunk-progress.json", content: JSON.stringify(chunkState) });
    }
    if (aborted) { summary.notes.push("aborted (ratelimit) partial entry " + mpath + " at part " + (startPart + allResults.length) + "/" + Math.ceil(rows.length / CHUNK)); break; }
    const complete = allResults.length > 0 && (allResults[allResults.length - 1].hi >= rows.length);
    if (complete) {
      const allRows = [];
      const parts = [];
      for (const a of allResults) { parts.push({ part: a.part, lo: a.lo, hi: a.hi }); for (const r of a.rows) allRows.push(r); }
      const counts = {};
      for (const r of allRows) counts[r.status] = (counts[r.status] || 0) + 1;
      const res = { idx, manifest: mpath, kit: kitDir, kind, manifestSha256: manifestSha, manifestLen: mf.text.length, totalRows: rows.length, status: (counts.MISMATCH ? "MISMATCH" : "OK"), counts, parts, allRows };
      await tools.file_system.write_file({ path: BASE + "/cc-results/" + String(idx).padStart(4, "0") + "-final.json", content: JSON.stringify(res) });
      delete chunkState[mpath];
      await tools.file_system.write_file({ path: BASE + "/cc-chunk-progress.json", content: JSON.stringify(chunkState) });
      doneSet.add(String(idx));
      await tools.file_system.write_file({ path: BASE + "/cc-done.txt", content: [...doneSet].sort((a, b) => +a - +b).join("\n") + "\n" });
      summary.auditedEntries++;
      summary.rows += allRows.length;
      for (const [k2, v] of Object.entries(counts)) summary[k2] = (summary[k2] || 0) + v;
    } else if (allResults.length === 0) {
      summary.notes.push("entry " + mpath + " made no part progress (budget) at part " + startPart);
    } else {
      summary.notes.push("partial entry " + mpath + " at part " + (startPart + allResults.length) + "/" + Math.ceil(rows.length / CHUNK));
    }
    idx++;
  }
  summary.doneEntries = doneSet.size;
  return { complete: false, summary };
}
