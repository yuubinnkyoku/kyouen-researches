// variant verifier D3: like published variant-verify-d.js but hashes with the
// incremental sha256-inc.js (cross-validated against the published sha256str
// on 20 vectors incl. FIPS, CRLF, surrogate pairs, block boundaries), so
// multi-MB rows verify in-program without the 16MiB full-byte-array limit.
// State format identical to variant-verify-d.js (variant-rows/NNNN-vd.json).
async function vd3Main(tools, opts) {
  const o = opts || {};
  const maxFetches = o.maxFetches || 8;
  const BASE = "/home/user/n11audit6";
  const rd = async (p, dflt) => { try { return (await tools.file_system.read_file({ path: p })).content; } catch (e) { return dflt; } };
  const wr = async (p, c) => { await tools.file_system.write_file({ path: p, content: c }); };
  const incSrc = await rd(BASE + "/sha256-inc.js", null);
  if (!incSrc) return { error: "sha256-inc.js missing" };
  const makeInc = new Function(incSrc + "\nreturn makeSha256Inc;")();
  const inc = makeInc();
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
      return { ok: false, transient: true, error: "no-text: " + banner.slice(0, 80) };
    } catch (e) {
      const msg = String((e && e.message) || e);
      if (/does not point to a file|does not exist|not found|no such file/i.test(msg)) return { ok: false, missing: true, error: msg };
      if (/rate limit/i.test(msg)) return { ok: false, ratelimited: true, error: msg };
      if (/too large|exceeds|memory limit/i.test(msg)) return { ok: false, toolarge: true, error: msg };
      return { ok: false, transient: true, error: msg };
    }
  };
  const EMPTY_SHA = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855";
  const targets = o.targets || [[183]];
  const out = { worked: [], note: null };
  for (const [idx] of targets) {
    const id = String(idx).padStart(4, "0");
    const mc = JSON.parse(await rd(BASE + "/cc-mcache/" + id + ".json", "null"));
    if (!mc) { out.worked.push({ idx, error: "no mcache" }); continue; }
    const kitDir = mc.kit;
    const work = mc.rows
      .filter(r => r.fmt === "line" && r.path && r.path.indexOf("*./") === 0 && r.pin && r.pin !== EMPTY_SHA)
      .map(r => ({ _k: "D:" + r.path, path: r.path.slice(3), pin: r.pin }));
    let st = null;
    const sraw = await rd(BASE + "/variant-rows/" + id + "-vd.json", null);
    if (sraw) { try { st = JSON.parse(sraw); } catch (e) {} }
    if (!st) st = { idx, kit: kitDir, variant: "D", rows: [] };
    const seen = new Set(st.rows.map(r => r._k));
    let fetches = 0;
    for (const w of work) {
      if (fetches >= maxFetches) { out.note = "budget stop at " + st.rows.length + "/" + work.length + " rows of idx " + idx; break; }
      if (seen.has(w._k)) continue;
      const fr = await fetchRaw(kitDir + "/" + w.path);
      fetches++;
      let pr;
      if (fr.ok) {
        const got = inc(fr.text);
        pr = { _k: w._k, path: w.path, pin: w.pin, status: got === w.pin ? "OK" : "MISMATCH", gotLen: fr.text.length };
        if (got !== w.pin) pr.got = got;
      } else if (fr.missing) pr = { _k: w._k, path: w.path, pin: w.pin, status: "MISSING" };
      else if (fr.toolarge) pr = { _k: w._k, path: w.path, pin: w.pin, status: "TOOLARGE", bytes: fr.bytes || null, blobSha: fr.blobSha || null };
      else { out.note = "fetch fail idx " + idx + " " + (fr.error || "").slice(0, 80); break; }
      st.rows.push(pr); seen.add(w._k);
      await wr(BASE + "/variant-rows/" + id + "-vd.json", JSON.stringify(st));
    }
    const counts = {};
    for (const r of st.rows) counts[r.status] = (counts[r.status] || 0) + 1;
    out.worked.push({ idx, variant: "D", hasher: "inc", rowsDone: st.rows.length, totalRows: work.length, counts, complete: st.rows.length >= work.length && work.length > 0 });
    if (out.note && out.note.indexOf("budget") === 0) break;
  }
  return out;
}
