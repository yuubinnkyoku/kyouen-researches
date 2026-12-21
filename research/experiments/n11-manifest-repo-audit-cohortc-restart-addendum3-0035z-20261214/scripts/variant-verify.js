// variant verifier: re-audits scopes whose manifests use non-standard formats
//  - VARIANT-A (path-first columns): runner rows fmt=unparsed, string "path  sha"
//  - VARIANT-B (repo-rooted paths): runner rows fmt=line with path starting "research/"
// Per-row persisted to variant-rows/NNNN.json; budgeted per call.
async function vvMain(tools, opts) {
  const o = opts || {};
  const maxFetches = o.maxFetches || 8;
  const BASE = "/home/user/n11audit4";
  const rd = async (p, dflt) => { try { return (await tools.file_system.read_file({ path: p })).content; } catch (e) { return dflt; } };
  const wr = async (p, c) => { await tools.file_system.write_file({ path: p, content: c }); };
  const libSrc = await rd(BASE + "/sha256.js", null);
  if (!libSrc) return { error: "sha256.js missing" };
  const shaOf = new Function(libSrc + "\nreturn sha256str;")();
  const extractText = (r) => {
    const scan = (ob, d) => {
      if (d > 4 || ob === null || typeof ob !== "object") return null;
      if (Array.isArray(ob)) { let best = null; for (const c of ob) { const t = scan(c, d + 1); if (t !== null) best = t; } return best; }
      if (ob.resource && typeof ob.resource.text === "string") return ob.resource.text;
      let best = null;
      for (const k of Object.keys(ob)) { if (k === "result" || k === "content") { const t = scan(ob[k], d + 1); if (t !== null) best = t; } }
      return best;
    };
    const t = scan(r, 0);
    if (t !== null) return t;
    if (typeof r === "string") return r;
    return null;
  };
  const fetchRaw = async (path) => {
    try {
      const r = await tools.github_app.get_file_contents({ owner: "yuubinnkyoku", repo: "kyouen-researches", path });
      const text = extractText(r);
      if (text === null) return { ok: false, transient: true, error: "no-text" };
      return { ok: true, text };
    } catch (e) {
      const msg = String((e && e.message) || e);
      if (/does not point to a file|does not exist|not found|no such file/i.test(msg)) return { ok: false, missing: true, error: msg };
      if (/rate limit/i.test(msg)) return { ok: false, ratelimited: true, error: msg };
      return { ok: false, transient: true, error: msg };
    }
  };
  // targets: [scopeIdx, variant]
  const targets = o.targets || [[94, "A"], [95, "A"], [97, "A"], [99, "A"], [100, "A"], [98, "B"], [102, "B"]];
  let fetches = 0;
  const out = { worked: [], note: null };
  for (const [idx, variant] of targets) {
    if (fetches >= maxFetches) { out.note = "budget stop before idx " + idx; break; }
    const id = String(idx).padStart(4, "0");
    const mraw = await rd(BASE + "/cc-mcache/" + id + ".json", null);
    if (!mraw) { out.worked.push({ idx, error: "no mcache" }); continue; }
    const mcache = JSON.parse(mraw);
    const kitDir = mcache.kit;
    // build work list from mcache rows
    let st = null;
    const sraw = await rd(BASE + "/variant-rows/" + id + ".json", null);
    if (sraw) { try { st = JSON.parse(sraw); } catch (e) {} }
    if (!st) st = { idx, kit: kitDir, variant, rows: [] };
    const seen = new Set(st.rows.map((r) => r._k));
    const work = [];
    for (const row of mcache.rows) {
      if (variant === "A" && row.fmt === "unparsed") {
        const m = row.unparsed.match(/^(.+?)\s{2,}([0-9a-f]{64})\s*$/i);
        if (m) work.push({ _k: "A:" + m[1], path: m[1], pin: m[2].toLowerCase() });
        else work.push({ _k: "BAD:" + row.unparsed, bad: true, raw: row.unparsed });
      } else if (variant === "B" && row.fmt === "line" && row.pin) {
        work.push({ _k: "B:" + row.path, path: row.path, pin: row.pin });
      }
    }
    let done = 0, processed = 0;
    for (const w of work) {
      if (fetches >= maxFetches) { out.note = "budget stop at " + st.rows.length + "/" + work.length + " rows of idx " + idx; break; }
      if (seen.has(w._k)) continue;
      if (w.bad) { st.rows.push({ _k: w._k, status: "UNPARSEABLE-VARIANT", raw: (w.raw || "").slice(0, 200) }); seen.add(w._k); continue; }
      const fullPath = (w.path.indexOf("research/") === 0) ? w.path : (kitDir + "/" + w.path);
      const fr = await fetchRaw(fullPath);
      fetches++;
      let pr;
      if (fr.ok) {
        const got = shaOf(fr.text);
        pr = { _k: w._k, path: w.path, pin: w.pin, status: got === w.pin ? "OK" : "MISMATCH", gotLen: fr.text.length };
        if (got !== w.pin) pr.got = got;
      } else if (fr.missing) pr = { _k: w._k, path: w.path, pin: w.pin, status: "MISSING" };
      else { out.note = "fetch fail idx " + idx + " " + (fr.error || "").slice(0, 60); break; }
      st.rows.push(pr);
      seen.add(w._k);
      processed++;
      await wr(BASE + "/variant-rows/" + id + ".json", JSON.stringify(st));
      if (processed >= (o.maxRowsPerScope || 8) && st.rows.length < work.length) { out.note = "row budget stop at " + st.rows.length + "/" + work.length + " rows of idx " + idx; break; }
    }
    if (st.rows.length >= work.length && work.length > 0) {
      const counts = {};
      for (const r of st.rows) counts[r.status] = (counts[r.status] || 0) + 1;
      out.worked.push({ idx, variant, totalRows: work.length, counts, complete: true });
    } else {
      out.worked.push({ idx, variant, rowsDone: st.rows.length, totalRows: work.length, complete: false });
    }
    if (out.note && out.note.indexOf("budget") === 0) break;
  }
  return out;
}
