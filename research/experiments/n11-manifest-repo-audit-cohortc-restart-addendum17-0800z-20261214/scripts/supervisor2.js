// supervisor2: chunk-aware guard for runner7 batches.
// 1. loads done/heavy and the per-row state with the same chunked reader
// 2. runs one mainBatch (runner7)
// 3. reloads the state; if the total row count dropped (reset), restores
//    the union of pre-batch and post-batch rows and reports it
async function rdRetryFS(tools, p, tries) {
  tries = tries || 4;
  for (let i = 0; i < tries; i++) {
    try {
      const r = await tools.file_system.read_file({ path: p });
      if (typeof r.content === "string") return r.content;
    } catch (e) {}
  }
  return null;
}

async function runSupervised2(tools, opts) {
  const o = opts || {};
  const BASE = "/home/user/n11audit6";
  const id = o.id;
  const maxRows = o.maxRows || 40;
  const maxFetches = o.maxFetches || 18;

  const doneBefore = await rdRetryFS(tools, BASE + "/cc-done.txt");
  if (doneBefore === null) return { error: "SUPERVISOR-ABORT: cc-done.txt unreadable" };
  const doneCountBefore = doneBefore.split("\n").filter(Boolean).length;

  const src = await rdRetryFS(tools, BASE + "/runner7.js");
  if (src === null) return { error: "SUPERVISOR-ABORT: runner7.js unreadable" };
  const mod = new Function(src + "\nreturn { mainBatch, loadState, saveState, rd, wr, CHUNK };")();
  const mainBatch = mod.mainBatch;

  // pre-batch state (chunk-aware)
  let preRows = null;
  try {
    const st = await mod.loadState(tools, BASE, id, {});
    preRows = st.rows;
  } catch (e) { preRows = null; }

  let res;
  try {
    res = await mainBatch(tools, { maxRows, maxFetches });
  } catch (e) {
    return { error: "RUNNER-THROW: " + String((e && e.message) || e).slice(0, 200) };
  }

  // post-batch integrity
  const doneAfter = await rdRetryFS(tools, BASE + "/cc-done.txt");
  const doneCountAfter = doneAfter === null ? -1 : doneAfter.split("\n").filter(Boolean).length;
  let rowsRestored = false;
  try {
    const st2 = await mod.loadState(tools, BASE, id, {});
    if (preRows !== null && st2.rows.length < preRows.length) {
      // reset detected: restore union
      const keys = new Set(st2.rows.map((r) => r._k));
      const merged = st2.rows.slice();
      for (const r of preRows) if (!keys.has(r._k)) merged.push(r);
      st2.rows = merged;
      // rewrite chunks: main + c2..
      const CHUNK = mod.CHUNK;
      const mainRows = st2.rows.slice(0, CHUNK);
      const header = { idx: st2.idx, manifest: st2.manifest, kit: st2.kit, kind: st2.kind, manifestSha256: st2.manifestSha256, totalRows: st2.totalRows, rows: mainRows };
      await tools.file_system.write_file({ path: BASE + "/cc-rows/" + id + ".json", content: JSON.stringify(header) });
      for (let c = 1; c * CHUNK < st2.rows.length; c++) {
        await tools.file_system.write_file({ path: BASE + "/cc-rows/" + id + "-c" + (c + 1) + ".json", content: JSON.stringify({ rows: st2.rows.slice(c * CHUNK, (c + 1) * CHUNK) }) });
      }
      rowsRestored = true;
    }
  } catch (e) {}
  let doneRestored = false;
  if (doneCountAfter >= 0 && doneCountAfter < doneCountBefore) {
    await tools.file_system.write_file({ path: BASE + "/cc-done.txt", content: doneBefore });
    doneRestored = true;
  }
  return { batch: res, supervisor: { rowsRestored, doneRestored, doneCountBefore, doneCountAfter } };
}
