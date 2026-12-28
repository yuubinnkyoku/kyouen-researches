# n11 third-party raw audit (0220z long-lane, 2026-12-28)

Independent third-party re-parse of the 0020z-lane n11 battery publishes as
of ~02:45Z 2026-12-28, from a fresh git-blob-exact bridge of main. The parser
(`audit_indep.py`) was written from the published raw formats directly and
does not import any kit audit script. 139 checks, 139 PASS, 0 FAIL.

Scope and results (`audit-results.json`):

1. **34839 closure (STOP_AT_WIN terminal 3/62, closure 98b887a2)** - all 3
   keys re-parsed clean. **962146 WIN(1) @15M two-impl** (gate pp1-pp4
   node-exact 2,476,597 result=1; third A/B pair-identical 2,871,729 /
   ttHits 1,558,777 / ttOv 23,079 result=1; legal 78=78; stop-first-win
   present), 961471 and 956654 LOSS(2). Verdict CSV (CRLF 353B, git blob
   e8bb3415...) concordant with raws on every row; merge counts 12 gate /
   6 third rows; k18cal START+END brackets on the engine pins.
2. **34849 dual keys** - 962312 / 887174 / 962222 LOSS(2) confirmed as
   **node-exact cross-kit reproductions** against the 34848 / 30541 / 34812
   partner kits respectively (gate and third rows field-identical excluding
   wall_s); 957066 LOSS(2) cold first-measurement clean.
3. **34848 962220 30M third-escalation** - the 218829/660015/185861
   precedent pattern verified. **New finding**: the 962220 raws are fully
   **node-exact across the 34812 and 34848 kits** (all 4 gate rows and all
   4 third rows field-identical excluding wall_s), which is stronger than
   the 0020z-lane "verdict-concordant, protocol-path-dependent, not
   node-exact" characterization and strengthens the LOSS(2) evidence for
   the dual key {34812, 34848}.

Disclosure: the local bridge copy of `costchild-verdict-34839.csv` is
LF-normalized by the sandbox write tool (known artifact); the CRLF original
on main was verified by restoring CRLF locally and matching the git blob
SHA-1 against the main listing (e8bb3415d58e947902e82ce2c189836f7910a629).

Epistemic state: 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right.
