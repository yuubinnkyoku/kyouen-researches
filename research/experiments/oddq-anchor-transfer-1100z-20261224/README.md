# oddq-anchor-transfer-1100z-20261224

ANCHOR-TRANSFER: unified half-bit (secant+tangent) via Y-anchors,
rho anchor-swap (crossed/parallel), and the rho-transfer of the E matrix
(K3181) verification kit (1100z fastlane, 2026-12-24; continuation of the
0800z SEC-CHAR / 0830z NEG line).

## Contents

- `notes/notes-1100z.md` — proof notes: UNIF-HALFBIT (unified secant+tangent
  half-bit rule delta = chi(-1)chi(det(Y_i,g_c)); tangent part proved via the
  VIETA degenerate limit y0 = -(C*beta+2A*alpha)/(2*alpha^2) = -+s/alpha plus
  TANSEC; C=0 rows need A-scaled anchors Y1 = A*Nu, Y2 = A*(lam^2*Nu-4*Nv)),
  ANCHOR-SWAP (Y_i^{rho a} = kappa_i tau_K Y_{sigma(i)}^a, sigma in
  {id,swap}, invariant kappa1*kappa2 = Y1Y2_{rho a}/(eta Y1Y2_a) with
  chi = -1; parallel variant first at q=17), RHO-TRANSFER (E[rho a][P] =
  chi(-1)(-1)^{m+isB+flip} chi(kappa1) vhat_a(ehat) u[P]^eps2 — the rho row
  of E reconstructed from row a's own chart), T3-RANK1 => UW route, disc law
  gamma_q = -chi(-2), EPS-XOR.
- `scripts/verify_anchor_transfer.py` — independent verifier against the
  odd-q norm model (oddq_norm_model / oddq_norm_model_fast /
  oddq_census_q19 / probe_t3proof chi): claims C1 (unified half-bit, all
  secant+tangent classes, C=0 rows included), C2/C2b (anchor swap with
  crossed/parallel variant detection + chi(kappa1*kappa2) = -1), C3 (T1c),
  C4/C4b (rho-transfer derived formula per entry, tangent subcases),
  C5 (T3 rank-1 rectangle test), C6 (eps-xor), C8 (T3-UW:
  T3(a,P)T3(a,sP) = w_a w_{rho a} = chi(-1), the K3179 UW statement),
  C7 (disc law zero-set + chi level + gamma_q).
- `scripts/check_xi_closed_form.py` — addendum: checks the xi(P) closed form
  xi(P) = [(P+h) mod ncls < (d-P-h) mod ncls] against the xi table in
  outputs/anchor_transfer.json (no geometry rebuild needed).
- `outputs/anchor_transfer.json` — full verification output, q in
  {5,7,11,13,17,19,23}, ALL PASS (0 failures on every claim; totals in the
  notes §7; 435 rho-transfer entries).

## Reproduce

```
python3 scripts/verify_anchor_transfer.py 5 7 11 13 17 19 23 --json outputs/anchor_transfer.json
```

Requires oddq_norm_model.py, oddq_norm_model_fast.py and oddq_census_q19.py
from the cprime-core kit on the path (see MANIFEST-dependencies.txt); run
from a directory containing those scripts in `scripts/` (same layout as
research/experiments/oddq-cprime-core-0400z-20261224). The fourth import,
probe_t3proof.py (chi/sqrt_fq), is VENDORED in this kit as of addendum 2
(1130z): the original 1030z-session file was never published, so the kit
as first published was not runnable from a fresh checkout; the vendored
copy reproduces the published output tables byte-exact (q = 5..19
full-record checked, root convention: x^((q+1)/4) for q = 3 mod 4,
min-root for q = 1 mod 4).

## Claims status

- UNIF-HALFBIT: secant = K3176 SEC-CHAR (proved, 0800z kit); tangent C!=0
  proved here (algebra level, notes §1); tangent C=0 verified only.
- ANCHOR-SWAP, T3-RANK1, disc-law chi level with gamma_q = -chi(-2):
  verified q <= 23, not proved.
- EPS-XOR: derived from T1c with the closed form
  xi(P) = [(P+h) mod ncls < (d-P-h) mod ncls] (notes section 6.1, QED;
  addendum checker scripts/check_xi_closed_form.py, 51 pairs 0 mismatch);
  the P-only property itself is also verified by the main verifier's C6.
- T1c: derived (disc law + t-identities, 0830z session) + verified q <= 23.
- RHO-TRANSFER: derived (elementary given UNIF-HALFBIT + ANCHOR-SWAP +
  T1c; notes §4), per-entry verified q <= 23.
- T3-RANK1 + mu(sP) = chi(-1)mu(P) => UW (K3179): implication elementary,
  both ingredients verified (UW itself verified to q=61 in the 0930z kit).

Addendum 3 (1130z, separate kit oddq-t1c-proof-1130z-20261224): the disc
law listed below was already PROVED (K3174 Theorem PN / PN-eps, published
0540z, before this kit) — the 'not proved' residual was a miss on our
side; T1c is now PROVED (K3183, elementary composition of K3174+K3177+
K3099) and the EPS-XOR closed form with it. Current statuses live in
K3181/K3183; the claims-status list below is the original 1100z record.
The q=23 reproduction of this kit (byte-exact, with the vendored
probe_t3proof.py) is certified in the 1130z kit outputs/at_repro_q23.json.
