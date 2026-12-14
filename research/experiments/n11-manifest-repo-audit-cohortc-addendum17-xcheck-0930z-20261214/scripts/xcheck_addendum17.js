(async (tools) => {
  const OWNER = "yuubinnkyoku", REPO = "kyouen-researches";
  const BASE = "/home/user/xcheck";
  // --- sha256 ---
  const shaSrc = (await tools.file_system.read_file({ path: BASE + "/sha256-inc.js" })).content;
  const sha256 = new Function(shaSrc + "\nreturn makeSha256Inc();")();
  // sanity
  const vAbc = sha256("abc");
  if (vAbc !== "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad") throw new Error("SHA SELFTEST FAIL " + vAbc);
  // --- helpers ---
  async function rd(p) { return (await tools.file_system.read_file({ path: p })).content; }
  async function wr(p, c) { await tools.file_system.write_file({ path: p, content: c }); }
  async function fetchText(p) {
    const f = await tools.github_app.get_file_contents({ owner: OWNER, repo: REPO, path: p });
    const r = (f && f.result) || f;
    if (typeof r === "string") return r;
    const c = r.content || r;
    if (Array.isArray(c)) {
      const res = c.find((x) => x && x.resource) && c.find((x) => x && x.resource).resource;
      if (res) return typeof res === "string" ? res : (res.text || "");
      return c.map((x) => x.text || "").join("");
    }
    return r.text || "";
  }
  function parseManifest(text) {
    const rows = [], unparsed = [];
    for (const raw of text.split("\n")) {
      const line = raw.replace(/\r$/, "");
      if (!line.trim()) continue;
      let m = line.match(/^([0-9a-f]{64})\s+\*?\.?\/?\s*(\S.*)$/) || line.match(/^sha256\s+([0-9a-f]{64})\s+(\S.*)$/);
      if (m) {
        let pth = m[2].trim();
        // VARIANT-F: "<pin>  <byte-size>  <path>" -- strip a leading all-digit size token
        const sm = pth.match(/^(\d+)\s+(\S.*)$/);
        if (sm) pth = sm[2].trim();
        rows.push({ pin: m[1], path: pth });
      }
      else unparsed.push(line);
    }
    return { rows, unparsed };
  }
  const log = [];
  function L(s) { log.push(s); }
  // --- main loop over worklist ---
  let worklist = JSON.parse(await rd(BASE + "/worklist.json"));
  const t0 = Date.now();
  while (worklist.length > 0) {
    if (Date.now() - t0 > 38000) { L("BUDGET_STOP"); break; }
    const idx = worklist[0];
    const rec = JSON.parse(await rd(BASE + "/scope-records/" + idx + ".json"));
    const progPath = BASE + "/progress/" + idx + ".json";
    let prog;
    try { prog = JSON.parse(await rd(progPath)); } catch (e) { prog = { idx, manifest: null, rows: {} }; }
    try {
      if (!prog.manifest) {
        const mtext = await fetchText(rec.manifest);
        const mhash = sha256(mtext);
        const mOK = mhash === rec.manifestSha256;
        const mLenOK = mtext.length === rec.manifestLen;
        const parsed = parseManifest(mtext);
        // cross-check parsed rows vs record allRows (pin-bearing rows only)
        const recRows = (rec.allRows || []).filter((r) => r.path);
        const recMap = new Map(recRows.map((r) => [r.path, r.pin]));
        const parsedMap = new Map(parsed.rows.map((r) => [r.path, r.pin]));
        let setMatch = parsedMap.size === recMap.size;
        if (setMatch) for (const [p, pin] of parsedMap) { if (recMap.get(p) !== pin) { setMatch = false; break; } }
        prog.manifest = { sha256: mhash, len: mtext.length, ok: mOK, lenOK: mLenOK, parsedRows: parsed.rows.length, unparsed: parsed.unparsed, setMatch, recRowCount: recRows.length, rows: parsed.rows };
        await wr(progPath, JSON.stringify(prog));
        L("idx " + idx + " manifest " + (mOK && mLenOK ? "OK" : "MISMATCH") + " len=" + mtext.length + " parsed=" + parsed.rows.length + " unparsed=" + parsed.unparsed.length + " setMatch=" + setMatch);
      }
      // rows to verify: parsed manifest rows (source of truth = manifest pins), cross-check vs record too
      const parsedRows = [];
      {
        const mtext = await fetchText(rec.manifest); // re-fetch cheap; or use cached? use prog cache
        // use cached parse from prog.manifest? we didn't store rows. Store rows in prog next time; for now re-parse:
        const parsed = parseManifest(mtext);
        parsedRows.push(...parsed.rows);
      }
      const recRowByPath = new Map((rec.allRows || []).filter((r) => r.path).map((r) => [r.path, r]));
      let verifyRows = parsedRows;
      if (parsedRows.length > 15) {
        const n = parsedRows.length;
        const pick = new Set([0,1,2,n-3,n-2,n-1]);
        verifyRows = parsedRows.filter((_, k) => pick.has(k));
      }
      const todo = verifyRows.filter((r) => !prog.rows[r.path]);
      let i = 0;
      while (i < todo.length) {
        if (Date.now() - t0 > 38000) { L("BUDGET_STOP mid-scope " + idx); break; }
        const batch = todo.slice(i, i + 8);
        const results = await Promise.allSettled(batch.map((r) => fetchText(rec.kit + "/" + r.path)));
        for (let j = 0; j < batch.length; j++) {
          const r = batch[j];
          const res = results[j];
          if (res.status !== "fulfilled") {
            const emsg = String(res.reason);
            if (/rate limited/i.test(emsg)) { continue; } // transient: leave for retry
            prog.rows[r.path] = { pin: r.pin, status: "FETCH_ERROR", err: emsg.slice(0, 200) };
            continue;
          }
          const text = res.value;
          const hash = sha256(text);
          const rr = recRowByPath.get(r.path);
          prog.rows[r.path] = {
            pin: r.pin, gotHash: hash, gotLen: text.length,
            status: hash === r.pin ? "OK" : "MISMATCH",
            recStatus: rr ? rr.status : "NOT_IN_RECORD",
            recPinMatch: rr ? rr.pin === r.pin : null,
            recLenMatch: rr ? String(rr.gotLen) === String(text.length) : null,
          };
        }
        i += batch.length;
        await wr(progPath, JSON.stringify(prog));
      }
      const remaining = verifyRows.filter((r) => !prog.rows[r.path]).length;
      if (remaining === 0) {
        // scope summary
        const rowStats = {};
        let mism = 0;
        for (const r of verifyRows) {
          const pr = prog.rows[r.path];
          rowStats[pr.status] = (rowStats[pr.status] || 0) + 1;
          if (pr.status === "MISMATCH" || (pr.recPinMatch === false)) mism++;
        }
        const summary = {
          idx, kit: rec.kit, manifestOk: prog.manifest.ok && prog.manifest.lenOK,
          manifestSha256: prog.manifest.sha256, rowsVerified: verifyRows.length,
          manifestRowCount: parsedRows.length, sampled: verifyRows.length < parsedRows.length,
          rowStats, setMatch: prog.manifest.setMatch,
          unparsedLines: prog.manifest.unparsed,
          agreeWithRecord: mism === 0 && prog.manifest.setMatch,
        };
        await wr(BASE + "/results-" + idx + ".json", JSON.stringify(summary, null, 1));
        worklist.shift();
        await wr(BASE + "/worklist.json", JSON.stringify(worklist));
        L("idx " + idx + " SCOPE_DONE rows=" + parsedRows.length + " stats=" + JSON.stringify(rowStats) + " agree=" + summary.agreeWithRecord);
      } else {
        L("idx " + idx + " partial: " + (parsedRows.length - remaining) + "/" + parsedRows.length + " rows, resume next run");
        break;
      }
    } catch (e) {
      L("idx " + idx + " ERROR: " + String(e).slice(0, 300));
      break;
    }
  }
  return log.join("\n");
})
