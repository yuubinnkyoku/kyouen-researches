# oddq-kapchi-ext-1308z (2026-12-24): KAP-CHI-EXT — the 10-4 chi-level bit investigated to exhaustion

1308z fastlane session, third addendum (after K3188, K3189, K3190,
same session). Follows up on the K3190 erratum: the one residual bit
of K3187 10-4, u_a = chi(kap_1^a), is probed with two proved
lemmas and a decisively extended negative search.

## Result

- **N-ANCHOR-GEN (proved)**: chi(N(y)) = (-1)^{cls(y)} for ALL
  y in K*. Every "norm character" factor in any pool is just a
  class parity; scale information never enters via norms. (The
  K3190 18-factor pool contained chi(N(Nu)) and (-1)^{cls(Nu)}
  -- the same factor twice.)
- **C0-KAP (proved, 11/11)**: on C=0 rows, Y1 = A*Nu gives
  u_a = chi(A)*chi(kapNu) -- the 10-4 bit reduces to the scale
  character of Nu. No analogous factorization on C!=0 rows
  (Y1 = C*n + 2(A-s)*Nu is a composite; the same expression fits
  only 23/40 C!=0 rows).
- **Extended negative search (computed, NOT a nonexistence
  proof)**: a 33-factor pool (the original 18 plus the scale
  characters chi(kapNu/Nv/N), class parities of Nv/n/W, six
  mod-4 class bits, chi(A-s), chi(A+s), chi(N(n)), and the frame
  scale character chi(kapW)), all products of <= 4 factors
  (GF(2)-linear in the factor log-bits), tested against
  u_a, chi(kap_2), chi(r) on all 51 rows and on the 40 C!=0
  rows alone, plus the pair product u_a * u_{rho a} on the 27
  rho-pairs. NO candidate fits anything (best 38-39/51,
  31-32/40, 24/27). The best candidates consistently involve the
  new scale characters (chkapN, chkapNv) -- strong correlation,
  no exact product formula.
- **Strategic conclusion (observed)**: after two independent
  negative searches, the kappa_1 chi-level value formula likely
  does not exist as a small product of chi-invariants.
  RHO-TRANSFER (K3181) should be restructured: all PAIR-level
  products are already proved (C2b, SCALE-C2B), so if the
  transfer only needs pair products, 10-4 becomes unnecessary;
  the chart rank-1 identity (1100z 8-4) may subsume the rest.

## Contents

- `notes/notes-1308z-kapchi.md` -- proof note (N-ANCHOR-GEN,
  C0-KAP, the extended search, strategic conclusion, epistemic
  status table, residuals).
- `scripts/probe_kap_ext.py` -- extended row extraction: same
  rows as the K3190 probe plus cls/kap/N of the non-anchor row
  elements (Nu, Nv, n), frame data (clsW, kapW, NW, eta), per-row
  records for q = 5..23 (51 rows).
- `scripts/search_kap_chi_ext.py` -- the 33-factor <= 4-factor
  product search (all rows / C!=0 rows / pair product).
- `scripts/check_kapchi_ext.py` -- verification: N-ANCHOR-GEN
  (Nu, Nv, n, W), N-ANCHOR on the anchors, C0-KAP, CLSW-ODD.
  ALL PASS.
- `outputs/kap_ext_q5-23.json` -- extended per-row records.
- `outputs/*.log` -- run logs.

## Reproduce

```sh
# dependencies (not vendored): oddq_norm_model.py,
# oddq_norm_model_fast.py (oddq-cprime-core-0400z-20261224/scripts/),
# oddq_census_q19.py (oddq-anchorinv-1330z-20261224/scripts/),
# probe_t3proof.py (oddq-anchor-transfer-1100z-20261224/scripts/).
# Copy them into scripts/ (see MANIFEST-dependencies.txt), then:
python3 scripts/probe_kap_ext.py 5 7 11 13 --json outputs/kap_ext_q5-13.json
python3 scripts/probe_kap_ext.py 17 19 23 --json outputs/kap_ext_q17-23.json
# merge the two JSONs into kap_ext_q5-23.json, then:
python3 scripts/search_kap_chi_ext.py outputs/kap_ext_q5-23.json
python3 scripts/check_kapchi_ext.py outputs/kap_ext_q5-23.json
```

Expected: search NONE for all targets/settings; checks ALL PASS.

## Items

K3191 (new), K3187 (update: 10-4 progress note extended).
