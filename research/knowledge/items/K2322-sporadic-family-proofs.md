id: K2322
title: "定理（sporadic族の記号証明）: K2321の9文法族のうち7族 **G1/G2/H/JP/KT/L/M** の到達可能性・状態式・inc閉形式が全称的にPROVED（記号・oracle完全・証明内サンプリングなし）。各族の公開パラメータ域の全メンバーについて、初期状態Wからの文法歩道が有効（全中間状態valid・全ステップinc≥4、ゆえにTheorem VIS K2310適用）で、公開族状態にちょうど到達し、累積incが閉形式と一致する。inc閉形式（全てnorm_state(final)−norm(W)の多項式恒等式として機械検証）: **H** inc=6ma−2a²+2a（a≥1、2a≤3m−1）、**JP** inc=H(a:=(3m−1)/2)+(5m+3)/2（2a=3m−1）、**KT** inc=H(a:=(3m−2)/2)+(5m+4)/2+(5m+6)/2（2a=3m−2）、**L** inc=8m+2+(a−1)(2m+2−2a)+4（m=2a+1、a換算で2a²+18a+10）、**G1** inc=2m+k(8m+4)−2k²−2k（m=k+2、k換算で6k²+20k+4）、**G2** inc=8m+2+k(8m+2)−2k²−2k（m=k+1、k換算で6k²+18k+10）、**M** inc=8m+2+(m−1)(2m+2)+10m(p−m)（m≤p≤5m−3、p換算で−8m²+8m+10mp）。補題チェイン: H=base+loop（S_t不変式 [0,m+t−1]∪[m+t+1,4m−t]∪[4m−t+2,4m+1]、中間ブロック非空⟺2t≤3m−1がt=aで自然定義域条件と一致）; JP=H chain+最終(1,2)（対角線2a=3m−1でS_a中間ブロックが点(5m+1)/2に縮み(1,2)が落とす）; KT=H chain+(1,2)+(1,3)（対角線2a=3m−2、中間ブロック点(5m+2)/2）; L=seed+base+loop+final（m=2a+1、a=1はm=3の退化スライス）; G1/G2=seed+base+loop+final（m=k+2/k+1、k=1退化）; M=seed+A-loop+transition+T-loopの2相構造（A相が左ブロック始点を消費、遷移ステップが[1,1]を空け、T相が右ブロックを滑らせ、T_{p−m}が公開M状態そのもの、m=1はp∈{1,2}の有限ケース）。**J(a,c,m)とN(m)はCOMPUTEDのまま残存**（Jは(1,1)^a接頭辞と(1,2)^(ac)尾部の混合で積ac依存の多相構造、Nはパリティ交代尾部、次課題）。P4具象リプレイグリッド1599ケース（G1 40、G2 41、H 667、JP 29、KT 30、L 30、M 762）0 bad（証明ではなくtie-in検査）。l3_spor_prove.py SPOR_PROVE_OK checks=82、2回実行byte-identical"
kind: theorem
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, grammar-family, symbolic-proof, reachability, pair-push-lemma, oracle-complete, sporadic, inc-closed-form]
aliases: [sporadic-family-proofs, seven-family-upgrade, computed-to-proved, h-chain-invariant, m-two-phase-chain]
relations:
  - type: extends
    target: K2321
    note: "9 sporadic族のうち7族（G1/G2/H/JP/KT/L/M）のstatusがCOMPUTED（replay+census biconditional）からPROVED（全称・記号・oracle完全）へ昇格。JとNはCOMPUTEDのまま残存し次課題。"
  - type: extends
    target: K2318
    note: "pair-push lemma機構（MP/Dom/Oracle/sym_apply_poly/corner-substitution oracle）をverbatim再利用し、DX/Dsと同じ証明品質を7族に適用。"
  - type: extends
    target: K2315
    note: "MP多項式とcorner-substitution符号oracleによる全条件機械判定（ProofFailで未決定条件は即abort）を踏襲。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-proofs-1040z-20261214/scripts/l3_spor_prove.py
    role: verifier
    note: "主証明スクリプト（SPOR_PROVE_OK checks=82、2回実行byte-identical、約30秒）。P1: 7族の補題チェイン（全ステップvalid・sym_apply精確・inc≥4・oracle決定domain）。P2: 最終多項式状態==公開族状態関数（seam）。P3: inc閉形式の多項式恒等式。P4: 具象リプレイグリッド1599ケース0 bad。P5: JP/KT/L/G1/G2の対角線domain含意。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-proofs-1040z-20261214/output/prove-log.json
    role: log
    note: "機械ログ（checks計数・証明済み族一覧・P4グリッド計数・inc閉形式の文字列表現）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-proofs-1040z-20261214/output/prove-run1.log
    role: log
    note: "実行ログ1回目（prove-run2.logとbyte-identical）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-proofs-1040z-20261214/output/prove-run2.log
    role: log
    note: "実行ログ2回目。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-proofs-1040z-20261214/README.md
    role: manifest
    note: "キットREADME（7族の補題チェイン・inc閉形式・チェック結果・再現手順・認識状態）。MANIFEST-sha256同梱。"
