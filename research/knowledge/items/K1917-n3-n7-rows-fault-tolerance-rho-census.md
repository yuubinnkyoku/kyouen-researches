---
id: K1917
title: "完全行n≤6全行+7×7の7・8・9石行の故障耐性ρセンサス: ρ=2は5×5最大行・6×6上位2行のみ、7×7の7・8・9石行は全1,325,588配置がρ=1、ρ≥3は不在"
kind: computation
status: computed
topics:
- maximal-safe
- finite-complete-enumeration
- independent-verification
aliases:
- n3-n7 rows rho census
relations:
- type: depends_on
  target: K1907
  note: 7×7 k=8の3,722軌道代表ほか行カタログ（検証済みsearch2.jsの出力）を入力とする
- type: extends
  target: K0328
  note: K0328の計測ギャップ「7×7 sizes 7-11 not enumerated」のうち size 7・8・9 を埋め、n≤6の行別分布を初めて完全表化
- type: supports
  target: K0298
  note: 7×7最小行(k=7)の全16配置がρ=1・minb=1である再検証（n=7は既知のn=2..9完全列挙に整合）
- type: contrast_with
  target: K0297
  note: 4×4最大行(k=7)は全8軌道がminb=2でもρ=1。一重被覆点の不在はρ>1を意味しない
- type: companion
  target: K1916
  note: 同じ17行に対する姉妹センサス。K1916は安定化群・回転・鏡映の対称性構造、本項目はρ/minb/τ/bの故障耐性構造を測る（量が直交し重複なし）
- type: depends_on
  target: K1919
  note: 7×7 k=9行の完全列挙（162,015軌道・全証人独立検証済み）。addendumの第18行センサスの入力
artifacts:
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/rho_census.js
  role: solver
  note: カタログベースのρ/minb/τ/bセンサス（D4軌道代表解析・軌道サイズ再導出つき。2026-12-08 addendumで162,015軌道でのMath.maxスプレッドスタックオーバーフローをreduceに修正）
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/verify_rho_census.py
  role: verifier
  note: カタログ非依存の第二実装（整数係数の直線・円方程式、逆順走査）
- path: research/experiments/maximal-exhaustive-validation-20261208/output/rho_census_rows_n3_n7.json
  role: data
  note: 27行（非空17行）の全集計表+ρ≥2軌道44個の証人リスト
- path: research/experiments/maximal-exhaustive-validation-20261208/output/verify_rho_census.log
  role: data
  note: 第二実装による17/17行 VERIFY PASS の実行ログ
- path: research/experiments/maximal-exhaustive-validation-20261208/output/rho_n7k9.json
  role: data
  note: 第18行（7×7 k=9・162,015軌道）のρ/minb/τ/bセンサス結果（addendum）
- path: research/experiments/maximal-exhaustive-validation-20261208/output/verify_rho_n7k9.log
  role: data
  note: 第二実装による第18行 VERIFY PASS の実行ログ（addendum）
scope: 完全列挙済み行（3×3〜6×6全行、7×7 k=7・k=8・k=9）に対する有限センサス。7×7 k=10..11、8×8 k=9..14、n≥9へ外挿しない
evidence: two_independent_implementations_js_and_python_agree_on_every_aggregate_field_plus_published_B362_witness_reproduced
---

# 完全行の故障耐性ρ・ブロッキング構造センサス（n≤6全行 + 7×7の7・8石行）

K0328（極大安全配置の故障耐性ρは一様有界か）の計測ギャップは
「7×7 sizes 7-11 not enumerated; 8×8 sizes 9-14 not enumerated」であった。
本項目は検証済み全列挙ソルバ（K1903）の行カタログ（3×3〜6×6全行、7×7 k=6..8）を使い、
**7×7のsize 7・8の行を初めてρセンサスし、n≤6の全行の行別ρ/minb/τ/b分布を確定した**。

定義はK0328/K0297に従う。空点pのブロッキング三つ組族は「pを含み石をちょうど3つ持つ
リッチ曲線」の石三つ組であり、4点集合は高々1つのリッチ曲線上にあるため
ブロッキング曲線とブロッキング三つ組は一対一対応する（b_S(p)=両者の個数）。
τ(p)はブロッキング三つ組族の最小 hitting set サイズ、ρ(S)=min_p τ(p)、
minb(S)=min_p b_S(p)である。

## 主張（有限計算）

1. **7×7 k=7行（2軌道・16配置）とk=8行（3,722軌道・29,752配置）の全ての
   極大安全配置が ρ=1 かつ minb=1**。これら2行はK0328のギャップ
   （7×7 sizes 7-11）のうち size 7・8 を閉じる。7×7では ρ=2 は既存の
   12・13・14石測定（2026-10-17）でのみ現れており、size 7・8では1つもない。
2. **ρ=2 は全センサス行で3行のみ**: 5×5 k=9（2軌道・16配置）、6×6 k=10
   （21軌道・168配置）、6×6 k=11（21軌道・168配置）。**ρ≥3 は不在**
   （n≤6全行+7×7 k=7/k=8、計397,208配置）。
3. **5×5 k=9のρ=2軌道はちょうど2つ**。1つはround29監査のB362証人
   `[0,1,4,6,7,10,17,19,23]`（minb=2）そのものであり、もう1つ
   `[0,1,4,8,9,11,17,21,22]`（minb=3）が行の完全性により新たに同定された。
4. **b と τ の構造的分離**: 4×4 k=7（最大行）は全8軌道が minb=2
   （一重被覆点なし）だが ρ=1（全ブロッキング三つ組が共有石を持つ）。
   minb>1 は ρ>1 を意味しない。
5. **行別の分布表**（軌道数・配置数・ρ/minbヒストグラム・τ/b over empty points・
   ρ≥2証人44軌道）は rho_census_rows_n3_n7.json に機械可読形式で保存した。
   特徴量: max τ over points = 4（6×6 k=9で9点、k=11で38点）、
   max b = 10（6×6 k=11）、7×7 k=8では τ は {1:109,206, 2:42,946, 3:450}。
6. **観察（有限・一般主張ではない）**: ρ=2 は各盤の最上位行付近でのみ現れる
   （5×5: 最大行、6×6: 上位2行、7×7: 12石以上〔既存測定〕）。7×7 k=9..11 は
   本項目時点で未列挙（k=9の全列挙を実行中）であり、この観察の延長はそこ次第。

## 検証

- JS実装（rho_census.js・カタログベース）とPython実装（verify_rho_census.py・
  カタログ非依存の整数係数直線/円方程式で逆順走査）の2系が、17個の非空行すべてで
  orbits・軌道サイズヒストグラム・ρ/minbの軌道/配置ヒストグラム・τ/b over points・
  ρ≥2証人集合・安全性違反0・非極大0の全フィールドで一致（17/17 VERIFY PASS）。
- 軌道サイズヒストグラムは行カタログの出版値（K0030/K1907）と一致。
- B362出版証人が5×5 k=9のρ=2集合にD4一致（正の制御）。
- 入力カタログは出版済みcatalog.jsからバイト同一再生成、行カタログは出版blobと
  git blob SHA-1一致（6×6 k=11行は本セッションで再実行・nodes=635,407が
  出版値と一致し elapsed_s 以外バイト同一）。

## エピステミック状態

- 本項目は有限盤の完全行に対する有限計算である。n≥9、7×7 k=10..11、8×8 k=9..14、
  一般全称（K0328の一様上界、K0297/K0298のn≥10）には一切言及しない。
- 7×7 k=9の全列挙は完了しK1919として出版済み（下記addendumで本センサスに取り込んだ）。

## 2026-12-08 addendum: 7×7 k=9行のρセンサス（第18行・K0328ギャップsize 9を閉鎖）

K1919（7×7 k=9行の完全個数162,015軌道・1,295,820配置・全証人独立検証済み）の出版を
受け、同じρ/minb/τ/bセンサスを第18行として適用した（JS 35.5秒・Python第二実装で
全集計フィールド一致・VERIFY PASS）:

- **全162,015軌道（1,295,820配置）がρ=1**。ρ≥2軌道は0。K0328のギャップ
  「7×7 sizes 9-11」のうち size 9 を閉じる（残りは size 10・11）。
  本項のセンサス範囲は計1,693,028配置（397,208+1,295,820）になり、ρ≥3は引き続き不在。
- **minbヒストグラム {1: 162,010軌道（1,295,784配置）, 2: 5軌道（36配置）}**。
  minb=2の5軌道は `[0,2,4,29,32,37,41,45,46]`・`[0,4,8,12,13,20,24,29,36]`・
  `[1,3,23,24,25,30,34,35,38]`・`[1,8,12,14,24,31,37,38,40]`・
  `[1,10,12,23,24,25,36,38,47]`。すべてρ=1（K1918の分類では単独guard石型）で、
  観察4（bとτの構造的分離）の7×7での初出例。
- τ over empty points（軌道代表点）: {1: 3,596,297, 2: 2,749,237, 3: 135,038, 4: 28}。
  max τ=4は6×6 k=9/k=11と同値。b over empty points: {1: 1,761,798, 2: 2,262,208,
  3: 1,575,003, 4: 668,507, 5: 179,710, 6: 30,057, 7: 3,103, 8: 208, 9: 6}。
  max b=9（6×6 k=11の10には及ばない）。
- **観察6の更新**: 7×7ではρ=2はsize 12-14（2026-10-17既存測定）のみに現れ、
  size 7・8・9（完全列挙+2系検証）には1つもない。「ρ=2は最上位行付近のみ」の
  傾向はsize 9でも維持。size 10・11は未列挙（残ギャップ）。
- 安全性違反0・非極大0・軌道サイズヒストグラム{4:75, 8:161,940}は行ファイルと一致
  （histMatch=true・K1919の検証と独立に再導出）。

実装注記: rho_census.jsは162,015軌道の集計出力構築で
`Math.max(...orbitRecords.map(...))` のスプレッド展開がスタックオーバーフローする
潜在バグを持っていた（17行以下の最大24,898軌道では不発火）。reduce-basedの
max導出に修正して同dirに再公開した（探索・集計ロジックは不変・17行の出力は
バイト同一）。
