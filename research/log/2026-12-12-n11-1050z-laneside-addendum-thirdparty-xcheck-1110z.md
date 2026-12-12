# 2026-12-12 n11 1050z laneside addendum third-party xcheck (1110z session)

Third-party verification of the 1050z raw-record addendum kit
(`research/experiments/n11-20417-20423-laneside-xcheck-rawrecord-addendum-1050z-20261212`,
commits 4d6f8226 + e074f3a9), published as
`research/experiments/n11-1050z-laneside-addendum-thirdparty-xcheck-1110z-20261212/`
(7 files; fetch-back git blob SHA 7/7 byte-exact). Lean kit by design:
the 146 verified kit files are already published byte-exact in the repo
(128 of them byte-identical to the 1015z kit transported in the 1045z
kit), so the verifier resolves them from a repo checkout or env.

## Results (XCHECK1110Z_OK=11 BAD=0 SKIP=0, deterministic x2, exit 0)

- MANIFEST rehash 145/145; git blob SHA transport 146/146.
- Verifier (byte-identical to the 1015z kit verifier, sha256 2d94819e)
  rerun self-contained twice: byte-identical to BOTH published
  transcripts (full byte-identity incl. path echoes reproduced in
  output/1050z-exactpath-rerun.txt), FINAL 35 OK / 0 BAD / 4 PENDING.
- OB-e discharge confirmed: 20417 r6884 == partner r912, gate
  2 2448637 15000000, third pair-identical 2748333, full raw-record
  identity both axes (pp1 + third.A), zero conflicts.
- Cross-kit lineage: 128/128 shared input files byte-identical between
  the 1015z and 1050z kits.
- **Fetch race caught by the blob-pin axis**: the owner's addendum
  commit e074f3a9 (10:57:10Z, README cross-reference + MANIFEST update)
  landed while this session's first fetch was in flight; the stale
  README/MANIFEST copies failed the X2 blob-pin check, were re-fetched,
  and the verification was redone from the current bytes. No conclusion
  was drawn from the stale copies. This is the transport-provenance
  axis doing exactly its job against concurrent publication.

20417 lane obligations: 5 of 6 backward discharged (r6849, r6851, r6869,
r6876, r6884), remaining r6894 (forward, no pin yet) + mutual
r6896==r6951; 20423: 2 of 5 backward discharged (r6907, r6909),
remaining r6927, r6936, r6942. Lanes still in flight.

## Epistemic state

11x11 empty board UNKNOWN. Verdicts NOT consumed; WIN/LOSS adjudication
is chain-owner only; nodes are df-pn ledger counts, not distances.
check.py/build.py not run (no repo checkout in sandbox; n11-lane
convention). The user's computer was not reachable (scheduled task
run).
