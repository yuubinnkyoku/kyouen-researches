# n11 4137 lane r2281 WIN-form 60M escalation battery (2026-12-13 0900z): gate-indef-30M row RESOLVED as WIN-form

Side escalation battery resolving the class-4137 lane's first
gate-indef row, r2281 (probe worklist row 2281, key
`1729945206863695876:0`, legal 96, stones 5), published by the
0822z-0845z takeover session (same session as the r2280 60M kit).

## Situation

The lane driver measured r2281 as gate 15M 4/4 INDET -> 30M
escalation -> **gate 30M 4/4 node-exact INDET** (budget exhausted,
result=0, nodes=30,000,000), third A 15M/30M both runlimit:cap
INDET. Lane records: `.done` = `0 30000000 30000000 indef`,
`.third.done` = `0 30000001 30000000 indef`. Under the lane
protocol this row assembles as unresolved.

## Side battery (this session, 08:49-09:06Z)

Pinned `host_bin` (sha256
`36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`)
gate 60M, 4 independent passes, then pinned `third_impl.js`
(sha256 `08ea958ff59c3234...`) pair at 60M:

- **gate 60M 4/4 node-exact result=1 (WIN-form) @ 30,929,258
  nodes** — all four passes identical `96,0,60000000,1,30929258`.
- **third A 60M: result=1 @ 36,424,190 nodes, clean** (wall 233.10s)
- **third B 60M: result=1 @ 36,424,190 nodes, clean** (wall 218.81s)
- pair node-identical on fields 1-8,10- (wallS excluded): PASS
- two-implementation agreement gate(1) vs third(1): AGREE
- node ratio third/gate = 1.1777, inside the published noderatio
  band [1.1176, 1.2060].

Raw transcripts: `output/esc.log`, `output/r2281.60000000.pp1-4.out`,
`output/r2281.third.A.60000000`, `output/r2281.third.B.60000000`,
`output/r2281.esc.done`; summary `output/battery-check.txt`;
driver `scripts/run60m.sh` (resume-safe per-pass guards).

## Pattern finding (measurement-based, 2/2 in class 4137)

Both WIN-form rows found so far in this class resolve just ABOVE
the lane's 30M cap:

| row | gate nodes | third nodes | lane 30M protocol outcome |
|-----|-----------|-------------|--------------------------|
| r2280 | 25,791,918 | 30,786,090 | gate WIN(1), third INDET |
| r2281 | 30,929,258 | 36,424,190 | gate INDET, third INDET |

The 30M cap systematically under-measures this class's WIN-form
rows. Recommendation for the assembly session and future lanes:
escalate gate-indef-30M rows to 60M (2/2 resolved there in this
class), and size the third cap at >= 1.21x the gate cap (noderatio
band upper bound 1.206).

The lane's own r2281 files are NOT modified; the pinned assembler
(15M/30M caps only) is unaffected. The assembly session for class
4137 should read this kit (and the r2280 kit) as the resolution
records for these two rows.

## Epistemic status

Verdicts NOT consumed; adoption-pending scratch; WIN/LOSS
adjudication chain-owner only; nodes are df-pn ledger counts, not
distances. Standard 11x11 empty board remains UNKNOWN.
check.py / build.py not run (no repo checkout; n11-lane
convention). The user's computer is not reachable (scheduled
task); publication is via the GitHub API only.
