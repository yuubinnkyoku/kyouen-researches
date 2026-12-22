# Claim: memo-power (TT size) sensitivity characterization â 1500z, 2026-12-22

**Kit:** `research/experiments/n11-memo-power-sensitivity-1500z-20261222/`
(7 files + MANIFEST-sha256)

## Epistemic state

- 11x11 ç©ºç¤ã®å¼±è§£æ±ºã¯ **UNKNOWN** ã®ã¾ã¾ãæ¬ kit ã¯ãããªã verdict ã®
  æ¶è²»ã»adjudication ãè¡ããªãã
- æ¸¬å®å¯¾è±¡ 4 class (45072 / 309954 / 162806 / k18cal) ã¯ãã¹ã¦æ¢è§£æ±º class
  (battery-era WIN children 3ã¤ + k18cal LOSS bracket)ãverdict ã¯ engine ã®
  ååºåã§ãããæ°è¦ç¢ºå®ã§ã¯ãªãã

## Claim

`third_impl.js` (published MANIFEST pin ã¨ byte-exact) ã® memo-power ã
21 / 23 ã«å¤ããã¨ããpw22 published baseline ã¨æ¯è¼ãã¦:

1. **Verdict ä¸å¤ (12/12)**: WIN 3 classã»LOSS 1 class ã® verdict ã¯
   pw â {21, 22, 23} ã®å¨çµã§ä¸å¤ãfail-closed slab TT ã® soundness ã«
   ã¤ããã¼ã¿ç¹ã
2. **æ¢ç´¢ã¯ overwrite-bound ã§ã¯ãªã**: pw23 ã§ ttOverwrites ã
   â36.7%ãâ99.6% æ¿æ¸ãã¦ã expansion åæ¸ã¯ 0.07%ã9.19%ã®ã¿ã
   pw21 (TT åæ¸) ã§ãå¢å ã¯ 3.51%ã9.44%æ­¢ã¾ãã
3. **å¤§ããæ·±ã root ã»ã© pw23 ã®æ©æµãå¤§ãã**: 30M cap ã§è§£æ±ºãã
   162806 ã â9.19% ã§æå¤§ãå°è¦æ¨¡ root ã¯ â¤2.3%ã
4. **éç¨çµè«**: ç¾è¡ã® class è¦æ¨¡ã§ã¯ pw22 (4M entry TT) ã®ã¾ååã
   å¤§è¦æ¨¡ root åãã« pw23 ã¯æå¤§ ~9% ã® expansion åæ¸ option ã ãã
   soundness ä¸å¿é ã§ã¯ãªããlineage default ã®å¤æ´ã¯æ¬ kit ã§ã¯
   ææ¡ããªãã**pwâ 22 ã® row ã¯ lineage äºæã§ã¯ãªã** (æåº¦æ¸¬å®å°ç¨)ã

## Verification

- `scripts/run_sensitivity_1500z.sh` ã¯ engine sha pin æ¤è¨¼ä»ãã§
  8 run ãåä¸ã³ã¢ ~212s ã§åç¾ãæ±ºå®çã«ã¦ã³ã¿ã¼ (verdict / expansion /
  ttHits / ttOverwrites / hash / quads / memoPower) ã¯åå®è¡ã§ byte-exactã
  wall-seconds ã®ã¿å¤åã
- pw22 baseline ã¯ `output/baselines-pw22.csv` ã« kit åã§æç¤ºãå¨è¡ã
  published xcheck kit (xcA=xcB byte-exact ãã¢ãk18cal bracket PASS row)
  ã«åºå¸ä»ããdelta ã¯ summary.csv ã§åè¨ç®å¯è½ã
- jsreplay gate ã¯ `Math.min(memo, 22)` ã® 2^22 hard-cap ãããæ¸¬å®å¯¾è±¡å¤ã

## Honest limitations

- 4 classã»2 å¤æ´ç¹ (pw21/pw23) ã®æåº¦æ¸¬å®ã§ãããå¨ class å¤æ¿ã§ã¯ãªãã
- æ¬ kit ã« check.py å®è¡ã¯å«ã¾ããªã (æ§è½ç¹æ§ä»ãã§ãã certificate
  artifact ã§ã¯ãªããå pw22 lineage row ã¯åãã® kit ã§ check.py æ¸ã¿)ã
- 11x11 ã®åæã«ã¯ä¸åå¯ä¸ããªããåªåäºé (5)ãæ¸¬å®ã«åºã¥ãæ¢ç´¢æ¹åãã®
  æ¸¬å®åºç¤ãå³å¯ã«æ¹åããã®ã¿ã
