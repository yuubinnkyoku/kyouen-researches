---
id: K2414
title: "K2413次課題(a)(d)・K2411(b)後半決着 TSMI-XEXC: (dm2,d2)キーの第2特徴細分化は最大1,150（2.2%）で(dm2,d2,wk)=(dm2,d2,delta1)がCV下でも新最良OOS表499,847（(dm2,d2) cv比−1,457・bk/cntはd2の関数で細分化無効を機械確認）・k=1切替は1,064が上限・closed headroom 48,178はh>0の7,628ペアに全量集中（h=0は15,371ペア）し長裾・cell集中度はtop10で14.5%のみで拡散・特徴無分離——closed残差の回収はper-pair選択のみ・att12=3,088の唯一敗者は3,086ペアでtsmxm_merged（gap 79.3%が1・d2小に集中）・att1の86.5%はtsmxmが唯一勝者で両極化"
kind: computation
status: computed
topics: [n11, walk-order, coordinator, menu, residual-analysis, exception-rules, cross-validation, certificates, measurement, tie-anatomy, closed-pairs]
aliases: [TSMI-XEXC, XEXC, CLOSED-ANATOMY, ATT13-TIE, SECOND-FEATURE-REFINEMENT]
relations:
  - {type: extends, target: K2413, note: "次課題(a)(d)決着: (dm2,d2)メニューの第2特徴細分化・k=1切替規則・att13同点解剖"}
  - {type: extends, target: K2411, note: "次課題(b)後半決着: closedペア残差のwalk順序構造——headroom集中・拡散・特徴無分離を定量し特徴ベース条件の不在を決着"}
  - {type: extends, target: K2410, note: "xc13メニューの第7キー(dm2,d2,wk)（=(dm2,d2,delta1)）を追加測定。CV下で新最良OOS表（499,847）"}
artifacts:
  - {path: research/experiments/n11-tsmi-xexc-1914z-20261215/scripts/xc_exc.py, role: measurement, note: "出版K2413 kit（xc_rule.py・sha256 7b9e2670…）verbatim + part U（U1細分化メニュー・U2切替規則・U3 closed解剖・U4同点解剖）・決定論的・stdlibのみ・float不使用"}
  - {path: research/experiments/n11-tsmi-xexc-1914z-20261215/output/xcexc-log.json, role: log, note: "XCEXC_OK checks=5,282,798 failures=0・part_o〜part_t（K2413全pin再現）+part_u・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-tsmi-xexc-1914z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# (dm2,d2) exception refinement + closed/tie anatomy (TSMI-XEXC)

K2413 次課題 (a)・(d) と K2411 次課題 (b) 後半の決着。
出版 K2413 kit（xc_rule.py）を verbatim 再利用し、part T
の per-pair record（13 xcert コスト + a-priori 特徴量 +
fold + merged tt）から part U を組んだ。

## 設計

1. **U1**: (dm2,d2) の第 2 特徴細分化 (dm2,d2,f)
   （f ∈ wk・bk・g・cnt・dp2・delta1・nbd）の xc13
   per-group メニュー。in-sample と位置分割 5-fold CV
   （part P と同一の a-priori 分割・empty train は
   first-index 規約）。
2. **U2**: (dm2,d2) base 上の per-group k=1 条件付き切替
   規則。all13 と restricted（tsmixc_neg_1/pos_1）の両
   ターゲット・global 単一規則・re-fit CV（train-fitted
   表・base は part T dm2_d2 cv_menu 501,304 に pin）。
3. **U3**: tt 別 per-pair headroom h = tsmxm_merged −
   best13 と (dm2,d2) メニュー残差 sdd のヒストグラ
   ム・closed (dm2,d2) cell 集中度・h>0 ペアの勝者分布
   ・h=0 vs h>0 の特徴平均対照。
4. **U4**: att13 同点の解剖。att12 = 3,088 ペアの唯一
   厳密敗者変種・gap・tt/d2 分布。att13 = 312 ペア
   （全 13 変種同点）と att1 = 15,798 ペア（唯一勝者）
   の分布。

## 命題

1. **第 2 特徴は (dm2,d2) 残差 51,098 のうち最大 1,150
   しか回収しない（computed）**: (dm2,d2,wk) =
   (dm2,d2,delta1) 490,182（563 グループ・−1,150）・
   (dm2,d2,dp2) = (dm2,d2,g) 490,921（543・−411）・
   (dm2,d2,nbd) 491,159（530・−173）。(dm2,d2,bk) =
   (dm2,d2,cnt) は 491,332（523 グループ）で細分化ゼロ
   ——bk = d2_bucket(d2)・cnt = d2 クラスの census 数
   はいずれも d2 の関数なので (dm2,d2) 上は定数（機械
   確認・グループ数不変で証明）。wk と delta1・g と
   dp2 はメニュー・CV・グループ数まで完全一致し、
   (dm2,d2) を条件とした関数従属性を示唆する。
2. **CV 下で (dm2,d2,wk) が新最良 OOS 表（computed）**:
   cv_menu 499,847（in-sample 490,182・inflation
   +9,665・empty train 59 グループは first-index 規約・
   開示）= (dm2,d2) cv_menu 501,304 比 −1,457・tsmxm
   単一 523,462 比 −23,615。deployable 表の更新。
3. **k=1 切替規則は 1,064 が上限で細分化メニューに
   劣る（computed）**: wk/delta1 all13 saving 1,064
   （21 スイッチグループ・517 override・うち負 228
   ペア −923）・restricted 655。global 単一規則は最大
   99（delta1→tsmxm）で無価値。re-fit CV でも規則
   （500,004）は細分化メニュー（499,847）に及ばず、
   K2413 と同様「規則より表」が OOS でも維持。
4. **closed headroom 48,178 は h>0 の 7,628 ペアに全量
   集中し、拡散して特徴分離がない（computed・K2411(b)
   後半の決着）**: h=0 は 15,371 ペア（66.8%）で
   tsmxm_merged が per-pair 最適。h ヒストグラムは長裾
   （h=1: 1,644・h=2: 1,366・h=3: 816・…・h=89: 1・
   mean 6.32）。(dm2,d2) 残差 45,917 は sdd>0 の 8,509
   ペア・386 正 cell に拡散（top5 cell 8.0%・top10
   14.5%・最大 cell (46,37) 831 = 1.8%）。h>0 vs h=0 の
   特徴平均は無分離（dm2 56.96 vs 52.18・d2 49.10 vs
   48.61・g 1.30 vs 1.40・wk 1.81 vs 1.81）。h>0 ペアの
   勝者は 12 interleave 変種すべてに拡散（最大
   tsmixc_neg_1 1,893 = 24.8%・tsmxm は構成上 0）。
   特徴ベースの「閉鎖までの walk 順序が最適化できる
   条件」は存在せず、closed 残差の回収は per-pair
   選択（hindsight = floor そのもの）のみ。
5. **att13=12 の 3,088 ペアの唯一の敗者は 3,086 ペアで
   tsmxm_merged（computed・K2413(d) の決着）**: 残り 2
   ペアは tsmixc_neg_32/pos_32 が各 1。gap は min 1・
   max 272・mean 8.93・79.3% が gap=1。tt 別は
   certified 2,018・closed 669・exhausted 401（非
   closed の att12 率は 40.8%/54.3% と高い）。d2 小に
   集中（d2=2: 1,470・d2=4: 805・d2=10: 205）。
6. **tsmxm_merged は両極化変種（computed）**: att1 =
   15,798 ペアの 86.5% で tsmxm_merged が唯一の勝者
   （closed 内でも 86.2%）。att12 では 99.94% で唯一の
   敗者。12 interleave 変種はほぼ常に互いに同点で、
   「全変種が等しい」att13 = 312 ペア（311 closed +
   1 certified・floor 寄与 4,166・d2=13/10 中心）は
   variant-invariant。interleave 周期 k の選択は
   ほとんどのペアで費用差を持たず、順序（merged vs
   interleave）のみが効く。

## 検証層

- K2413 kit 全 pin を同 run で再現（part O〜T）+
  K2413 出版値の hard pin: (dm2,d2) メニュー 491,332・
  残差 51,098・closed headroom 48,178・closed
  dm2_bucket saving 48,941・att ヒストグラム
  （12: 3,088・13: 312・1: 15,798）。
- part U 固有: record 分割総数 28,682・U1 細分化単調性
  （≤ dd メニュー・≥ floor）と CV ≥ floor・U2 会計恒等
  式・saving ≤ 残差・CV base == part T dm2_d2 cv_menu
  501,304・U3 tt 別 headroom/saving/floor/recovery ==
  part S/part T 値・closed cell 総和 == closed sdd・
  U4 att ヒストグラム == part S・att12 唯一敗者の一意
  性・att1/att12/att13f 総数 pin。
- XCEXC_OK checks=5,282,798 failures=0・3 回
  byte-identical（run log sha256 380f516a…・JSON
  sha256 e9a2241e…・stderr 空・~29s/run）。

## grade・意義・開示

- grade: 命題 1〜6 は computed 完全測定（229 合成局面・
  開示済み固定 seed LCG・K2370〜K2413 と同一 census）。
  表・規則は census fit で普遍定数ではない。CV は同一
  census 内の位置分割での転移測定（実 df-pn 局面への
  外挿は別課題・mount 必須）。全規則は sound な walk
  順序の費用選択で soundness に影響しない。
- 意義: (i) K2413(a) への完全定量回答——(dm2,d2) の
  上に a-priori 第 2 特徴で積み増せる残差は 1,150
  （2.2%）が上限で、k=1 切替（1,064）・global 単一規則
  （≤99）はいずれも表に劣る。deployable 表は
  (dm2,d2,wk)（563 グループ・13 変種・CV 499,847）に
  更新。(ii) K2411(b) 後半の決着——closed headroom は
  1/3 のペアに全量集中するが長裾で拡散し、特徴分離が
  ないため per-pair 選択以外の回収ルートは census 内
  に存在しない。(iii) K2413(d) の決着——att12 同点の
  正体は「12 interleave 変種が全同点で merged 順序のみ
  厳密敗者」。tsmxm の両極化（att1 唯一勝者 86.5% /
  att12 唯一敗者 99.94%）は、coordinator が 13 変種を
  実装する場合の per-pair 選択の見込みを特徴づける。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount は scheduled task のため到達不可。K 番号は push
  直前スキャンで確認した未使用番号（kit docstring の
  番号は暫定・検証チェーン保持のため run 後不変）。
- 次課題: (a) tsmxm 両極化の幾何構造——merged 順序が
  閉鎖を早める条件の特徴付け（att1 唯一勝者 13,664
  ペア vs それ以外の対照・census 内で測定可能）。
  【→ K2416 で決着: tsmxm 唯一勝
  者 13,664 ペアは 95.9% closed・
  margin mean 2.41、interleave 唯
  一勝者 2,134 ペアは d2 大（65.4
  ）・wk 小（1.22）の遠距離、tsmxm
   唯一敗者 3,086 ペアは d2 小（
  8.46）・wk 大（5.16）の近距離広
  バンド——両極化の駆動力は 
  (d2,wk) 平面上の位置】
  (b) interleave 周期 k の同点破壊構造——att2〜att11
  の中間同点がどの k ペア間で壊れるか（census 内）。
  【→ K2416 で決着: interleave 族
  の完全同点は 5,449 ペア（19.0%）
  のみで 23,233 ペア（81.0%）で周
  期 k が費用差を持ち、winner mask
   は 56 通り・same-sign 84.8%・
  k-span 0/1 集中——周期 k の選択
  は「k 小側 vs 大側」の二項構造】
  (c) 実 df-pn 探索局面での (dm2,d2,wk) 表の再フィット
  （mount 必須・K2413(c) と統合）。(d) closed 残差
  45,917 の per-pair 選択の実装価値——coordinator が
  ペア毎に 13 変種を試す場合の費用対効果のシミュレー
  ション（census 内で測定可能）。
  【→ K2416 で部分回答: greedy 実
  装順チェーンで 2 変種 {tsmxm, 
  tsmixc_pos_2} がメニュー価値の 
  90.5%（30,129/33,280）を捕獲・
  floor 鎖の最初の辺は pos_16 で表
  と実装優先順位が異なる・周辺価値
  は size 4 以降 1 変種あたり 
  ≤600 に急減】
