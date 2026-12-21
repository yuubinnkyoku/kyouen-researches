# n11 1155z kits third-party xcheck (1250z session, 2026-12-16)

Independent third-party verification of the three kits published by the 1155z
session, performed by the 1250z session on a fresh fetch from `main`
(commit 38c44a47 state or later; no local staging trusted). Method per kit:
X0 = fetch every published file, `sha256sum -c` against the kit's own
MANIFEST-sha256; X1 = rerun the kit's own verifier/script 3x, compare
byte-for-byte with the published run outputs; X3 = claim-order check from
commit metadata.

## Results (all PASS)

| kit | X0 MANIFEST | X1 rerun 3x | published match |
|-----|-------------|--------------|-----------------|
| n11-185th-indefesc-third-1155z-20261216 | 43/43 OK | INDEFESC1155Z_OK checks=71 BAD=0, exit 0 | verify-run1/2/3 byte-identical, md5 e52ccc8fd5b65b73d0a8464711a61861 |
| n11-x5current-1240z-20261216 | 7/7 OK | X5CURRENT1240Z_OK checks=28 BAD=0, exit 0 | x5run1/2/3 byte-identical, md5 88e1591635c00f81b8590a94dff8dbb3 |
| n11-8816-10237-midflight-audit-stall-1155z-20261216 | 6/6 OK | AUDITLANES1155Z_OK checks=422 BAD=0, exit 0 | auditrun1/2/3 byte-identical, md5 5b7212bdd44395178f1d39e069b59996 |

X3 claim order (indefesc): claim commit 5919d76d committer date
2026-12-16T11:59:42Z < battery.log first measurement 12:00:30Z. Confirmed.

## Notes and disclosures

- The indefesc xcheck was performed twice: before the ~13:00Z environment
  reset (scratch wiped) and again after it from a fresh fetch; both runs
  produced the identical md5 e52ccc8f... (verifier determinism across the
  reset).
- The x5current rerun required the 0930z baseline walk staged next to the
  script (the kit publishes only its sha256 pin). It was fetched from the
  0910z r26286 kit (`n11-r26286-duppin-side-0910z-20261216/evidence/
  walk-index-0930z.txt`) and hash-matched the pin 59f37e45fa3ffbe2b0e5f2c
  409b90fb428ce1dc9d46b7142d7eac4f1c994d647. The 1240z walk
  (c0de406ca0ff524d854341c7aa0d6cbed78ee676c938c4a781059b2ab73df5a5) matches
  the kit evidence pin.
- The audit kit rerun ran against the live (still stalled) 8816/10237 lanes
  on the knowledge mount; the auditor is read-only and the lanes were frozen
  at the same 17+21 row state, so the byte-identity is expected and confirmed.
- This complements the 1230z xchecks (indefesc kit XCHECK1230Z_OK 31/0 +
  independent cold re-measurement of all 9 third runs EXACT; triple-lane
  frozen audit rerun f9f486bb). The audit-kit xcheck here is the first
  external rerun of the 1155z midflight audit kit (d8928a18) specifically.

## Epistemic state

Verdicts NOT consumed; all rows adoption-pending scratch; result=1/2 is a
per-row engine result, not a board verdict. The 11x11 empty board remains
UNKNOWN.
