# Claim: 0952z hi-rays相互検証 — K3044の[LEADING]不一致を厳密判定で解消・全交点ブラケット取得 — 0920z 2026-12-23 パート2

Status: CLOSED (complete; xcheck script + output published, K3045/README/MANIFEST updated)

高速レーン 0920zセッション パート2（K3045出版後）。並走0952zセッションが
K3044キットに出版した交点bracket設計29レイ（hi-rays-slim.jsonl）を、
本セッションの厳密閉形式（K3045）で相互検証した。

## 主張

1. **[COMPUTED] 相互検証 28/28 PASS**: hi-rays 29レイのうち s*∈[1/4,1)
   の28レイが、K3045の族rung同一性・閉形式・勝者判定・verdictの
   すべてで一致（fam勝利20: rung同一性+閉形式20/20、diag勝利8:
   tp包絡同点8/8、verdict 28/28）。残り1件（ray544x173, s*=0.2492）
   は s*<1/4 で理論範囲外と正しく判定。
2. **[COMPUTED] K3044の[LEADING]不一致5件は厳密判定で0件に解消**:
   K3044 §11の勝者写像leading order不一致（c_2,c_4,c_5,c_6近傍の
   5レイ）は、厳密閉形式による勝者判定では全レイで記録データと一致。
   不一致の正体はleading mapのO(φ)シフトであり、K3044の観測説明を
   厳密側から確認。
3. **[COMPUTED] 全交点ブラケット取得**（hi-rays経由、tscan B併記）:
   - c_1=1−√2/2∈(0.29173,0.29434)（tscan B: (0.29216,0.29541)）
   - 1/3∈(0.33145,0.33470)／(0.33195,0.33537)
   - c_2=√2/4: E|diag∈(0.35360,0.35372)（tscan B、+O(φ)シフト）
   - c_3=(4−√2)/6∈(0.42889,0.43142)／(0.42932,0.43255)
   - 1/2∈(0.49962,0.50008)、2/3∈(0.66474,0.66681)
   - c_7=1−√2/8∈(0.82267,0.82453)（band 0・band 1両方）
   - c_4・c_5・c_6のブラケット端がK3044のシフト観測と正確に一致:
     J勝ち t=27 が s*=0.56911=c_4+7e-5、H勝ち t=125 が
     s*=0.64627=c_5−1.8e-4、H'勝ち t=668 が s*=0.70727=c_6+1.6e-4
     （いずれもK3044 §9観測値そのもの）。
     O(φ)シフトの符号・大きさを両セッションが独立に定量確認。
   - band 1でも c_1・c_7 のブラケットを確認（本キットで初）。

## エビデンス

- 検証器: research/experiments/ktpi-vertex-cluster-windows-0920z-20261223/
  scripts/hi_rays_xcheck.py（vertex_windows_verify.py の check_recordを
  再利用、hi-rays-slim.jsonl は引数指定・K3044キット既刊）。
- 出力: outputs/hi-rays-xcheck.txt（28/28 PASS・分布・band別ブラケット）。
- K3045 item・README・MANIFESTをパート2内容で更新（キット計18ファイル）。

## エピステミック注記

- 相互検証は[COMPUTED]（有限レコードの厳密照合）。ブラケットは
  レイの離散性による幅を持ち、理論定数の一致は包含関係として表明。
- K3044の[PROVED]群・本キットの[PROVED]群はいずれも不変・不消費。
  hi-raysデータの所有権は0952zセッション（再出版せず参照のみ）。
- 11×11接続変更なし。verdicts不消費・adoption-pending scratch不変。
