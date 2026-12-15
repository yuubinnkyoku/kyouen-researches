---
id: K2419
title: "K2418次課題(a)決着 TSMI-K7MECH: K=7逆転の機序は構造変化でなく粗収支の僅差シフト——size5→size9フローはK=7でbetter 78/worse 57・粗利得822/粗損失683（純+139）に対しK=5ではbetter 56/worse 55・646/1,261（純−615）で敗北キーの粗損失がK=5の約半分（683 vs 1,261）なのが反転の主因・新規pickは全Kでpos_1が過半（K=7で41/78=53%・次点pos_8 24）・per-fold s5−s9はK=7で[53,−43,196,−39,71,−93,−6]とfold 3の+196が最大寄与の符号混合"
kind: computation
status: computed
topics: [n11, walk-order, coordinator, menu, cross-validation, oos, fold-stability, mechanism, implementation-order, measurement, certificates]
aliases: [TSMI-K7MECH, K7MECH, PICK-CHANGE-FLOW, GROSS-GAIN-LOSS]
relations:
  - {type: extends, target: K2418, note: "次課題(a)決着: K=7逆転のper-fold・keyレベル機序分解"}
  - {type: extends, target: K2417, note: "OOS曲線のsize依存の機構面補強——僅差現象として定量"}
artifacts:
  - {path: research/experiments/n11-tsmi-k7mech-1915z-20261215/scripts/xc_k7m.py, role: measurement, note: "出版K2418 kit（xc_fold.py・sha256 05171f56…・git blob a0880958…）verbatim + part Y（Y1 per-fold分解・Y2 keyレベルpick変化フロー）・決定論的・stdlibのみ・float不使用・環境リセット後に出版K2418 kitからbyte完全一致で再構築（失われたrun1と全測定値・checks数が一致）"}
  - {path: research/experiments/n11-tsmi-k7mech-1915z-20261215/output/xck7m-log.json, role: log, note: "XCK7M_OK checks=5,283,200 failures=0・part_o〜part_x（K2418全pin再現）+part_y・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-tsmi-k7mech-1915z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# mechanism of the K=7 reversal (TSMI-K7MECH)

K2418 次課題 (a) の決着。出版 K2418 kit（xc_fold.py）を
verbatim 再利用し part Y を組んだ。本 kit は一度構築・
実行後に実行環境リセットでローカルファイルを失い、
出版済み K2418 kit（GitHub 上・git blob SHA a0880958…）
から byte 完全一致で再取得して part Y を再適用した。再
構築版は失われた run1 と全測定値・checks 数が完全一致。

## 設計

1. **Y1**: 出版順序固定 OOS 曲線の per-fold 分解（K ∈
   {3,5,7,10} 各 K×13 の test fold 寄与行列）。fold 行
   総和 == K2418 出版 X2 曲線を pin。
2. **Y2**: key レベル pick 変化フロー。test key 毎に
   size5/size9/all13 の train-fitted pick を計算し、
   テスト費用差の正負で better/worse/unchanged 分類、
   粗利得・粗損失を曲線差に pin。利得キーの新規 pick
   変種ヒストグラム。

## 主結果

1. **K=7 逆転は粗収支の僅差シフト（K2418(a) の決着）**:
   size5→size9 フローは K=7 で better 78 / worse 57 /
   unchanged 2,813・粗利得 822 / 粗損失 683（純 +139）。
   K=5 は better 56 / worse 55 / 2,154・646 / 1,261
   （純 −615）。pick 変化キー数は同程度だが**敗北キー
   の粗損失が K=5 の約半分（683 vs 1,261）**なのが反転
   の主因。K=3 は 510/1,126（純 −616）・K=10 は
   828/966（純 −138）。
2. **新規 pick は全 K で pos_1 が過半**: K=7 の利得
   78 キーで pos_1 41（53%）・pos_8 24・pos_32 9・
   neg_32 4。K=5 は pos_1 25・pos_8 19。K=10 は pos_1
   56・pos_8 27。変種 6〜9 の OOS 価値は pos_1（と
   pos_8）に集中。
3. **per-fold s5−s9 は K=7 で符号混合**: [53, −43,
   196, −39, 71, −93, −6]（fold 3 の +196 が最大寄
   与）。K=5 は [−222, −2, −366, 15, −40] と概ね
   size 5 優位。s5−s13 も K=7 で [83, −190, 164, 22,
   −7, −106, 78]。
4. **flow5_13 も同型**: K=7 で 1,027/983（純 +44 =
   500,481 − 500,437）・K=5 で 708/1,444（純 −736）。
   新規 pick は pos_1 39・pos_8 24・pos_16 10。
5. **実装への含意**: 純 +139 は粗フロー 1,505 の 9%
   で、K=7 逆転は fold 分割の入れ替えで敗北キーの損
   失が偶然半減する程度の僅差現象。K2418 の「中間サ
   イズ（4〜9）が頑健・特定 size は分割依存」を機構
   面から補強。

## 検証

- K2418 kit 全 pin 同 run 再現 + K2418 出版 X2 曲線
  4 本（K=3/5/7/10・13 要素すべて）hard pin・SUB5/
  SUB9 index 構成 pin。
- part Y 固有: Y1 fold 行総和 == 出版 X2 曲線（全
  K・全 size）・Y2 key 総数 pin・Y2 粗利得−粗損失
  == 曲線差 pin（flow59・flow5_13 両方・全 K）。
- XCK7M_OK checks=5,283,200 failures=0・3 回
  byte-identical（run log sha256 ea65f081…・JSON
  sha256 c33c8f02…・stderr 空・~31s/run）。

## エピステミック状態と次課題

- 全測定は K2370〜K2418 と同一 229 合成 census（固定
  LCG・568,836 ペア・126,518 未解決・NONE 28,682）の
  証明会計。CV は同一 census 内の位置分割（a-priori
  開示）での転移測定で実 df-pn 局面への外挿は別課
  題。表・チェーンは sound な walk 順序の費用選択で
  soundness に影響しない。census fit で普遍定数では
  ない。
- 運用面の記録: 本 kit の初回構築・run1 は実行環境
  リセットで喪失。出版済み K2418 kit からの再構築
  （blob SHA 照合）で全測定値が再現し、決定論的
  kit + GitHub 出版の組が環境障害に対して頑健である
  ことを実証。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消
  費・check.py/build.py 未実行（repo checkout なし・慣
  例開示）・mount は scheduled task のため到達不可。
  K 番号は push 直前スキャンで確認した未使用番号
  （kit docstring の番号は暫定・検証チェーン保持のため
  run 後不変）。
- 次課題: (a) pos_1 の OOS 価値の源泉——pos_1 が
  train-argmin に浮上する key の特徴（dm2/d2/wk 分布
  ・census 内で測定可能）。【→ K2425 で決着: 浮上の
  過半（54〜57%）は c13 index 順の tie-breaking
  artifact（zero train margin・displaced pos_2 63〜
  73%）で、単独 OOS 価値は fold 分割依存（−85/−440/
  +200/+76）・頑健に OOS 正な第 6 変種は neg_32 の
 み】(b) 実 df-pn 探索局面での
  5 変種 prefix 表の再フィット（mount 必須・
  K2416(c)/K2417(b)/K2418(b) と統合）。(c) closed 残差
  45,917 の per-pair 試行シミュレーション（K2416(d)
  残置）。(d) winner mask 56 通りの幾何学的特徴付け
  （K2416(a) 残置）。【→ K2422 で決着: K2416(a) 参照
  ——mask 幾何は (d2, wk) 平面の単調構造で cross-
  sign は近距離広バンドに集中】


