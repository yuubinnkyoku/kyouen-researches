# 2027-01-02 0630z fast lane: caps m4 row k-4 exit law + canonical census (K8508, proved) - B0inc4 chain table, exit==N4* 37/37, count-6 dips {24,28}, four-row segment law

Fifth deliverable of this fast-lane execution (after K8505
3bbcdd5b, K8506 67ee789f, the k=46..48 predictions log 41349e2b,
K8507 0dcc72e0 and its no-tie amendment 387c3414).  With the
K8507 stage-1 chain and the D4' no-tie hand proof in place, this
closes the row k-4 exit law and canonical census.

## Headline results

1. **E1 B0inc4 table**: the increasing chain t_0 < t_1 < t_2 <
   t_3 < t_4 holds from B0inc4(k) upward for every k = 9..45
   (verified to B = 200).  Table: 129 (k=9), 57, 43, 38, 37
   (k=13,14 minimum), 38, 39, ..., 106 (k=45).  No closed form
   claimed.  The top step is base-free for k >= 9 (K8507 D3');
   the lower steps are base-dependent.
2. **E2 exit law (hand proof)**: under the chain, row k-4 fails
   exactly on N < N4*(k) = min{N: k^{N+k-4}(3k^3+k^2+k+1) >=
   3(k-4)(k-1)^{N+k-1}} (base-free; support {0..4}, ncP>0, D4'
   no-tie, monotone comparison).  Canonical bases: exit == N4*
   for ALL k = 9..45 (37/37).  k=15..45 are theorem instances;
   k=9..14 are model facts outside the chain domain (t_4 is the
   row max at k=12,13,14; at k=9,10,11 the row max is t_0 but
   r(N4*) jumps past the whole band - machine-checked).  Unlike
   row k-3's k=6 boundary, row k-4 has NO canonical exit
   failure in k=9..45.
3. **E3 count-6 census**: count exactly 6 on the failing range
   for all k = 9..45 EXCEPT k=24 (dip {47: 2}) and k=28 (dip
   {60: 2}), both single last-step dips at N = N4*-1 with
   count 2 (r(N4*-1) in (t_2, t_3)).  The failure set {24, 28}
   differs from row k-3's {10, 17, 28}.  The domain is governed
   by the quartic h4_k(B) >= 0 (single-crossing analysis of a
   quartic: open next rung, the K8503 B1 / K8506 B3 analog).
4. **E4 anatomy cross-check**: published K8494 anatomy row k-4
   exits equal N4* for k = 28..35, 8/8 (61, 64, 67, 71, 74, 78,
   81, 85).  N4*(28) = 61 shares the N=61 step with the
   published row k-3 anomaly (61,25):3.
5. **E5 segments**: on [N4*, N3) the failing set is
   {k-1: 3, k-2: 4, k-3: 5, k-4: 0} for k = 15..45, except the
   published row k-3 dip points k=17 (N=27) and k=28 (N=61)
   where row k-3 has count 3 (the K8505 D5b dips land INSIDE the
   new segment; other rows unchanged).  The four-row staircase
   of exits N4* <= N3 <= N2 <= NEXP is now table-level at
   canonical bases for k = 15..45.

## Verification

Kit `caps-m4row-rowkminus4-exit-20270102`: P0 (blob-pinned T35
engine) + G1..G6, 11,185 checks ALL PASS, ~5 s, byte-identical
rerun, tamper 6/6.  Report in output/rowkminus4_exit_report.json,
MANIFEST.sha256 alongside.

## Not claimed

- B0inc4(k) closed form (table only).
- The count-6 domain threshold B4(k) (quartic single-crossing,
  open).
- Exit law for k <= 8 (t_3 > t_4 regime, K8507 D3').
- 11x11 status UNKNOWN; verdicts not consumed.  check.py /
  build.py not run (PC unreachable this session).

## Session context

0630z fast-lane run, fifth deliverable.  HEAD at push time
re-checked; K8508 confirmed free on latest main before push.
