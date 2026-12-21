// variant verifier D2: generalized '*' glob-echo path prefixes.
// Covers both "*./"-prefixed rows (variant D, e.g. ag2q-methodology-20261129)
// and "*"-prefixed rows (variant D2, e.g. design-parity-census-20261129).
// The published runner joins kitDir + "/" + row.path, so any '*'-prefixed
// path 404s and the row is recorded as a false MISSING. This verifier
// re-audits those rows by stripping the leading '*' (and an optional './')
// and fetching kitDir + "/" + stripped path. Per-row persisted to
// variant-rows/NNNN-vd2.json; budgeted per call. Empty-pin rows are
// skipped (the runner already recorded them as OK-EMPTY without a fetch).
// NOTE for files above ~600KB: in-sandbox sha256 builds a full byte array
// and can exceed the 16MiB program limit; verify such rows in a dedicated
// minimal program (fetch + hash the in-memory text), or externally with
// native sha256sum — but remember write_file normalizes CRLF->LF on new
// files, so disk copies of CRLF files are NOT byte-exact.
async function vd2Main(tools, opts) {
  const o = opts || {};
  const maxFetches = o.maxFetches || 8;
  const BASE = "/home/user/n11audit6";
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
    return t !== null ? t : (typeof r === "string" ? r : null);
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
  const EMPTY_SHA = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855";
  const targets = o.targets || [[182], [183]];
  const out = { worked: [], note: null };
  for (const [idx] of targets) {
    const id = String(idx).padStart(4, "0");
    const mc = JSON.parse(await rd(BASE + "/cc-mcache/" + id + ".json", "null"));
    if (!mc) { out.worked.push({ idx, error: "no mcache" }); continue; }
    const kitDir = mc.kit;
    const work = mc.rows
      .filter(r => r.fmt === "line" && r.path && r.path.indexOf("*") === 0 && r.pin && r.pin !== EMPTY_SHA)
      .map(r => ({ _k: "D2:" + r.path, path: r.path.replace(/^\*(\.\/)?/, ""), pin: r.pin }));
    let st = null;
    const sraw = await rd(BASE + "/variant-rows/" + id + "-vd2.json", null);
    if (sraw) { try { st = JSON.parse(sraw); } catch (e) {} }
    if (!st) st = { idx, kit: kitDir, variant: "D2", rows: [] };
    const seen = new Set(st.rows.map(r => r._k));
    let fetches = 0;
    for (const w of work) {
      if (fetches >= maxFetches) { out.note = "budget stop at " + st.rows.length + "/" + work.length + " rows of idx " + idx; break; }
      if (seen.has(w._k)) continue;
      const fr = await fetchRaw(kitDir + "/" + w.path);
      fetches++;
      let pr;
      if (fr.ok) {
        const got = shaOf(fr.text);
        pr = { _k: w._k, path: w.path, pin: w.pin, status: got === w.pin ? "OK" : "MISMATCH", gotLen: fr.text.length };
        if (got !== w.pin) pr.got = got;
      } else if (fr.missing) pr = { _k: w._k, path: w.path, pin: w.pin, status: "MISSING" };
      else { out.note = "fetch fail idx " + idx + " " + (fr.error || "").slice(0, 60); break; }
      st.rows.push(pr); seen.add(w._k);
      await wr(BASE + "/variant-rows/" + id + "-vd2.json", JSON.stringify(st));
    }
    const cnts = {};
    for (const r of st.rows) cnts[r.status] = (cnts[r.status] || 0) + 1;
    out.worked.push({ idx, variant: "D2", rowsDone: st.rows.length, totalRows: work.length, counts: cnts, complete: st.rows.length >= work.length && work.length > 0 });
    if (out.note && out.note.indexOf("budget") === 0) break;
  }
  return out;
}
