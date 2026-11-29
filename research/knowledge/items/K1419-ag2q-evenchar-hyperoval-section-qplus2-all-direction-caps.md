---
id: K1419
title: "AG(2,2^e) 超楕円形切断定理: 全偶数qでサイズq+2の全方向被覆完全capの普遍構成 (K1418 開放問題4の解決)"
date: 2026-11-29
type: finite-geometry
status: complete
experiment: research/experiments/ag2q-evenchar-hyperoval-section-20261129/
declaration: 6cc949b0
kit: 7a211c5d / 94a5fecb
---

# K1419: 超楕円形切断 (hyperoval section) による q+2 全方向完全capの普遍構成

K1418 の開放問題 (d)/(PROOF.md §6.4)「偶数qのAG(2,q)は常にq+2サイズの全方向被覆完全capを持つか (q=8,16で観測)」に**肯定的に解決**した。全称定理・初等的証明・3独立実装検証。

## 結果

1. **超楕円形切断定理 [PROVEN]**: q=2^h (h≥2)、PG(2,q) で H = {(t:t^2:1)} ∪ {(0:1:0),(1:0:0)} (円錐曲線 X^2=YZ とその nucleus) とする。
   - **補題A**: 全直線はHとちょうど0点または2点で交わり (水平q本=円錐の接線族は各2点・Z=0は2点・垂直q本は (c,c²,1) と (0:1:0) の2点・アフィン非垂直 q² 本は t²+mt+b=0 で0か2点)、全 C(q+2,2) 本のsecantは互いに相異なる。系: Hは3点共線なし・接線なし (=hyperoval)。
   - **補題B**: 外部直線 (Hと0点で交わる) はちょうど q(q−1)/2 本。明示例 L_inf=(1:1:b) (Tr(b)=1、y=x+b は放物線と t²+t=b で交わらず、(0:1:0)・nucleus も通らない)。
   - **補題C**: H外の全PG点はちょうど (q+2)/2 本のH-secantを通る (2s=q+2)。
   - **定理**: 任意の外部直線 L_inf に対し AG = PG \ L_inf での S=H (外部なので全点がAG側) は、**サイズq+2の完全cap** (H外のAG点の (q+2)/2≥3 本のsecantはどれもL_infでないため全てAG直線)・**全方向被覆 D=q+1** (pigeonhole: q+2点 > 方向dのq本の平行線)・**各方向ちょうど (q+2)/2 本のsecant** (2-uniformity)。
2. **系 [PROVEN]**: 全偶数 q≥4 で **k_all(q) ≤ q+2** かつ min-complete-cap(q) ≤ q+2。K1418開放問題(d)を解決。K1418のq=8 (完全10-cap全12,544個が全方向)・q=16 (k=18終端5121/5121全方向) の観測は特殊例。小qでは既知の厳密値・witnessの方が強い (k_all(8)=6, k_all(16)=9, q64 witness 24, q128 witness 38)。本定理の価値は**普遍性** (全偶数qで構成+全方向の証明)。
3. **明示witness [VERIFIED-WITNESS]** e=2..7 (q=4..128): 標準AG座標に落とした射影変換 (行 (1,0,0),(0,1,0),(1,1,b)) によるids (gfcap規約 i=y*Q+x) を out/hyperoval_section_witnesses.json に出版 (q4 k6・q8 k10・q16 k18・q32 k34・q64 k66・q128 k130)。
4. **探索アペンディックス [HEURISTIC・打ち切り開示]** (k_all(32)/min-complete-cap(32) ∈ [10,14]): SA k=13 seeds 2/3/5 各1000 restart ×800k iters NOTFOUND (600-restart再実行も同一)。k=12・greedy掃射は実行環境リセット5回のため [NOT-RUN-TO-COMPLETION]。いずれも探索結果であって非存在主張ではない。

## 検証

3独立実装: (1) verify_hyperoval.py (log/exp表GF、PG水準 H0–H3、全secantの全点へのincidence蓄積) e=2..7 ALL PASS、(2) verify_ag_independent.py (桁ごと多項式環GF(2)[t]/(mod)、log/exp不使用、全3点組brute cap・全直線マーキング完全性・方向census) e=2..7 ALL PASS、(3) 出版較正済みK1414 `gfcap census` (C) e=2..6 cap/complete/all_dirs PASS (gfcapはk≤96バッファのためq=128は不使用と開示、q=128は(1)(2)の2実装で二重被覆)。fresh_run.sh FRESH-RUN-OK (17ファイルbyte一致)、fetch-back 17/17 byte一致。

## 開放問題 (新規・本定理由来)

(a) 偶数qでサイズq+1の全方向被覆完全capは存在するか (放物線 q・D=q−1 と本定理 q+2・D=q+1 の間)。 (b) secant-uniformity (方向あたりsecant数の一様性) を完全capの分類不変量として一般化 (放物線の非零slope方向 q/2 本/方向と切断の (q+2)/2 本/方向)。 (c) K1418 (a)(b)(c) (サイズq完全capの D=q−1、Dの強下界、k_all の q32/64/128 厳密化) は開放のまま (本定理は普遍上界 q+2 のみ追加)。

## 備考

- 11x11 空盤・19 central-reply roots・二石root・第三手・S2・全closure class は全時点 UNKNOWN・verdict 不消費 (有限幾何 bookkeeping のみ)。
- 並走レーン (宣言 6d8497ab: q17/q19 k=8 exhaustion 等) とは主題非重複。n11レーンの成果とは無関係。
- 文献チェックは本環境では未実施 (conic+nucleusのhyperoval性は古典的; 新規性の主張は「AG切断としての完全性+全方向+secant一様性の命題化とK1418開放問題の解決」であり、hyperoval自体の発見を主張するものではない)。
