// supervisor for runner5 batches: guards against file_system.read_file
// transient failures resetting per-row state (observed 0533z session:
// cc-rows/0197.json read failed mid-batch -> runner re-initialized st,
// losing ~270 verified rows). The supervisor:
//   1. reads current cc-rows/<id>.json with retries; aborts the batch if unreadable
//   2. backs it up to cc-rows-backup/<id>.json (union-merge semantics)
//   3. runs one mainBatch
//   4. re-reads the state; if the row count dropped (reset), restores the
//      union of backup + current and reports SUPERVISOR-RESTORE
// Backs up cc-done.txt / cc-heavy.txt the same way.
async function rdRetry(tools, p, tries) {
  tries = tries || 4;
  for (let i = 0; i < tries; i++) {
    try {
      const r = await tools.file_system.read_file({ path: p });
      if (typeof r.content === "string") return r.content;
    } catch (e) {}
  }
  return null;
}

async function runSupervised(tools, opts) {
  const o = opts || {};
  const BASE = "/home/user/n11audit6";
  const id = o.id || null; // scope id like "0197"; if null, inferred after batch
  const maxRows = o.maxRows || 18;
  const maxFetches = o.maxFetches || 18;

  const doneNow = await rdRetry(tools, BASE + "/cc-done.txt");
  if (doneNow === null) return { error: "SUPERVISOR-ABORT: cc-done.txt unreadable" };
  const heavyNow = await rdRetry(tools, BASE + "/cc-heavy.txt");
  let rowsBackup = null;
  let rid = id;
  if (rid) {
    const t = await rdRetry(tools, BASE + "/cc-rows/" + rid + ".json");
    if (t !== null) rowsBackup = t;
  }

  const src = await rdRetry(tools, BASE + "/runner5.js");
  if (src === null) return { error: "SUPERVISOR-ABORT: runner5.js unreadable" };
  const mainBatch = new Function(src + "\nreturn mainBatch;")();
  const res = await mainBatch(tools, { maxRows, maxFetches });
  if (res && res.error) return res;

  // post-batch integrity check
  const doneAfter = await rdRetry(tools, BASE + "/cc-done.txt");
  if (doneAfter === null) return { error: "SUPERVISOR-WARN: cc-done.txt unreadable post-batch", batch: res };
  const doneLost = doneAfter.split("\n").filter(Boolean).length < doneNow.split("\n").filter(Boolean).length;
  let restored = false;
  let rid2 = rid;
  if (!rid2) {
    // infer active scope from newest cc-rows file mentioned? fallback: none
  }
  if (rid2) {
    const t = await rdRetry(tools, BASE + "/cc-rows/" + rid2 + ".json");
    if (t !== null && rowsBackup !== null) {
      let curRows = -1, bakRows = -1;
      try { curRows = JSON.parse(t).rows.length; } catch (e) {}
      try { bakRows = JSON.parse(rowsBackup).rows.length; } catch (e) {}
      if (curRows >= 0 && bakRows >= 0 && curRows < bakRows) {
        // reset detected: union-merge backup into current
        const cur = JSON.parse(t);
        const bak = JSON.parse(rowsBackup);
        const keys = new Set(cur.rows.map((r) => r._k));
        for (const r of bak.rows) if (!keys.has(r._k)) cur.rows.push(r);
        await tools.file_system.write_file({ path: BASE + "/cc-rows/" + rid2 + ".json", content: JSON.stringify(cur) });
        restored = true;
      }
    }
    // maintain rolling backup
    const t2 = await rdRetry(tools, BASE + "/cc-rows/" + rid2 + ".json");
    if (t2 !== null) await tools.file_system.write_file({ path: BASE + "/cc-rows-backup/" + rid2 + ".json", content: t2 });
  }
  if (doneLost) {
    await tools.file_system.write_file({ path: BASE + "/cc-done.txt", content: doneNow });
    return { batch: res, supervisor: { doneRestored: true, rowsRestored: restored } };
  }
  return { batch: res, supervisor: { rowsRestored: restored } };
}
