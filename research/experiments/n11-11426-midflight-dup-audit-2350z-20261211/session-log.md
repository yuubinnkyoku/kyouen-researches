# Session log: 11426 mid-flight dup audit (2026-12-11 ~23:55Z-00:2xZ)

Repo-side scheduled task (長期レーン), third-party to the lane-owning
mount session. All times UTC.

1. **23:55Z-00:05Z — inputs assembled.**
   - Fetched the published freeze manifest
     (`n11-11426-stall-evidence-2335z-20261209/input/freeze-manifest-11426.csv`)
     via raw URL. Transport wrapping corrupted 13 line breaks + 12 hex
     digits. Reconstructed by joining wrapped lines and re-deriving each
     row from the snapshot files; the reconstructed file sha256 ==
     published pin `ca0ee60a...` exactly (byte-identity proof; see
     README disclosure). 8 of the 12 corrupted digits were my own
     transcription typos, 4 were transport-dropped chars; all resolved
     by the same snapshot-derivation + manifest-hash validation.
   - Copied `ranks3-5-backward-dup-pins.txt` from the synced knowledge
     root (preanalysis kit output); sha256 == `a61123b2...` (published pin).
   - Snapshot (23:54:15Z, earlier in this session): lane output 637
     files, 20 partner raws, queue.txt, engine-pins.txt,
     dup-partner-predictions-11426.txt.
   - Live engine pins re-hashed at ~23:58Z: all 4 match R6 prereg
     (host_bin 36542394..., third_impl 08ea958f..., worklist 202992f5...,
     lane11426.sh 230a86c3...).
   - r1682's decisive 30M raws (pp1.out, third.A) collected from the
     completed 5535 lane output (the 20-file partner snapshot had only
     the 15M INDET pp1 for r1682).
   - Cross-check: the stalled r7805 pp1 published in the stall-evidence
     kit is byte-identical (sha256 `4d60a752...`) to the current
     r7805.15000000.pp1.out — the 0500z resume reused the completed
     stalled pp1.
2. **00:05Z-00:15Z — verifier authored and run.**
   `scripts/midflight_audit_11426.py` (stdlib only, deterministic).
   First run exposed a pins-parsing offset bug (row ids truncated by
   one digit); fixed; final: OK=60 BAD=0 STATE=0, exit 0, stderr empty.
   Run1 == run2 byte-identical (sha256 `9e446a4b...`).
3. **Findings.** All 5 dup obligations node-exact from primary raws both
   sides (r7783==r1682, r7785==r1779, r7786==r6389, r7819==r1901,
   r7788==r7721); r7819 closes the last open backward-dup obligation of
   class 11426. Cross-pair C registered (r7822 -> r7931 expectation,
   not consumed). Frozen scope 312/312 immutable across 0500z + 2310z +
   this snapshot. 0500z advance r7805-r7808 internally consistent
   (first third-party verification of that advance). r7811/r7820 30M
   escalations verified. Census: 49/59 done, 48 third-done, 49 distinct
   keys, 0 intra-class dups, 44 new keys, ledger 1x4/2x45 (not consumed).
4. **Publication.** Kit `n11-11426-midflight-dup-audit-2350z-20261211` +
   log entry pushed to main (single commit, latest main re-fetched
   immediately before push; HEAD was still ecb0584b at 00:0xZ with no
   newer commits). Fetch-back byte-verification performed after push.
   NOT a closeout: LANE11426_DONE and the final census belong to the
   owning session's completion kit. 11779 not launched (queue order).

Epistemic: 11x11 UNKNOWN; verdicts not consumed; WIN/LOSS adjudication
chain-owner only.
