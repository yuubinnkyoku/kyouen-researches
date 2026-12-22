# Log: 1500z session, 2026-12-22 â memo-power sensitivity (long-term lane)

## Session context

- 11x11 ç©ºç¤: **UNKNOWN** (ä¸å¤)ãverdicts ä¸æ¶è²»ã
- æ¬ã»ãã·ã§ã³ã®ååææ (åºçæ¸ã¿ã»fetch-back æ¤è¨¼æ¸ã¿):
  1. WIN-children xcheck (battery-era WIN child 3ã¤ãç¬¬3ç°å¢ã§ node-exact
     åç¾ãcompare 173 checks 0 fails) â kit
     `n11-battery-winchildren-xcheck-1500z-20261222`ãcommit
     e35d335480 / b4feb4118e / e92719f103ã
  2. Registry addendum-2 (12213 closure verdict CSV 57 rows åãè¾¼ã¿ã
     rows 1,993â2,050ãWIN 88ã45072 ã verdict-CSV-backed ã«ææ ¼) â kit
     `n11-published-winchild-registry-addendum2-1500z-20261222`ãcommit
     0a9a842019 / 64fad544c3 / 1a9c707873ã
- æ¬ entry ã¯ãã®ç¬¬3ææ (memo-power æåº¦) ã®è¨é²ã

## What was done

- `third_impl.js` (published pin 08ea958ff59c... ã¨ byte-exact) ã®
  memo-power ã 21 / 23 ã«å¤ããæ¢è§£æ±º 4 class
  (45072@15M / 309954@15M / 162806@30M / k18cal@15M) ã§è¨æ¸¬ã
  pw22 baseline ã¯ published xcheck kit ã® xcA=xcB ãã¢ + k18cal
  bracket PASS row ããå¼ç¨ (kit å `output/baselines-pw22.csv`)ã
- æ¸¬å®ä¸­ã«çºè¦ãã runner script ã® sed quoting ãã°
  (`s/^/$kid,pw$pw,)` â `s/^/$kid,pw$pw,/`) ã¯åºçåã«ä¿®æ­£ãã
  ä¿®æ­£å¾ã¹ã¯ãªããã§å¨ 8 run ãåå®è¡ãã¦æ±ºå®çã«ã¦ã³ã¿ã¼ã®
  byte-exact åç¾ãç¢ºèª (wall-seconds ã®ã¿å¤å)ã

## Results (deltas vs published pw22)

- 45072: pw21 +6.79% / pw23 â2.30% exp, pw23 ttOv â92.4%
- 309954: pw21 +5.90% / pw23 â0.92% exp, pw23 ttOv â97.9%
- 162806: pw21 +9.44% / pw23 â9.19% exp, pw23 ttOv â36.7%
- k18cal: pw21 +3.51% / pw23 â0.07% exp, pw23 ttOv â99.6% (253æ®)
- Verdict ä¸å¤ 12/12 (WIN 3 / LOSS 1 Ã pw 3çµ)ã

## Conclusions carried forward

- æ¢ç´¢ã¯ overwrite-bound ã§ã¯ãªã (pw23 ã§ overwrite æ¿æ¸ã§ã exp åæ¸
  ã¯ â¤9.2%)ãpw22 ç¶­æã§ååãå¤§è¦æ¨¡ root ã§ã¯ pw23 ã ~9% optionã
- **pwâ 22 row ã¯ lineage äºæãªã**ãlineage çç£ã¯ pw22 ã®ã¾ã¾ã
- jsreplay gate ã¯ `Math.min(memo, 22)` hard-cap ã§æåº¦æ¸¬å®ä¸å¯ã
- 11x11 åæã¸ã®å¯ä¸ãªããåªåäºé (5)ã®æ¸¬å®åºç¤ãå³å¯ã«æ¹åã

## Parallel-lane state at publish time (15:5xZ)

- u61 band: rank 110-123 æ¶è²»æ¸ã¿ãrank 124 = 12200 ã 1450z ã stake
  (15:38Z)ãbattery lanes ç¨¼åä¸­ãæãåºããã
- 14 old in-flight kits ã¯ done count ä¸å¤ (stalled)ã
- æ¬¡ååè£: u61 queue æ¬¡ unclaimed class (claims listing åç¢ºèª)ã
  verdict CSV åºçæã® registry åéè¨ãfuture WIN children ã¸ã®
  xcheck ä»ä¸ (éç¨ã¨ãã¦ log è¨è¼æ¸ã¿)ã
