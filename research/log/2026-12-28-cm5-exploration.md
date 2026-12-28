# 2026-12-28 cm5-exploration (高速レーン, 2026z セッション)

## 概要

K3694 (c=j−4 探索)・K3696 (cm4 classifier、同日 2025z レーン) の直後、
**c=j−5 ラインの探索観察**を **K3697 (kind: observation, status: open)**
として出版した。並走 2025z レーンが cm4 master theorem 化
(NOTES-cm4exp §6 タスク 4+5) に着手済みのため、重複しない
次の未開拓ラインとして選んだ。

## 手順

1. 最新 main・AGENTS.md・knowledge README・K3694/K3695/K3696 の確認
   (K3695 が 20:24:55Z・K3696 が 20:28:58Z 出版済みのため
   c=j−4 系はすべて並走レーン所有、c=j−5 を選定)。
2. engine pin 447f639d 再取得 (sha256 952fcdae… 一致確認)。
3. probe_cm5.py (発見グリッド b∈[1,4], m≤18, j≤12, z≤30) →
   fit/PURE/ANOMALY の全行分類。fit z* の (b,m,j) マップから
   (z0,P) パラメータ化・j-plateau・d=m−b 一様性を発見。
4. probe_cm5b.py (法則テスト) を b≤6→b≤8 に拡張: OTHER=0。
5. probe_slices5.py で境界スライス A7 (c=k−7)・S6 (c=−6) を決定。
   1-removal が z を +1 する engine 規則により B 子は c=−6 落下。
6. verify_cm5law.py (統合) + verify_deepz.py (深部 z≤150) で
   約 65.5 万セル ALL PASS。

## 新規結果

- **c=j−5 は崩壊**: alive 帯 m≤b+6、d≥7 全行 dead、zstar≤10。
  K3694 の m-slope 偶奇交互 (観察 A) が s=5 で成立。
- **j-plateau**: j≥4 で z*=P が j 非依存 (シリーズ初の様相)。
- **(z0,P,j) 普遍性**: 振る舞いは 9 型 + dead に帰着、違反 0。
  コーナー 3 セル (m+b≤4) は b 依存でシリーズ初の b 依存小 m コア。
- **パリティ連鎖 echo**: K3693 echo の一般化、最大三重。
- **A7 は k≥4 で一律サンドイッチ@4、S6 は m≥7 で純パリティ
  (初の dead 単トークンスライス)**。prove_cm5.py の oracle が揃った。

## 次課題

1. A7/S6 スライス証明 (K3695 prove_slices4.py 改造、容易な見込み)。
2. (z0,P) 帰納の定式化 (子の遷移解析・コーナー分離)。
3. prove_cm5.py カバーグリッド帰納 + 遠方一様補題 → c=j−5 master theorem。
4. c=j−6 (s=6, 偶数) の探索: m-slope 交互予想では非崩壊 (+1)。
   j-plateau の更深版・スライス A8/S7 (c=k−8/c=−7) が未見。
5. (m,b,c,1^j) 3 部分版・GU Σ′ スライス拡張・bound−8 census は
   引き続き保留 (K3693/K3694/K3695 log と同じリスト)。

## エピステミック定型文

本ログの主結果はすべて有限グリッド上の経験的観察 (K3697, open)。
11×11 は範囲外。verdicts は消費しない、全 row は adoption-pending
scratch、WIN/LOSS 判定は chain-owner 専権、check.py / build.py は
未実行 (PC 到達不可、scheduled task)。
