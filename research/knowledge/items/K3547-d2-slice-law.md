---
id: K3547
title: "D2-SLICE LAW (è¡Ï-2ã®è¶éä½ç½®: åºæ¬å¤Ï%2åè»¢ã»1-freeæ¬ é¥ã¯kâ¢Ï (mod 2)ã»é¾å¤Î¼-1ä»¥ä¸ã»çµç«¯k=Î¼-1ã§å¤2) + OFFSET-0è£é¡ (ä½ç½®=åã®å¢çç¹ d=1,2,3) + D2-REDUCTION (è¨¼ææ¸ã¿) + D1å«æå®ç (è¨¼ææ¸ã¿: {D2, OFF0} â¹ K3546 D1 lawã»ç³»ã¨ãã¦D1ã®has-1/all-onesé¨åãç¡æ¡ä»¶è¨¼æå)ã»d<=2ã¿ã¯ã¼ã®æ®éå®³ãd=3ã¹ã©ã¤ã¹ã«ç²¾å¯å"
kind: theorem
status: machine-verified
topics: [grundy, residual-games]
aliases:
  - "D2-SLICE LAW + OFFSET-0 + D1-IMPLICATION THEOREM (2026-12-27 1400z fast lane): kappa=1 residual game H(pi;X;rho), sigma=sum(X), mu=min(X). D2-SLICE LAW (conjecture, machine-verified s=1..18 all 1596 families k=1..24, 38,304 pts bad 0): row rho=sigma-2 beyond-sum positions H(sigma+k;X;sigma-2) = base 1 (sigma odd) / 0 (sigma even), EXCEPT (i) all-ones [1^sigma]: sigma odd sigma>=3 k=1 -> 0, sigma even sigma>=4 k=3 -> 2 (sigma=1/2 boundary rows have no C move); (ii) 1-free families: defects at k NOT congruent sigma (mod 2) up to threshold T (T = sigma-3 for single tokens, else the largest k<=mu-1 with k not congruent sigma mod 2), defect value 0 (sigma odd) / 1 (sigma even), EXCEPT value exactly 2 at k=mu-1 (attained iff muâ¡sigma (mod 2), the terminal defect). Defect-position parity is OPPOSITE to D1's (K3546); defect values match D1's; the terminal 2 at k=mu-1 is new in D2. has-1 non-all-ones families are clean (published corollary of K3522 SZ + K3523 J; machine-confirmed 28,632 pts). OFFSET-0 LEMMA (conjecture, 4,788 pts bad 0): H(sigma;X;sigma-1)=1 for ALL families (instance of K3545 region (b), proved); H(sigma;X;sigma-2) = 0 (1-free, NEW) / 2(sigma%2) (has-1: K3529 Theorem B instance, proved; all-ones: K3509 CF instance, proved); H(sigma;X;sigma-3) = 1 (1-free, sigma>=3, NEW; [2]@2 row -1 -> 0) / 2(sigma%2) (has-1, NEW) / 0 (all-ones sigma>=2). D2-REDUCTION (THEOREM, proved by coordinate classification, machine-checked 8,112 pts): H(sigma+k;X;sigma-2) = mex{ D1_Y(k) (A-children = D1 points of child families Y), Col_{X\\1}(k) (B-child = column point of X minus its 1), 1 XOR D3_X(k-1) } (C-child; off0_d3 point at k=1). D1-IMPLICATION (THEOREM, proved by hand class analysis over 8 classes incl single-token subcases; machine step-rewrite V3 8,112 steps 0 holes 0 mismatches + independent Python Y3 2,328 steps): IF the D2 law and OFFSET-0(d=2) hold universally THEN the D1-SLICE LAW (K3546 claim 1) holds universally. Proof: strong induction on sigma+k; every option of a D1 point is (a) a column point of a child family, reduced by the K3546 proved column reduction to the child's D1 claim at sigma+k-2, (b) a K3545 (c) FAR-FIELD value (proved), or (c) 1 XOR (D2 claim at sigma+k-1, or off0_d2 at k=1); per-class mex computations close in all 8 classes. COROLLARY (status upgrade of K3546): the has-1 and all-ones classes of the D1 law consume only ALREADY-PROVED inputs (K3523 J(iv), K3522 SZ, K3529 Theorem B/S, K3509 CF, K3545, K3546 column reduction), hence the has-1/all-ones part of K3546's D1-SLICE LAW is UNCONDITIONALLY PROVED; the 1-free part is conditional on the 1-free D2 law. OBSTRUCTION SHARPENED (V4: 8,112 steps 0 mismatches): the D2 claim is exactly rebuilt from {D1 claims, OFFSET-0, proved regions} + ENGINE d3 values, so the single remaining rung for the whole d<=2 tower is the d=3 slice (one rung past K3546's d=2 obstruction). d=3 observations (not claims): has-1 families show alternating patterns ([8,1]@9 121212..., [9,1]@10 20202020..., [1^sigma] 11121111...). MACHINE (verify_d2.js, deterministic, fail-closed): X0 H/Hraw 2,592 / V0 38,304 / V1 4,788 / V2 8,112 / V3 8,112 steps 0 holes 0 mismatches / V4 8,112 / V5 published-agreement 28,632 / TAMPER 5 variants all detected (372/122/76/38/828); total 82,430 bad 0; audit byte-identical sha256 d43cd17f...; independent Python xcheck_d2.py (raw recursion, separate code path, independent claim re-implementations): 12,082 checks bad 0 (Y1 3,794 / Y2 813 / Y3 2,328 / Y4 2,328 / Y5 2,548 / Y6 271). 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's exclusive right"
relations:
  - type: extends
    target: K3546
    note: D1-SLICE ã®æ¬¡ã©ã³ã° (è¡Ï-2)ãD1å«æå®çã«ãã K3546 ä¸»å¼µ1 ã¯ {D2 law, OFF0} ã«æ¡ä»¶ä»ãå¸°çããhas-1/all-ones é¨åã¯ç¡æ¡ä»¶è¨¼æå (ç³»)ãK3546 ã®éå®³ãd=2 ã¹ã©ã¤ã¹ãã¯æ¬é ç®ã§æ³ååãããæ®éå®³ã¯ d=3 ã«åé²
  - type: related
    target: K3545
    note: é å (b) W (off0 d=1 ã®ä¾çµ¦æº)ã»(c) FAR-FIELD (Bå­)ã»(d) åé ­ (Aå­ k=1)ã»empty-fiber ãéåã¨å«æè¨¼æã®é¨å
  - type: related
    target: K3529
    note: Theorem B (row s-2 ã® R=s å¤) ã off0_d2 ã® has-1 å¤ 2(Ï%2) ããTheorem S ã Ïå¥å´ãä¾çµ¦ (proved)ãD2 has-1 åºæ¬å¤ã®é æ¹é¨åã¯ Theorem B/J ã¨æ´å
  - type: related
    target: K3522
    note: Theorem SZ (Ïå¶ has-1 ã® D2 åºæ¬å¤ 0) ã®ä¾çµ¦æº (proved)
  - type: related
    target: K3523
    note: Theorem J (iv) (Ïå¥ has-1 ã® D2 åºæ¬å¤ 1) ã®ä¾çµ¦æº (proved)
  - type: related
    target: K3509
    note: all-ones æã® D2ã»OFF0 å¨å¤ã¯ CF (provedã»å¨ç§°) ã®ã¤ã³ã¹ã¿ã³ã¹
  - type: related
    target: K3513
    note: 1-free min=2 ã®ä¸ç (ZSTAR å¸¯) ã®è¡ s-2 far é åãÎ¼-1 çµç«¯æ¬ é¥ã¯ ZSTAR å¸¯ç«¯æ§é ã¨åã min-part èµ·æºã®å¯è½æ§ (æªæ¥ç¶)
artifacts:
  - path: research/experiments/d2-slice-1400z-20261227/verify_d2.js
    role: verifier
    note: ä¸»æ¤è¨¼å¨ (X0/V0..V6ã»TAMPER 5ç¨®ã»fail-closedã»æ±ºå®ç)ã82,430ãã§ãã¯ bad 0ã»V3 step-rewrite 8,112ã¹ããã hole 0 mismatch 0
  - path: research/experiments/d2-slice-1400z-20261227/xcheck_d2.py
    role: verifier
    note: ç¬ç«Pythonçåå¸° (ä¸»å¼µç¬ç«åå®è£ã»Y1-Y6å¨PASS 12,082ãã§ãã¯ã»Y3ãremoveOneãã°ãæ¤åºããfail-closedè¨é²è¾¼ã¿)
  - path: research/experiments/d2-slice-1400z-20261227/report.md
    role: proof
    note: æ­£æ¬è¨é² (æ³åã»è£é¡ã»éåè¨¼æã»D1å«æå®çã®8ã¯ã©ã¹å ´ååãã»ç³»ã»é»æ± ã»éçã»æ¬¡èª²é¡)
  - path: research/experiments/d2-slice-1400z-20261227/output/audit.json
    role: data
    note: ä¸»æ¤è¨¼å¨å®æ¸¬å¤æ­£æ¬ (2åå®è¡ byte-identicalã»sha256 d43cd17f...)
  - path: research/experiments/d2-slice-1400z-20261227/output/xcheck.txt
    role: data
    note: ç¬ç«æ¤è¨¼çµææ­£æ¬
  - path: research/experiments/d2-slice-1400z-20261227/MANIFEST-sha256
    role: data
    note: å¨ææç©ã®sha256æ­£æ¬
---

# D2-SLICE LAW + OFFSET-0 + D1å«æå®ç

## æ³å (äºæ³)

è¡ Ï=Ï-2 ã®è¶éä½ç½® H(Ï+k;X;Ï-2):

- **Ïå¥**: åºæ¬ 1ãall-ones [1^Ï] (Ï>=3) ã¯ k=1 ã®ã¿ 0ã1-free Î¼>=3 ã¯
  å¶æ° k <= T ã§ 0ããã ã k=Î¼-1 ã§ 2ãÎ¼=2 ã¯æ¸æµã
- **Ïå¶**: åºæ¬ 0ãall-ones [1^Ï] (Ï>=4) ã¯ k=3 ã®ã¿ 2ã1-free Î¼>=2 ã¯
  å¥æ° k <= T ã§ 1ããã ã k=Î¼-1 ã§ 2ã
- é¾å¤ T: |X|=1 ãªã Ï-3ã|X|>=2 ãªã Î¼-1 ä»¥ä¸ã§ kâ¢Ï (mod 2) ã®æå¤§æ°ã
  å¤2ã®æ¬ é¥ã¯æ­£ç¢ºã«çµç«¯ k=Î¼-1 (Î¼â¡Ï ã®ã¨ã)ã
- æ¬ é¥ä½ç½®ã®å¶å¥ã¯ D1 (K3546) ã¨åè»¢ãhas-1 éå¨1æã¯æ¸æµ
  (K3522 SZ + K3523 J ã®ç³»ã»æ¢åºç)ã

## OFFSET-0 è£é¡ (äºæ³)

H(Ï;X;Ï-1)=1 (å¨æã»K3545 (b) ã¤ã³ã¹ã¿ã³ã¹)ãH(Ï;X;Ï-2): 1-freeâ0 (æ°è¦) /
has-1â2(Ï%2) (K3529 Thm B) / all-onesâ2(Ï%2) (K3509)ãH(Ï;X;Ï-3):
1-freeâ1 / has-1â2(Ï%2) (æ°è¦) / all-onesâ0ã

## å®ç (è¨¼ææ¸ã¿)

1. **D2-REDUCTION**: d2 = mex{å­æã® D1 ç¹, Bå­ã®åç¹, 1âd3(k-1)}
   (åº§æ¨åé¡ã»V2 ã§ 8,112ç¹ç§å)ã
2. **D1å«æ**: {D2 law, OFF0(d=2)} å¨ç§° â¹ K3546 D1 law å¨ç§°ã
   Ï+k ã«é¢ããå¼·å¸°ç´ã»8ã¯ã©ã¹ã®å ´ååã (report ã«å¨æ)ã»
   V3 step-rewrite 8,112ã¹ããã hole 0 mismatch 0ã»ç¬ç« Python 2,328ã¹ãããã
   **ç³»: D1 law ã® has-1/all-ones é¨åã¯å¥åãå¨ã¦æ¢è¨¼æãªã®ã§ç¡æ¡ä»¶è¨¼ææ¸ã¿**
   (K3546 ã®è©²å½é¨åã¯ 1-free D2 law æ¡ä»¶ä»ãã«ç²¾å¯å)ã

## æ®éå®³ (V4)

D2 ä¸»å¼µã¯ {D1 ä¸»å¼µ, OFF0, æ¢è¨¼æé å} + engine d3 å¤ã§æ­£ç¢ºã«åæ§æããã
(8,112ã¹ããã mismatch 0)ãd<=2 ã¿ã¯ã¼ã®æ®ãå¯ä¸ã®ã©ã³ã°ã¯ **d=3 ã¹ã©ã¤ã¹**ã
has-1 æã¯äº¤äºãã¿ã¼ã³ ([8,1]@9: 121212â¦ã»[9,1]@10: 20202020â¦ã»
[1^Ï]: 11121111â¦)ãæ¬¡ã¿ã¼ã²ããã

## æ¤è¨¼

verify_d2.js: 82,430ãã§ãã¯ bad 0 (X0 2,592 / V0 38,304 / V1 4,788 /
V2 8,112 / V3 8,112 / V4 8,112 / V5 28,632 / TAMPER 5ç¨®å¨æ¤ç¥)ã
audit byte-identical (sha256 d43cd17f...)ã
xcheck_d2.py: 12,082ãã§ãã¯ bad 0 (ç¬ç«å®è£ã»çåå¸°)ã

## æ£ä¾éç¤º

11Ã11 ç©ºç¤ UNKNOWN ä¸å¤ã»verdicts ä¸æ¶è²»ã»å¨ row adoption-pending scratchã»
WIN/LOSS adjudication ã¯ chain-owner å°æ¨©ã»check.py/build.py æªå®è¡ã
