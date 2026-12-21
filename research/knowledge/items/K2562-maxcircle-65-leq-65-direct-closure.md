---
id: K2562
title: "n=65 m=66 直接閉包: maxCircle(65) ≤ 65 — 65盤上で m=66 を直接列挙（1,009割当・XR2総列挙9,305,316,244・閉10,994,600すべて非円循環・閉鎖chain 70→69→68→67→66→65に短縮）・m≥67は予算排除。Python独立vantage（Fraction外接円）X0/X1全件・X2 1007/1009一致、環境リセット後も記録byte-identicalで再確立"
kind: theorem
status: proved
topics:
- curve-size-census
- counting-bound
- geometry
- universal-theorem
- circle-lattice-points
- minimum-maximal-size
aliases:
- maxCircle(65) at most 65 direct m=66 closure on the 65-board
- windows 3448609830132/4034394143857/4620178457583 at k=4/3/2 in flo12 units, with t-structures 15/24/38 and assignments 153/268/588 = 1,009
- domain len^2<=109 with 216 primitive elements (full plane), forcing boundary Lmax = BUD_2(65) - P(65) = 10451130352428, clean (flo12(109) <= Lmax < flo12(113)), inverse-closed
- 1,009 assignments enumerated 9,305,316,244 (k4 227,060,688 / k3 1,385,756,812 / k2 7,692,498,744), zero-enumeration assignments none, >=1e12 stratum empty (max single k2 idx 421 = 5,851,303,912; k3 idx 153 = 1,119,365,128)
- closed 10,994,600 / cyclic 0 -> closureProven, engine runtime ~35 s (leaves 977,225,994 / nodes 3,219,222,547)
- m >= 67 excluded by budget: P(67) - BUD_2(65) = 1,210,773,437,262 > 0
relations:
- type: extends
  target: K2555
  note: 同一の直接閉包方式（V・P・CORNER・CHOP・円循環構造補題系・XR2計数・互補側DFS・角度ソート外接円検査）を s=65 に適用。K2555 は n=66 で m=67 を閉じた。本項は n=65 で m=66 を閉じ、閉鎖chain を 70→69→68→67→66→65 に短縮。n=66 と同様 k4 窓幅が正（3,448,609,830,132）なので k4 割当が存在し（153ケース・列挙 227,060,688）。予算だけでは P(67) = 256,039,204,809,811 > BUD_2(65) = 254,828,431,372,549 のため m=67 を排除できず、列挙側（閉 10,994,600 全非円循環）で閉じる点は K2551/K2555 と同型
- type: extends
  target: K2533
  note: 計数側（補題P・原始方向接頭和・P(m)アンカー）を不変で使用。P(65)=244,377,301,020,121・P(66)=250,208,252,914,966・P(67)=256,039,204,809,811 は derive65 が 0030z precompute kit（n66-precompute.json n65節）と全アンカー一致を確認（windows・Lmax・domain 216・t構造 15/24/38・m≥67マージン）
- type: related
  target: K2551
  note: 直接閉包系列（n=67 m=68）の延長。本項のドメインは len²≤109・216要素と系列最大級だが、キャンペーン総列挙 9.3G は m=66-on-66 grind（146T・K2556）の約16分の1で、二段構え（予算で m≥67 を落とし m=66 のみ列挙）の軽量性を系列で最も明確に示す
- type: related
  target: K2556
  note: 並走する m=66-on-66 grind（0425z長期レーン）。本項は m=66-on-65 であり maxCircle(65)≤64 の可否には触れない（m=65-on-65 grind は未着手・open）。grind エンジン n66_closure.js（blob 0617c06b）を加算拡張した n65_closure.js を使用し、継承モードは全て不変（validate 4/4・controls 7/7・mut 4/4・mut66 3/3・derive66両アンカー・census66 が出版 K2555 値 37,332,936 を再現）
artifacts:
- path: research/experiments/circle-65-m66-closure-0435z-20261217/scripts/n65_closure.js
  role: verifier
  note: 0200z 公刊 grind エンジン n66_closure.js（blob 0617c06b・byte-exact取得）の加算拡張。モード: derive65/census66on65/run66on65/mut65 + 継承 validate/controls/mut/mut66/derive66/census66/run67on66/census66on66/run66on66/run68/workload67/whale。検証電池: validate 4/4（公刊 fixture node-forward-all.json blob 2975a18c 使用）・controls 7/7・mut 4/4・mut66 3/3・derive66 0030z/0045z両アンカーok・census66 出版値再現・derive65 全アンカーok・mut65 4/4（BUDGET +1e12 KILL 194,432,728→3,569,384,504・247,080→4,119,792 / DOMAIN 境界len²=109クラス除去で k4列挙不変・k2列挙ちょうど−64・closed不変 / EXTRACOST +1 BENIGN・+1e12 KILL・base=323,149,108=idx422と一致 / MARGIN guard）・決定性 idx 0-59・420-421 を3回ずつ byte-identical（md5 965a1177…/7cd02fc2…）
- path: research/experiments/circle-65-m66-closure-0435z-20261217/scripts/xr65_verify.py
  role: independent-verifier
  note: Python 独立実装（エンジンとコード非共有・全整数/Fraction演算・sort-based suffix bounds・第3数体系のFraction外接円）。X0 割当集合一致 1,009・X1 センサス 1,009/1,009 完全一致（総計 9,305,316,244）・X2 閉包 leaves/closed/cyclic 厳密一致 1,007/1,009（列挙≤1e9の全割当・各ケース閉集合3件のFraction外接円監査一致）。環境リセットで一度失われ、ゼロから再構築して再実行（事前の検証結果は記録のbyte-identical性によりそのまま適用可能）
- path: research/experiments/circle-65-m66-closure-0435z-20261217/output/run66on65.jsonl
  role: data
  note: 本番。全 1,009 ケース closed=10,994,600 / cyclic=0 / leaves=977,225,994 / nodes=3,219,222,547（3バッチの resumable 実行・censusMismatch 0）。sha256 2337d182077403c7fe1ebd1d5844cc6f7043af4c612f3d5ca26345778dac189d（113,144 bytes）— 環境リセット前後で byte-identical
- path: research/experiments/circle-65-m66-closure-0435z-20261217/output/census66on65-compact.jsonl
  role: data
  note: キャンペーン65 XR2 センサス compact 表。全 1,009 行（k4 153/k3 268/k2 588・総列挙 9,305,316,244・ゼロ割当0・≥1e12層0・最大 idx 421 = 5,851,303,912）。各行 {"i":idx,"k":k,"e":enumeration} で idx 順 = エンジン割当順、extras 再現可能。26,550 bytes（リセット前後で同サイズ）
- path: research/experiments/circle-65-m66-closure-0435z-20261217/output/summary.json
  role: data
  note: 最終バッチ要約。casesComplete 1009 / allDone true / closed 10,994,600 / cyclic 0 / censusMismatch 0
- path: research/experiments/circle-65-m66-closure-0435z-20261217/evidence/xr65-census-all.log
  role: evidence
  note: X1 全件ログ。1,009 行全 PASS
- path: research/experiments/circle-65-m66-closure-0435z-20261217/evidence/xr65-closure-all.log
  role: evidence
  note: X2 ログ。1,007 行全 PASS（列挙≤1e9の全割当）
- path: research/experiments/circle-65-m66-closure-0435z-20261217/README.md
  role: documentation
  note: 成果・再現コマンド・検証電池・環境リセット開示（再構築がbyte-identicalであったことの機械検証）・エピステミック状態（11×11 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施慣例の開示）・MANIFEST-sha256 同梱
scope: 標準 n×n 整数格子盤。定理は初等幾何と格子点の整数性のみの全称命題で、有限実験・センサスに依存しない（対照は検査機構の健全性確認のみ）。解析的入力は √2 の有理数境界（239/408）のみで、定理本体は純整数演算（isqrt・flo12・全比較は整数）
evidence: complete_enumeration_universal_proof_with_exact_integer_machine_verification_plus_cross_language_independent_vantage_of_the_direct_m66_closure_on_the_65_board_with_post_environment_reset_byte_identical_reconstruction_and_full_first_deviation_slice_verification_of_both_whale_cases
---

# n=65 m=66 直接閉包（maxCircle(65) ≤ 65）

## 主張

65×65 整数格子盤に 66 個の格子点をすべて含む円は存在しない。すなわち maxCircle(65) ≤ 65。

## 証明の構造（K2551/K2555 と同型）

1. **計数側（K2533系）**: 接頭和 P(m)（flo12 単位）と CHOP 予算 BUD_k(65) = (4·64·408 − 239k)/408。P(67) = 256,039,204,809,811 > BUD_2(65) = 254,828,431,372,549 なので **m ≥ 67 は予算で排除**（マージン 1,210,773,437,262）。
2. **ドメイン強制**: 長さ² > 109 の原始方向は flo > BUD_2(65) − P(65) = 10,451,130,352,428 で和が予算を超えるため除外。ドメインは len² ≤ 109 の 216 要素（全平面・逆対閉・境界 clean: flo12(109) ≤ Lmax < flo12(113)）。
3. **割当**: k ∈ {2,3,4}（CORNER）、t構造 15/24/38、方向ピン留めで 153/268/588 = **1,009 割当**。センサス総列挙 9,305,316,244（≥1e12 の割当は 0、最大 5.85G）。
4. **列挙**: 各割当の互補側 DFS が閉集合 10,994,600 個を完走し、角度ソート外接円検査で **全て非円循環（cyclic = 0）**。よって m=66 の円も存在しない。

## 検証

- エンジン: derive65 アンカー（0030z precompute kit n65 節と全一致）・継承回帰（validate/controls/mut/mut66/derive66/census66）・mut65 感度 4/4・決定性 3×。
- 独立 Python vantage: X0（割当集合）・X1（センサス 1,009/1,009）・X2（閉包 1,007/1,009・列挙≤1e9全件・Fraction外接円監査）。
- 大物: k3 idx 153（1.12G）はリセット前に2プレフィックススライスで完全一致（119,753,757 leaves / 1,319,600 closed / 0 cyclic）。k2 idx 421（5.85G）はリセット前に偏差点分解の軽量スライス+d=101–135 で全て cyclic 0（対エンジン 566,827,278/6,691,460/0）。両者とも記録は byte-identical（sha256 照合）。
- **第三者検証完了（0635z 追記）**: 両 whale case を偏差点分解（first-deviation partition: deviate@d = prefix [1]*d+[0]・d=0..149 + chain）の全 151 スライスで再実行し、公刊検証器 xr65_verify.py とエンジン拡張（slice66on65 モード・空 prefix で公刊レコードと nodes 含め完全一致）が **per-slice で 151/151 × 2 ケース完全一致**。Σ deviate = 公刊 total と厳密一致（153: 119,753,757/1,319,600/0・421: 566,827,278/6,691,460/0）。Fraction 外接円監査 632/632。構造的訂正: chain leaf（d=150）は非スライス実行では重心枝刈りで到達前に刈られ公刊 total に含まれない（スライス表の chain 1 leaf は prefix 適用が枝刈りを素通りするため）。X2 はこれでキャンペーン 1,009 割当全体が第三者検証済み（e≤1e9 の 1,007 件 + whale 2 件）。kit: circle-65-whale-slices-0635z-20261217
- 環境リセット: セッション途中で実行環境がリセットされローカルファイルを全喪失。repo 公開物（0200zエンジン・0030z precompute・node-forward-all.json フィクスチャ）から再構築し、run66on65.jsonl が記録済み sha256 と byte-identical であることで再構築の正確性を機械検証した。検証電池は再構築物に対して再実行して全 PASS。

## 未解決・後続

- maxCircle(65) ≤ 64 は open（m=65-on-65 grind は未着手）。
- ~~k2 idx 421 の再構築検証器による独立 DFS（残スライス d=129・136–139）と idx 153 の再実行が検証負債~~ → **0635z に全スライス再実行で完済**（上記追記・検証負債は解消）。
- 11×11 空盤は UNKNOWN（不変）。verdicts 不消費。
