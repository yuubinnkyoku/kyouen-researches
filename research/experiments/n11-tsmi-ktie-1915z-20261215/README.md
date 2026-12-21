# N11 TSMI-KTIE kit (K2416, long lane 1915z, 2026-12-15)

K2414 次課題 (a)/(b) の決着キット（interleave 周期 k の
同点破壊構造・tsmxm 両極化の幾何対照・greedy 変種実装順
チェーン）。出版 K2414 kit（xc_exc.py・sha256
be719ba9…）を verbatim 再利用し、part V のみを追加する
（part O〜U は全 pin を同 run で再現）。

## 設計（part V・KTIE）

part T の per-pair record から 3 つの測定を組む:

- **V1**: 12 tsmixc 変種（interleave 族）内の同点構造。
  per-pair の interleave 族最小値を達成する変種数
  (att12i) のヒストグラム（全体・tt 別）・非完全同点
  ペアの canonical winner mask ヒストグラム・同 sign vs
  cross sign・k-grid span。
- **V2**: tsmxm_merged 両極化の 3 人口（att1 唯一勝者
  13,664 / att1 唯一勝者 interleave 2,134 / att12 唯一
  敗者 tsmxm 3,086）の tt 別・特徴平均（厳密有理数）・
  margin/gap ヒストグラム。
- **V3**: greedy 変種実装順チェーン。(dm2,d2,wk) メ
  ニュー上と per-pair floor 上で、best single から
  周辺価値最大の変種を 1 つずつ追加する 13 ステップ。
  単調性と端点（490,182 / 440,234 / 523,462）を機械検証。

## 主結果

1. **interleave 族の完全同点は 5,449 ペア（19.0%）のみ
   ——23,233 ペア（81.0%）で周期 k が費用差を持つ**:
   att12i ヒストグラム: 12→5,449・2→7,175・1→6,484・
   4→3,187・3→2,075・6→1,718・5→1,258・9→547・…
   tt 別の完全同点率は certified 40.9%・exhausted
   54.3% に対し closed は 13.2% だけ。
2. **winner mask はわずか 56 通りで、連続 k 区間×単
   sign に構造化**: same-sign 19,695（84.8%）vs
   cross-sign 3,538。top mask は (pos_1,pos_2) 3,155・
   (neg_1,neg_2) 2,682・(neg_1) 単独 2,663・(pos_1)
   単独 2,096・(neg_1,neg_2,pos_1,pos_2) 1,639・
   pos 全部 1,025・(pos_4..32) 894・(pos_2..32) 871・
   (neg_4..32) 629・
   neg 全部 460。k-span は 1（7,476 ペア）と 0
   （6,810）に集中。
3. **tsmxm 両極化の幾何対照（K2414(a) 決着）**:
   tsmxm 唯一勝者 13,664 ペアは 95.9% closed・margin
   は小さい（mean 2.41・mode 2・max 22）。interleave
   唯一勝者 2,134 ペアは 98.7% closed で **d2 が大
   （mean 65.4 vs tsmxm 勝者 48.6）・wk が小（1.22 vs
   1.87）**——遠距離ペアで interleave が merged に勝
   つ。tsmxm 唯一敗者 3,086 ペアは 65.4% certified で
   **d2 が小（mean 8.46）・wk が大（5.16 vs 1.87）**——
   近距離・広バンドペアで merged 順序が厳密に劣る。
   margin/gap: inter 勝者 mean 5.30（max 63）・tsmxm
   敗者 gap mean 8.93（79.3% が 1）。
4. **greedy チェーン: 2 変種でメニュー価値の 90.5% を
   捕獲（K2414(d) の実装順定量）**: (dm2,d2,wk) メ
   ニュー鎖: tsmxm 523,462 → +tsmixc_pos_2 493,333
   （−30,129）→ +pos_4 491,926 → +neg_1 491,279 → …
   → 490,182。{tsmxm, tsmixc_pos_2} の 2 変種表で全
   13 変種メニューとの差 33,280 のうち 30,129 を回収。
   floor 鎖: tsmxm 523,462 → +tsmixc_pos_16 464,068
   （−59,394）→ +neg_32 449,854 → … → 440,234。
   floor の最初の辺は pos_16（メニューの pos_2 と異な
   る——表の汎化と per-pair 最適で実装優先順位が変わ
   る）。以降の周辺価値は急速に減衰（メニュー鎖は size
   4 以降 1 変種あたり ≤600）。

## 検証層

- K2414 kit の全 pin を同 run で再現（part O〜U・
  XCEXC_OK 相当の全 check）+ K2414 出版値の hard pin:
  att12 唯一敗者 tsmxm 3,086・att1 唯一勝者 tsmxm
  13,664・att1 15,798・(dm2,d2,wk) メニュー 490,182・
  floor 440,234・tsmxm 単一 523,462。
- part V 固有: V1 総数 28,682・sign 分割整合・V2 3 人
  口の n/margin/tt 総数 pin（2,134 = 15,798 − 13,664
  も pin）・V3 チェーン単調性・端点 == 出版値・
  single/all13 メニュー・floor の再計算 pin。
- XCKTIE_OK checks=5,282,852 failures=0・3 回
  byte-identical（run log sha256 fa0db36a…・JSON
  sha256 085e34a6…・stderr 空・~32s/run・stdlib のみ・
  float 不使用・決定論的 LCG）。

## エピステミック状態

全測定は K2370〜K2414 と同一 229 合成 census（固定 LCG・
568,836 ペア・126,518 未解決・NONE 28,682）の証明会計。
チェーン・表は sound な walk 順序の費用選択で
soundness に影響しない。census fit で普遍定数ではない。
実 df-pn 局面への外挿は別課題。**11×11 空盤は UNKNOWN
（不変）**・verdicts 不消費・check.py/build.py 未実行
（repo checkout なし・慣例開示）・mount 不可
（scheduled task 実行）。
