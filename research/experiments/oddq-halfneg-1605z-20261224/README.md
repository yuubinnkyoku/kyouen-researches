# oddq-halfneg-1605z-20261224: HALF-NEG ã®åé§ã¨ Î¾=1 åå²ã®éåï¼K3198ï¼

1550zï¼K3197ï¼ãæ®ããè¨¼æè² æãHALF-NEG: Ï(c*/2) = â1ãã¸ã®æ»æã§ã
HALF-NEG ãå¨ç§°ä¸»å¼µã¨ãã¦**åé§**ããï¼q=29 ã§ Ï(c*/2) = +1ã
q â¤ 250 ã§ 18/50 å¤±æï¼ãä»£ããã«:

- **K-STRUCTï¼provedï¼**: c* = Î·^{k+1}ï¼Î· = g2^{q+1}, k = (dlog_{g2}(ÏÂ²)âd)/(q+1)ï¼ã
  Ï(c*/2) = (â1)^{k+1}Ï(2)ãHALF-NEG âº (â1)^k = Ï(2)ãc* â GF(q)* ã®1è¡è¨¼æã¤ãã
- **XI1-IDENTï¼provedï¼**: Î¾=1 å¯¾ã§ g(P) = âÏ(c*/2)Â·X(P)
  ï¼PAIR-EQ + XIMATCH + C_q ã®åæãÏ(c*/2) ã®å¤ã¯ä¸è¦ï¼ã
- **COMP-CF-UNIV**: sec å S = (â1)^{[crossed]}Â·(âÏ(c*/2))^{Î¾(P)}Â·g(P)
  ï¼Î¾=1 å å­ provedãÎ¾=0 å å­ âº U-CFï¼ã
- **TCFIX**: æ¥ç·åãåä¸å å­ (âÏ(c*/2))^{Î¾(P)} ã§ä¿®å¾©
  ï¼K3196 TAN-CF ã¯ Ï(c*/2) = â1 ã®ã¨ãã®ã¿æç«ï¼ã

## åå®¹

- `scripts/halfneg_light.py` â O(qâ´) è¡¨ãªãã®è»½éæ­£ç¢ºè¤è£½ï¼fã»genã»Ïã»g2ã»Klog
  ãã¢ãã«ã¨åä¸ã®é¸æã§åç¾ï¼ãq â¤ 23 ã§åºçæ¸ã¿æ¨¡åã¨å®å¨ä¸è´ã
- `scripts/probe_halfneg_scan.py` â q â¤ 250 èµ°æ» â `outputs/halfneg_scan.json`ã
- `scripts/verify_halfneg.py` â ãã«å¹¾ä½ã«ããæ±ºå®çç¢ºèªï¼q=29, 31, 37ï¼ã
  è¨¼ææ¸ã¿ã»ããï¼R1 COMP-RANK ç­ï¼ã¯å¨ééãG1/CC/B1/TC ã¯ Î¾=1 éå®ã§å¤±æã
  CCFIX/B1FIX/TCFIX/U0 ã¯ 0 å¤±æ â `outputs/halfneg_full.json`ã
- `scripts/probe_tcfail.py` â TC å¤±æè¡ã®ãã¿ã¼ã³ç¹å®ï¼Î¾(P)=1 ã®æ¥ç·å¯¾ã®ã¿ï¼ã
- `notes/notes-1605z-halfneg.md` â è¨¼æï¼K-STRUCT, XI1-IDENTï¼ã»åé§ã»
  å®é¨è¡¨ã»ã¨ãã¹ãããã¯åºåã»æ®è² ææ´æ°ã

## åç¾

```
python3 scripts/probe_halfneg_scan.py 250        # ~8s
python3 scripts/verify_halfneg.py 29 31 37       # ~5 min (q=37 ãä¸»)
python3 scripts/probe_tcfail.py 29               # ~50s
```

ããããæ±ºå®è«çãoutputs/ ã® JSON ã¨ byte-identical ã«ãªãã

## ä¾å­

`scripts/` åã® vendored 5 ãã¡ã¤ã«ï¼anchor_full.py, oddq_norm_model.py,
oddq_norm_model_fast.py, oddq_census_q19.py, probe_t3proof.pyï¼ã¯
1550z ã­ããï¼research/experiments/oddq-comp-rank-1550z-20261224/ï¼ã®
ååãã¡ã¤ã«ã¨ sha256 ä¸è´ï¼MANIFEST-dependencies.txt åç§ï¼ã
