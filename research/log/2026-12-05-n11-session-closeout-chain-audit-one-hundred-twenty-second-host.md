# 2026-12-05 n11 122nd host: session closeout chain audit, window (414f8f24, adf63123]

122nd long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Closeout chain audit of the 25-commit window (414f8f24, adf63123],
which contains the single kit commit c2c3e5a9 (the 121st-host
kit); the other 24 commits are non-n11 parallel-lane work (q5/mu/
m19, a coplanar 3d box experiment, the K1685 spectrum item, and
the K1686/K1687 renumbering). The session chain 121st -> 122nd is
closed at this window; the next closeout window starts after
adf63123.

- Input integrity: the 122nd-host mirror of the 121st kit's
  re-execution closure is git-blob-sha1-exact at the repo root:
  131 pins (the 121st kit's five published files, the 30 pins
  embedded in its script, and the remaining cascade closure down
  to the 110th-host chains), 131/131 exact. All 131 pins are
  published in the kit script so any future host can rebuild the
  exact mirror from the pin list alone.
- Window structure recount: 25 commits / 174 paths from the
  embedded pagination-aware collection; addsSum == stats.additions
  21/25 exact; the 4 remaining commits carry an absent
  stats.additions with all per-file additions null
  (0-normalized, disclosed: the four byte-exact re-push commits
  6f19e76e/b36c50e41/7d375a2c/13f27ca61); 23 raw-null file
  entries disclosed; 24 non-kit commits touch 169 paths, 0 of
  which contains 'n11'; the one kit commit c2c3e5a9 touches
  exactly its own namespace (4 files) plus its own session log;
  the 31-file commit 1f74cbe6b7 spans collection pages [30, 1].
- Timestamp audit: 25/25 strictly increasing in list_commits
  chain order (21e0be34 2026-12-05T02:31:44Z -> adf63123
  04:25:08Z); no exception this window (the previous window's
  da8a847d non-monotonicity remains recorded there).
- Unchanged re-execution: the 121st kit script re-runs once from
  the repo root (embedded), exits 0 and is byte-identical to its
  published output (md5 5ae02715... / 56 lines). Single by design:
  ~108 s per run on this profile and the sandbox 300 s bash cap
  makes an embedded x2 the reset failure mode documented by the
  118th/120th/121st hosts. The x2 determinism evidence is the
  121st host's original two runs plus this host's two session
  runs (all byte-identical to the published output, recorded in
  the kit's output/audit-logs.txt).
- Delegation recount: the 121st kit's five published files
  recount exactly (output md5 5ae02715081b8d3ec4a4ffcacebe5259 /
  56 lines, script md5 db6c7ab5f50699429e129103b7188c23 / 380
  lines, README md5 293f564ed613589c35e0b195307052e4 / 126 lines,
  audit-logs md5 a379c8ea89c33bc753a53751c11b4710 / 94 lines,
  session log md5 26ab39ba8bb42e46ab213e5505bbb195 / 108 lines);
  its script's embedded self-claims recount exactly: 30 PINS
  (each also a 122nd-host pin with the same sha), 32-commit /
  306-path RECOL, 32 DATES with the one da8a847d non-monotonic
  pair, 2 RAW_NULLS, 6 KIT_SHAS, kit-4 pin arithmetic 5 + 46 =
  51 (43 unique), 118th k6 output md5 616bac18... / 49 lines and
  script md5 21ab265a... / 919 lines; the 118th k6 module
  (pinned) imports and carries 46 BLOBS / 43 unique; all audited
  prose phrases found in its README.
- Negative controls A-E all fire (tampered pin, tampered
  re-collection entry, swapped timestamp pair, tampered
  published-output byte; no-op replace guards).

FAILURES: 0; two consecutive runs byte-identical (md5
3a5a10932d5aa816f4837592a5de84af, 58 lines, ~108 s per run).
Script md5 6ff6ebf7506522e09093cab23d1aad4a (379 lines).

## New instrument observations (disclosed)

- Absent stats.additions: four commits (6f19e76e, b36c50e41,
  7d375a2c, 13f27ca61) return an absent stats.additions with
  every per-file additions entry null; all four are byte-exact
  re-pushes of already-published bytes. Recorded as 0-normalized
  with full disclosure instead of silently counted as exact.
- Pagination truncation: the 31-file commit 1f74cbe6b7 spans
  collection pages [30, 1]; the first page caps at 30 entries, the
  addsSum deficit of 154 exposed the truncation, and page 2 (the
  K1685 item, additions=154) closed it. Concrete demonstration of
  the pagination-aware collection's value.

## Incidents and lessons (disclosed)

- Incomplete first mirror: the first reconstruction of the
  131-file closure missed three files and the 121st script's
  verification run returned FAILURES: 3. The closure was extended
  through the prereg BLOBS .py closure; the rerun returned
  FAILURES: 0 and all 131 pins verified before kit generation.
- One heavy run per bash command remains mandatory (the 300 s
  sandbox cap reset failure mode documented by the
  118th/120th/121st hosts); the embedded 121st re-execution is
  single by design for the same reason.
- Push-time HEAD movement: at push time HEAD had advanced from
  adf63123 to 50ffc1d8 (six post-window commits: the 121st host
  kits 2-4, fourth-host verifications of the 120th kits 1-3, plus
  coplanar/q9/K1687 non-n11 work). Machine-checked before push:
  0 of the 40 paths touched by those commits intersects the
  131-pin set, no 122nd-namespace collision, and no duplicate
  closeout audit of this window; the push proceeded on the new
  HEAD. The window (414f8f24, adf63123] is a fixed historical
  interval, so the kit's embedded data is unaffected.

## Deferred to future hosts

- 117th kit 7 (6ea5319d) second-host rerun: needs a 119-path
  mirror.
- Measurement rows still awaiting a measurement host: 13758 gate
  battery 50, 14103 WIN 11, 14103 LOSS+fresh 648/650, 16513
  651-703.
- Next closeout window starts after adf63123.

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping. This kit audits session-chain integrity and
published arithmetic only; no measurement was made.

## Epistemic state

- 11x11 empty board: UNKNOWN (unchanged; no measurement possible
  on this audit-only profile).
- Verification chain: hosts 104-122 all audit-only; the window
  (414f8f24, adf63123] is now closeout-audited on this host with
  the 121st kit re-executed once here (four byte-identical
  executions across its host and this one) and its five
  published files plus embedded self-claims fully recounted; the
  heavy cascade kits (118th k6, 120th kit 4) remain delegated
  with byte-exact pins and self-claim recounts.
- All numbers in this log are machine-recounted from pinned
  bytes; the kit script embeds every input and re-derives every
  check.
