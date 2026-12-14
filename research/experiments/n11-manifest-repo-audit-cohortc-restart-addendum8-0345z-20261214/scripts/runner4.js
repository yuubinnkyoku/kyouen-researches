// n11audit2 runner v4: per-row persisted, single-worker, gateway-rate-limit friendly
// Derived from the published restart-kit runner (per-part) with these changes:
//  - per-row persistence (cc-rows/NNNN.json) so a rate-limit abort loses nothing
//  - manifest cache (cc-mcache/NNNN.json) so finalize needs 0 fetches
//  - single sequential worker (no burst) + small per-call row budget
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

async function rd(tools, p, dflt) {
  try { return (await tools.file_system.read_file({ path: p })).content; } catch (e) { return dflt; }
}
async function wr(tools, p, c) { await tools.file_system.write_file({ path: p, content: c }); }

async function mainBatch(tools, opts) {
  const o = opts || {};
  const maxRows = o.maxRows || 6;
  const maxFetches = o.maxFetches || 12;
  const BASE = "/home/user/n11audit6";
  const libSrc = (await rd(tools, BASE + "/sha256.js", null));
  if (!libSrc) return { error: "sha256.js missing" };
  const shaOf = new Function(libSrc + "\nreturn sha256str;")();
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

    // manifest cache
    let mcache = null;
    const mraw = await rd(tools, BASE + "/cc-mcache/" + id + ".json", null);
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
    // heavy detection (defer .cache-bearing manifests)
    const isHeavy = mcache.rows.some((r) => r && typeof r.path === "string" && /\.cache$/i.test(r.path));
    if (isHeavy) {
      if (!heavySet.has(mpath)) { heavySet.add(mpath); await wr(tools, BASE + "/cc-heavy.txt", [...heavySet].join("\n") + "\n"); }
      summary.worked.push({ idx, status: "DEFERRED-HEAVY" });
      idx++;
      continue;
    }

    // per-row state
    let st = null;
    const sraw = await rd(tools, BASE + "/cc-rows/" + id + ".json", null);
    if (sraw) { try { st = JSON.parse(sraw); } catch (e) {} }
    if (!st) st = { idx, manifest: mpath, kit: kitDir, kind, manifestSha256: mcache.manifestSha256, totalRows: mcache.rows.length, rows: [] };
    const seen = new Set(st.rows.map((r) => r._k));
    let rowsDone = st.rows.length;
    let rlHit = false;
    let processedThisCall = 0;

    for (const row of mcache.rows) {
      if (rowsDone >= mcache.rows.length) break;
      if (fetches >= maxFetches) { summary.note = "fetch budget stop at " + rowsDone + "/" + mcache.rows.length + " rows of " + mpath; break; }
      const key = row.fmt === "unparsed" ? "unparsed:" + (row.unparsed || "") : row.path;
      if (seen.has(key)) continue;
      let pr;
      if (row.fmt === "unparsed") pr = { _k: key, path: null, unparsed: row.unparsed, status: "UNPARSED" };
      else if (row.pinonly) pr = { _k: key, path: row.path, pin: row.pin, status: row.annotated ? "PIN-ANNOTATED-NOT-REPUBLISHED" : "PIN-ONLY" };
      else if (!row.pin) pr = { _k: key, path: row.path, status: "NO-PIN" };
      else if (row.pin === EMPTY_SHA) pr = { _k: key, path: row.path, pin: row.pin, status: "OK-EMPTY" };
      else {
        let fr = await fetchRaw(tools, kitDir + "/" + row.path);
        fetches++;
        let resolved = null;
        if (!fr.ok && fr.missing) {
          for (const sub of ["scripts/", "output/", "reaudit/scripts/", "reaudit/output/"]) {
            if (fetches >= maxFetches + 4) break; // small overshoot allowance for relocation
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
        else if (fr.ratelimited) { rlHit = true; break; }
        else pr = { _k: key, path: row.path, pin: row.pin, status: fr.toolarge ? "TOOLARGE" : "TRANSIENT", err: (fr.error || "").slice(0, 100) };
      }
      st.rows.push(pr);
      seen.add(key);
      rowsDone++;
      processedThisCall++;
      await wr(tools, BASE + "/cc-rows/" + id + ".json", JSON.stringify(st)); // per-row persist
      if (processedThisCall >= maxRows && rowsDone < mcache.rows.length) {
        // per-call row budget reached for this entry; stop this entry this call
        summary.note = "row budget stop at " + rowsDone + "/" + mcache.rows.length + " rows of " + mpath;
        break;
      }
    }

    if (rlHit) { summary.note = "RATELIMIT at " + rowsDone + "/" + mcache.rows.length + " rows of " + mpath; break; }

    if (st.rows.length >= mcache.rows.length) {
      // finalize (0 fetches)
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
      // continue to next entry within the same call if budget remains
    } else {
      break; // entry incomplete; end call (state persisted per-row)
    }
  }
  summary.doneEntries = doneSet.size;
  return { complete: false, summary };
}
