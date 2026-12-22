# claim (2255z): lambda41 xcheck — composition-route independent verification of the e41 kit's Lambda_41 and the 21 n=42-grade prediction columns, ALL PASS: 380/380 kit columns, 21/21 extension columns (EB(21st) 953205.2109546098987802046944436112766934945170180 headed, the 11th verification point), Lambda_41 recomposited to 130 chars, Lambda_40 second independent closure (K2852)

- Kit: research/experiments/lambda41-xcheck-comp-2255z-20261222/
  (xcheck_comp41.py = the order-41 adaptation of the published
  xcheck_comp40.py (K2849, lambda40-xcheck-comp kit). INDEPENDENT
  ALGORITHM: the e41 kit computes LETDER[p][r] by repeated
  differentiation (pderiv^r + peval); this script computes the SAME
  table by POLYNOMIAL COMPOSITION (Taylor shift): the coefficients
  d_k of LET[p](B0+u) built directly by Horner over the (b+u)-ring
  with pure coefficient arithmetic (new[j] = old[j]*b + old[j-1]),
  no pderiv, no peval, LETDER[p][k] = d_k*k!*(-1)^k/ALPHA^k. Shared
  inputs: LET[p], B0, ALPHA, E[2..41] (the kit's own prec130
  constants); everything downstream is independent code. The
  verification targets (Lambda_41 prec130 full string, Lambda_40
  K2848 string, the 21 printed extension columns) are extracted
  MECHANICALLY by regex from the bundled out-gen-lambdas41-run1.txt
  (published e41 kit output, git blob SHA f017970a... verified
  byte-exact before use). 2-run byte-identical determinism (sha256
  9ff292e7..., ~5 s/run, final line XCHECK-COMP41: ALL PASS -- all
  checks passed on the first complete run). MANIFEST-sha256 6 pins;
  fetch-back verified all kit files against locally computed git
  blob SHAs.
- **(1) 380/380 kit LETDER columns reproduced by composition to
  >= 120 common chars** (worst 127 at (p, r) = (19, 7) -- the prec130
  arithmetic floor), far beyond the 55-digit publication claim.
- **(2) The 21 n=42-grade extension columns (the e42 kit QUANTITATIVE
  PREDICTION set, each first alive at n=42) all agree between the
  composition route and the pderiv-extension route to >= 120 chars
  (127..132), and all 21 printed run1 values (50 chars) are FULL
  prefixes of the composition values**: EV'(c0) = -7196303.7470...
  (the r=0 term of Lambda_41), EU''(c0) (the 21st two-char letter
  derivative class), ..., **EB(21st)(c0) = 953205.2109546098987802
  046944436112766934945170180** (the EB TRUE TOP, first alive at
  n=42=2p -- the K2802 general law 11th verification point,
  denominator 21!). The e42 kit's first gate (reproduction of all
  21 values from its own NMAX=42 LETDER) now has a pre-verified
  prediction set, exactly as K2849 did for the e41 kit.
- **(3) Lambda_41 recomputed from the COMPOSITION-based table (own
  dmultisets summation) matches the published prec130 string to 130
  common chars**: L41 = 167005066919.564816029569435238043545319362
  6639893791485835113867133352569930564900846227586571231602650547
  497316311502332220979179. |L41/L40| = 2.2104 (the decreasing
  ratio series 2.2128 -> 2.2120 -> 2.2113 -> 2.2108 -> 2.2104
  continues, K2795 lobe decomposition), sign + (alternation from
  s = 14 continues).
- **(3b) Lambda_40 recomputed from the composition-based table
  matches the K2848 published prec130 string to 130 common chars**
  -- the K2848 deferral (numerical independent verification of
  Lambda_40) is closed a SECOND independent way (the e41 kit's
  native NMAX=41 ladder first, the composition route now).
- Epistemic level: [PROVED-level machine wall] for the agreement
  claims (two independent algorithms on shared prec130 constants);
  Lambda_41 itself remains a machine-generated constant (K2792
  multiset formula), not a closed form -- the e42 kit carries the
  closed-form promotion candidate e42 = +1223381679048.91 (K2850
  pin).
- Next tasks: (1) the e42 kit (NMAX=42, build_e42.py new creation,
  EB(21st) first-alive @ n=42=2p reproduction -- the 11th
  verification point, 21!, this prediction set is its first gate,
  survival table p(42), Lambda_42 machine generation); (2) dbg_eq42
  and dbg_dform42 after the e42 kit (dform-e41-final.txt is the
  D-form regression pin).
