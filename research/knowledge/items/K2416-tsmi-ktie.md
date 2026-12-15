---
id: K2416
title: "K2414次課題(a)(b)決着・(d)部分回答 TSMI-KTIE: interleave族の完全同点は5,449ペア（19.0%）のみで23,233ペア（81.0%）で周期kが費用差を持ちwinner maskは56通り（same-sign 84.8%・top (pos_1,pos_2) 3,155・k-spanは0/1に集中）・tsmxm両極化の幾何対照はtsmxm唯一勝者13,664ペアが95.9% closed・margin mean 2.41に対しinterleave唯一勝者2,134ペアはd2大（65.4）・wk小（1.22）の遠距離、tsmxm唯一敗者3,086ペアはd2小（8.46）・wk大（5.16）の近距離広バンド・greedy実装順チェーンは2変種{tsmxm,tsmixc_pos_2}でメニュー価値の90.5%を捕獲（floor鎖の最初の辺はpos_16で表と実装優先順位が異なる）"
kind: computation
status: computed
topics: [n11, walk-order, coordinator, menu, tie-anatomy, interleave-period, polarization, greedy-chain, implementation-order, measurement, certificates]
aliases: [TSMI-KTIE, KTIE, INTERLEAVE-TIE-STRUCTURE, POLARIZATION-CONTRAST, GREEDY-CHAIN]
relations:
  - {type: extends, target: K2414, note: "次課題(a)(b)決着・(d)部分回答: tsmxm両極化の幾何対照・interleave周期kの同点破壊構造・greedy変種実装順チェーン"}
  - {type: extends, target: K2413, note: "xc13 per-pair recordのinterleave族内側の構造を初めて分離測定（att13では族全体しか見えなかった）"}
  - {type: extends, target: K2411, note: "closed残差の回収ルートの実装側定量——greedyチェーンで2変種表の捕獲率を測定"}
artifacts:
  - {path: research/experiments/n11-tsmi-ktie-1915z-20261215/scripts/xc_ktie.py, role: measurement, note: "出版K2414 kit（xc_exc.py・sha256 be719ba9…）verbatim + part V（V1 interleave族同点構造・V2 tsmxm両極化対照・V3 greedy変種実装順チェーン）・決定論的・stdlibのみ・float不使用"}
  - {path: research/experiments/n11-tsmi-ktie-1915z-20261215/output/xcktie-log.json, role: log, note: "XCKTIE_OK checks=5,282,852 failures=0・part_o〜part_u（K2414全pin再現）+part_v・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-tsmi-ktie-1915z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# interleave-period tie structure + polarization contrast + greedy chains (TSMI-KTIE)

K2414 次課題 (a)・(b) の決着と (d) の部分回答。
出版 K2414 kit（xc_exc.py）を verbatim 再利用し、part T/U
の per-pair record（13 xcert コスト + 特徴量）から part V
を組んだ。(c) は mount 必須のため本レーンでは実施不可。

## 設計

1. **V1**: 12 tsmixc 変種（interleave 族）内の同点構造。
   per-pair の interleave 族最小値を達成する変種数
   (att12i) のヒストグラム（全体・tt 別）・非完全同点
   ペアの canonical winner mask ヒストグラム・same
   sign vs cross sign・k-grid span（勝者 k の max−min）。
2. **V2**: tsmxm_merged 両極化の 3 人口（tsmxm 唯一勝者
   13,664 / interleave 唯一勝者 2,134 / tsmxm 唯一敗者
   3,086）の tt 別・7 特徴平均（厳密有理数）・margin/gap
   ヒストグラム。
3. **V3**: greedy 変種実装順チェーン。(dm2,d2,wk) メ
   ニュー上と per-pair floor 上で、best single から周辺
   価値最大の変種を 1 つずつ追加する 13 ステップ。単調
   性と端点（490,182 / 440,234 / 523,462）を機械検証。

## 命題

1. **interleave 族の完全同点は 5,449 ペア（19.0%）のみ
   ——23,233 ペア（81.0%）で周期 k が費用差を持つ
   （computed・K2414(b) の決着）**: att12i ヒストグラ
   ム: 12→5,449・2→7,175・1→6,484・4→3,187・3→2,075・
   6→1,718・5→1,258・9→547・8→339・10→249・11→139・
   7→62。tt 別の完全同点率は certified 40.9%（2,020/
   4,944）・exhausted 54.3%（401/739）に対し closed は
   13.2%（3,028/22,999）だけ——
   残差の 8 割が集中する closed で族内の順位が最も分
   裂している。K2414 の「12 interleave 変種はほぼ常
   に互いに同点」は 13 変種 att の観測であり、族内で
   は 81% のペアで k の選択が費用差を持つ。
2. **winner mask はわずか 56 通りで same-sign 84.8%
   （19,695）に構造化（computed）**: top mask は
   (pos_1,pos_2) 3,155・(neg_1,neg_2) 2,682・(neg_1) 単
   独で 2,663・(pos_1) 単独で 2,096・(neg_1,neg_2,
   pos_1,pos_2) 1,639・pos 全部 1,025・(pos_4..32) 894・
   (pos_2..32) 871・(neg_4..32) 629・neg 全部 460。
   k-span は 1（7,476 ペア）と 0（6,810）に集中し、
   勝者 k は単一の連続区間をなす mask が支配的。周期
   k の費用差は「どの k が良いか」ではなく「k の小さ
   い側（1,2）が良いか大きい側（16,32）が良いか」の
   二項構造。
3. **tsmxm 両極化の幾何対照（computed・K2414(a) の
   決着）**: tsmxm 唯一勝者 13,664 ペアは 95.9%
   closed・margin は小さい（mean 2.41・mode 2・max
   22）。interleave 唯一勝者 2,134 ペアは 98.7% closed
   で **d2 が大（mean 65.4 vs tsmxm 勝者 48.6）・wk
   が小（1.22 vs 1.87）**——遠距離ペアで interleave
   が merged に勝つ。tsmxm 唯一敗者 3,086 ペアは
   65.4% certified で **d2 が小（mean 8.46）・wk が大
   （5.16 vs 1.87）**——近距離・広バンドペアで merged
   順序が厳密に劣る。margin/gap: inter 勝者 mean 5.30
   （max 63）・tsmxm 敗者 gap mean 8.93（79.3% が 1）。
   bk も対照的（inter 勝者 4.42 vs tsmxm 敗者 0.75）。
   両極化の駆動力は (d2, wk) 平面上の位置: merged 順
   序は近距離・広バンドで損をし、遠距離・狭バンドで
   確実に勝つ。
4. **greedy チェーン: 2 変種でメニュー価値の 90.5% を
   捕獲（computed・K2414(d) の部分回答）**: (dm2,d2,
   wk) メニュー鎖: tsmxm 523,462 → +tsmixc_pos_2
   493,333（−30,129）→ +pos_4 491,926 → +neg_1
   491,279 → … → 490,182。{tsmxm, tsmixc_pos_2} の
   2 変種表で全 13 変種メニューとの差 33,280 のうち
   30,129 を回収。floor 鎖: tsmxm 523,462 →
   +tsmixc_pos_16 464,068（−59,394）→ +neg_32
   449,854 → … → 440,234。floor の最初の辺は pos_16
   （メニューの pos_2 と異なる——表の汎化と per-pair
   最適で実装優先順位が変わる）。以降の周辺価値は急
   速に減衰（メニュー鎖は size 4 以降 1 変種あたり
   ≤600）。coordinator が 13 変種を実装する場合の費用
   対効果は最初の 2〜3 変種に集中する。

## 検証層

- K2414 kit の全 pin を同 run で再現（part O〜U・
  XCEXC_OK 相当の全 check）+ K2414 出版値の hard pin:
  att12 唯一敗者 tsmxm 3,086・att1 唯一勝者 tsmxm
  13,664・att1 15,798・(dm2,d2,wk) メニュー 490,182・
  floor 440,234・tsmxm 単一 523,462。
- part V 固有: V1 総数 28,682・sign 分割整合（23,233 =
  19,695 + 3,538）・V2 3 人口の n/margin/tt 総数 pin
  （2,134 = 15,798 − 13,664 も pin）・V3 チェーン単調
  性・端点 == 出版値・single/all13 メニュー・floor の
  再計算 pin。
- XCKTIE_OK checks=5,282,852 failures=0・3 回
  byte-identical（run log sha256 fa0db36a…・JSON
  sha256 085e34a6…・stderr 空・~32s/run）。

## grade・意義・開示

- grade: 命題 1〜4 は computed 完全測定（229 合成局
  面・開示済み固定 seed LCG・K2370〜K2414 と同一
  census）。表・チェーンは census fit で普遍定数では
  ない。全規則・チェーンは sound な walk 順序の費用
  選択で soundness に影響しない。
- 意義: (i) K2414(b) の決着——att13 観測の「interleave
  同点」は族内では 81% が偽で、周期 k の選択は意味を
  持つ。ただし winner mask は 56 通り・same-sign 84.8%
  ・k-span 0/1 集中と強く構造化されており、k の小さ
  い側 vs 大きい側の二項選択に帰着する。(ii) K2414(a)
  の決着——tsmxm 両極化の駆動力は (d2, wk) 幾何であ
  り、per-pair 選択の見込みはこの平面の位置で特徴づ
  けられる。(iii) K2414(d) への部分回答——実装順の
  周辺価値は最初の 2 変種に 90.5% が集中し、per-pair
  試行の価値は 3 変種目以降急減する。deployable な次
  の実装単位は {tsmxm_merged, tsmixc_pos_2} 2 変種表。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消
  費・check.py/build.py 未実行（repo checkout なし・慣
  例開示）・mount は scheduled task のため到達不可。
  K 番号は push 直前スキャンで確認した未使用番号
  （kit docstring の番号は暫定・検証チェーン保持のため
  run 後不変）。本 kit は暫定 K2415 で構築したが、push
  直前スキャンで K2415 が並走の高速レーン（D4D-ORTH・
  19:16Z 出版・コミット 8852a5d6）に取得されていたた
  め K2416 へ再採番した（K2412 と同じ手順）。
- 次課題: (a) winner mask 56 通りの幾何学的特徴付け
  ——mask と (dm2,d2,wk,g) の関係・same-sign/cross-
  sign の分離条件（census 内で測定可能）。【→ K2422 で決着: mask 幾何は
   (d2, wk) 平面の単調構造——単一小 k mask は遠距離
   狭バンド（(neg_1) 単独 2,663 ペア d2 57.11・wk
   1.49・(pos_1) 単独 2,096 ペア d2 61.17・wk 1.45）・
   大 k 複数 mask は近距離広バンド（pos 全部 1,025
   ペア d2 20.54・wk 2.71・(pos_2..32) 871 ペア d2
   20.99・wk 2.51）。cross-sign（符号混合 3,538 ペア）
   は近距離広バンドに集中（d2 30.88 vs same-sign
   19,695 ペア 51.09・wk 2.83 vs 1.74・med d2=40・
   med wk=2 の quadrant で lo_d2_hi_wk 54.1% vs
   same 22.8%・same の 51.3% は hi_d2_lo_wk）。
   K2416 V2 の tsmxm 両極化と同一の (d2, wk) 平面
   で interleave 族内の符号混合も特徴付けられる】
  【→ K2424 で補完: cross-sign 3,538
   ペアは特徴からの閾値 rule では分離不能
   （best 1D dp2≥2 で誤分類 3,230・best 2D
   d2≥8∧wk≤3 で 3,249・bk/cnt/d2 はゼロ
   改善）=deployable な same/cross 事前判定
   は census 内特徴からは存在しない（within-
   key 矩形 rule も per-group 表に敗北）】
  (b) 2 変種表
  {tsmxm, tsmixc_pos_2} の CV 測定——K2414 U1 枠組
  みで (dm2,d2,wk) 2 変種表の OOS 転移（census 内）。
  【→ K2417 で決着: 2 変種表 CV
   502,455 で OOS 利得の 89.0%
   （21,007/23,615）を回収し
   deployable。OOS 下では変種
   追加が過適合で 4 変種表 CV
   499,734 と出版順序 5 変種
   prefix CV 499,111 が 13 変種
   表 CV 499,847 を上回り OOS
   最良は 5 変種 prefix。per-
   fold train-greedy は fold 4
   で neg_32 を誤選択して劣化
   し実装順序は全 census から
   事前固定が正しい】
  (c) 実 df-pn 探索局面での (dm2,d2,wk) 表の再フィッ
  ト（mount 必須・K2413(c)/K2414(c) と統合）。(d)
  closed 残差 45,917 の per-pair 試行シミュレーショ
  ン——3 変種表 {tsmxm, pos_2, pos_16} 等での回収曲
  線（census 内で測定可能・K2414(d) の残り）。
  【→ K2424 で決着: closed (dm2,d2) 残差
   45,917 は pair 順で 90% が 5,257
   ペア・cell 順で 94.1% が 200 cells
   に集中（h>0 は 8,509 ペア・max 60）
   するが、train fold から対象 cell は
   特定不可（OOS top-200 saving 13,032
   vs oracle 45,515・K=5 で 203 vs
   7,578）=per-pair 試行の価値は
   hindsight 専攻。表側は wk 3-key 化
   で残差 41,571・m2 表 closed 残差
   14,766】
