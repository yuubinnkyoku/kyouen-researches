# N11 TSMI-K7MECH kit (K2419, long lane 1915z, 2026-12-15)

K2418 次課題 (a) の決着キット（K=7 逆転の機序）。出版
K2418 kit（xc_fold.py・sha256 05171f56…）を verbatim 再利
用し、part Y（Y1・Y2）のみを追加する（part O〜X は全 pin
を同 run で再現）。

再構築の開示: 本 kit は一度構築・実行（XCK7M_OK
checks=5,283,200 failures=0・run1 出力）後に実行環境の
リセットでローカルファイルを失った。出版済み K2418 kit
（GitHub 上の xc_fold.py・git blob SHA a0880958…）から
byte 完全一致で再取得し、part Y を再適用した。再構築版は
失われた run1 と全測定値・checks 数が完全一致（決定論的
kit の再現性の実証例としても記録値）。

## 設計（part Y・K7MECH）

- **Y1**: 出版順序固定 OOS 曲線の per-fold 分解（K ∈
  {3,5,7,10} 各々で K×13 の test fold 寄与行列）。fold
  行の総和 == K2418 出版 X2 曲線を機械検証。
- **Y2**: key レベルの pick 変化フロー。各 K・各 fold
  の test key 毎に、size 5 prefix・size 9 prefix・全 13
  の train-fitted pick を計算し、(size5 pick の test
  費用) − (size9/all13 pick の test 費用) の正負で
  better/worse/unchanged に分類、粗利得・粗損失の総和
  を曲線差に pin。利得キーの新規 pick 変種のヒストグ
  ラム。

## 主結果

1. **K=7 逆転は構造変化でなく粗収支の僅差シフト
   （K2418(a) の決着）**: size5→size9 フローは K=7 で
   better 78 / worse 57 / unchanged 2,813・粗利得 822・
   粗損失 683（純 +139）に対し、K=5 では better 56 /
   worse 55 / unchanged 2,154・646 / 1,261（純 −615）。
   pick 変化キー数は同程度（133 vs 111）だが、**敗北
   キーの粗損失が K=5 の約半分（683 vs 1,261）**なの
   が反転の主因。K=3 は 510/1,126（純 −616）・K=10 は
   828/966（純 −138）。
2. **新規 pick は全 K で pos_1 が過半**: K=7 の利得
   78 キーの新規 pick は tsmixc_pos_1 41（53%）・
   pos_8 24・pos_32 9・neg_32 4。K=5 は pos_1 25・
   pos_8 19・pos_32 8・neg_32 4、K=10 は pos_1 56・
   pos_8 27。変種 6〜9（pos_32, pos_1, pos_8, neg_32）
   の OOS 価値は pos_1（と pos_8）に集中。
3. **per-fold の s5−s9 は K=7 で符号混合**: [53, −43,
   196, −39, 71, −93, −6] で fold 3 の +196 が最大
   寄与（K=5 は [−222, −2, −366, 15, −40] と概ね
   size 5 優位）。s5−s13 も K=7 で [83, −190, 164,
   22, −7, −106, 78] と混合。逆転は特定 fold の局所
   現象でもある。
4. **flow5_13（size5→全 13）も同型**: K=7 で 1,027 /
   983（純 +44 = 500,481 − 500,437）・K=5 で 708 /
   1,444（純 −736）。all13 逆転も僅差の粗収支で、
   新規 pick は pos_1 39・pos_8 24・pos_16 10。
5. **実装への含意**: K=7 逆転は「size 9 が構造的に
   最適になる」のでなく、fold 分割の入れ替えで
   敗北キーの損失が偶然半減する程度の僅差現象
   （純 +139 は粗フロー 1,505 の 9%）。K2418 の「中間
   サイズ（4〜9）が頑健・特定 size は分割依存」結論
   を機構面から補強。

## 検証層

- K2418 kit の全 pin を同 run で再現（part O〜X・
  XCFOLD_OK 相当の全 check）+ K2418 出版 X2 曲線 4 本
  （K=3/5/7/10 の 13 要素すべて）の hard pin・SUB5/
  SUB9 の index 構成 pin。
- part Y 固有: Y1 fold 行総和 == 出版 X2 曲線（全
  K・全 size）・Y2 key 総数 pin（better+worse+
  unchanged == test key 総数）・Y2 粗利得−粗損失 ==
  曲線差 pin（flow59 と flow5_13 の両方・全 K）。
- XCK7M_OK checks=5,283,200 failures=0・3 回
  byte-identical（run log sha256 ea65f081…・JSON
  sha256 c33c8f02…・stderr 空・~31s/run・stdlib のみ・
  float 不使用・決定論的 LCG）。

## エピステミック状態

全測定は K2370〜K2418 と同一 229 合成 census（固定
LCG・568,836 ペア・126,518 未解決・NONE 28,682）の
証明会計。CV は同一 census 内の位置分割（fold =
pos_idx % K・a-priori 開示）での転移測定であり、実
df-pn 局面への外挿は別課題（K2416(c)/K2417(b) と統
合・mount 必須）。表・チェーンは sound な walk 順序の
費用選択で soundness に影響しない。census fit で普遍
定数ではない。**11×11 空盤は UNKNOWN（不変）**・
verdicts 不消費・check.py/build.py 未実行（repo
checkout なし・慣例開示）・mount 不可（scheduled task
実行）。
