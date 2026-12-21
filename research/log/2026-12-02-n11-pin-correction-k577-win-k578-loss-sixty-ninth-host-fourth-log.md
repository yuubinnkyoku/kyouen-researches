# n11 PIN CORRECTION for the 69th-host second/third logs + k577 class-1518 lane first WIN scratch + k578 LOSS (worklist 263..264, two-impl agree) - SIXTY-NINTH HOST FOURTH LOG (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634, 8785, 1518 included)
remain UNKNOWN. Nothing in this log adopts a verdict, flips a class
status, or claims a board outcome. All rows are adoption-pending
pre-adoption scratch.

## 1. Pin correction (hypothetical extension pins in the second and third logs were computed on an incomplete base)

While rebuilding the chain after a sandbox reset (below), this host
found that the hypothetical extension pins published in the
**second log (k553..k564, commit ea94a771)** and the **third log
(k565..k576, commit d59cfcac)** were computed on the WRONG base:
k540-end plus only the new rows of that log, silently OMITTING the
36 rows k541..k552 of the first log. The published row counts in
those sections were correct (7,461..), but the sha256 values
correspond to the incomplete base. The first log's own pins
(k541..k552, commit 8ae5e62f) were computed correctly and are
unaffected. All verdicts, keys, node counts, third-pair counts, csv
shas and raw shas in all three logs are unaffected; ONLY these
owner-pending hypothetical pins are corrected here.

Corrected pins (full base k314-end 81bd431e + k315..k576 ladder,
i.e. the same 7,448-row k540-end state plus all ladder rows in k
order; verified by reproducing k314-end, all 225+ published ladder
pins through k552, and the first log's k552-end 307b3bf0 byte-exact
before continuing):

- k553-end 57b99d321d11e49b45805696a3b2da29113b968a3e3c9aebece469eb9990db54 (7,461 rows)
- k554-end 34ef1afc0a8fdff64446c3eedc97199a77624bad02f2072127f67735a98ecfe7 (7,462)
- k555-end 23054e276e4d8459f84a3c01733443097318454871413d5ab2e720821547899d (7,463)
- k556-end 7324a6426801d393fb048e7dcbd05300ae47facf3532fec83b852bdf0c114ff5 (7,464)
- k557-end 273e2c91b3fa3e3611088e8c123d31541193989fd380fac3623121a776caa332 (7,465)
- k558-end 2b6a17a48d9aa0662b60d9a9babd8eb0765ab4dce3939d5815a012e7fa6d5b22 (7,466)
- k559-end 0b24d4e3b1a6958c367f293b465a29b77ed006e44dc50f534b8a9ef8c9817134 (7,467)
- k560-end 3c5ac8a4d5997564965a2445e9108939b0f5d8bde200b0bfd8c170e4bcaff704 (7,468)
- k561-end 1322e4fd0135c301ea4ec316b9a91f12ddd4f117c3fdba65e3cdf77490029841 (7,469)
- k562-end cc17e28f17e9a94cc568f68f7cef57d1a7fb8a3e3bce4ddd960591245412c247 (7,470)
- k563-end ceaa013b7ee75d4b280bfe8dfb86a56bbc023f01c5c6e1ea80c234dcffbbc2a8 (7,471)
- k564-end 34cf43ca7d06ed8f6e1a04b91f302020df1f2f1dc88111b8f6b8733afeb222d3 (7,472)
- k565-end 0abea34867273c36240ed3151834b886a856c02e289228d17ab2cf0c2776b0f0 (7,473)
- k566-end 57992adb39ad62d3bff2cd5d97f0fe379a265840cc31657aa034128f6c454b10 (7,474)
- k567-end 76da1f1ad8ddc63f00df8c967c4401f97829ffc6476d757c2e8599e67598489f (7,475)
- k568-end 2eb7157a35359933204bc2142472c7fb1013984db2bce2d8b2ac674ba8477be0 (7,476)
- k569-end af976d268e9d5677416c8fb6e93d2aec3b2690f3747ae06d48984146dd93741f (7,477)
- k570-end 58b604f3d6fc2952b670c60a9b57fc222107fdede71375e5c8d6152a7bd37d86 (7,478)
- k571-end 07922db06b4cb847699e96bc236a39532c9c2dd28aa0422b2736a2ffec066a42 (7,479)
- k572-end fb1c36bcf203ab94c990ae22b0c28876ee61c756502bd252af9406e740dec580 (7,480)
- k573-end 5ca73b6a35c920c07957522e9be7325e72643efcf49bc0a5a2ef88b120090569 (7,481)
- k574-end 542489cd675be58342cb4bc457bc00db1e8567642110fc6b9c0968f032fbcb8d (7,482)
- k575-end 4b0e4b7f4ebbf03f444df157a6b9bbbe7699cdf37142f7b70df6f8fe71d21a95 (7,483)
- **k576-end 30a4f53af08a2b5dd64ac6eb8a4c7a30783c7de4c4401f5272b61b5db5cb6015 (7,484 rows)**

Root cause: the per-log pin helper scripts each reloaded the
k540-end cache file and inserted only that log's rows, instead of
continuing from the previous log's end state. Lesson: per-log pin
helpers MUST load the previous log's end state (or rebuild the full
ladder every time), and the row-count invariant printed next to each
pin (7,460 vs the correct 7,472+) was the telltale that went
unchecked.

## 2. New measurements: worklist probe_order 263..264 (k577, k578)

Measured BEFORE the sandbox reset under the same battery protocol
(gate 4 fresh-cold passes at budget 15M + third_impl pair, cap 15M,
wallcap 260, memo-power 22). The reset destroyed the raw output
files; the values below are the session-record measurements. Both
rows: gate 4/4 node-exact, third pair node-identical, legal derived
== advisory, third tt clean, quads=95670, no truncation within
budget, no 15M-cap INDET.

| row | wl order | key lo:hi | legal | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | ttOverwrites | csv sha |
|-----|----------|-----------|-------|---------|------------------------------|-------------------------------|--------------|---------|
| k577 | 263 | 1153484455030030336:0 (s5 69347) | 80 | **WIN(1)** | 4,718,280 | 5,392,392 / 5,392,392 | 1,261,213 | 8d8c517b |
| k578 | 264 | 1188950302095572992:0 (s5 69348) | 84 | **LOSS(2)** | 2,638,884 | 2,966,063 / 2,966,063 | 38,500 | c07e3603 |

**k577 is the first WIN row of the class-1518 lane** (33rd row of
the lane): gate 4/4 fresh-cold WIN(1) node-exact, raw shas bdbe42bcdc
x3 + 6039e03d77 (wall_s 10/11 straddle, replay fields identical),
and the third implementation independently returns WIN(1) with
node-identical clean pair, both implementations completing within
the 15M cap (no 30M escalation needed). Two-implementation
agreement on a WIN row; adjudication remains with the chain owner.
k578 raw shas a08440aa90 x3 + fbeda1831e (6/6/6/5 straddle); third
wall_s r0/r1: k577 19.51/19.19, k578 11.16/11.18.

Measured scratch tally after this log: class 1518 **33 LOSS vs 1
WIN** (k545..k578; the WIN row k577 is owner-adjudication pending).
Class 8785 55 LOSS vs 1 WIN (unchanged, segment fully consumed).
All adoption-pending; class 1518 remains UNKNOWN.

## 3. Hypothetical chain extension pins for k577/k578 (owner-pending)

- k577-end eb221cf3629eee57c496bf47843bb0ab0186b559e6a907cf3fde57acdc754498 (7,485 rows)
- **k578-end eebd625893bfc5692b07e03cdb84757477c7d6dbc51acaa577cd172ba578fb11 (7,486 rows)**

Chain rows appended this log (all adoption-pending, gate-node
counts):

```
s5verdict,1153484455030030336,0,5,1,4718280 (k577)
s5verdict,1188950302095572992,0,5,2,2638884 (k578)
```

## 4. Sandbox reset (experimental fact)

The sandbox reset during the k579 battery, destroying the working
tree (the 60th..64th-host precedent failure mode). All published
data (three logs) were already on main; k577/k578 were recovered
from the session record; the environment was rebuilt from published
bytes only for the pin recomputation (chain rebuild verified
byte-exact against k314-end, all ladder pins through k552, and the
first log's k552-end).

## 5. Next worklist entries (probe_order 265..266, class 1518)

265 = s5 69349 `1224979099114536960:0` legal 78, 266 = s5 69350
`1297036693152464896:0` legal 85 (all class 1518,
class_unknown_now 51, closure_first 26, closure_third 28; from the
machine-regenerated worklist 202992f5).

## Status guards

- 11x11 empty board: UNKNOWN (unchanged).
- k577 WIN(1) and k578 LOSS(2) are adoption-pending scratch; no
  verdict adopted, no class flipped. The k577 WIN row's
  adjudication belongs to the chain owner, as with k444/k487/k489/
  k490/k492/k496.
- Node counts are df-pn bookkeeping, not distance or depth claims.
- The pin correction touches only owner-pending hypothetical
  extension pins; no measurement, verdict, or adopted state changes.
