# 宣言: ag2q PG(2,8) hyperoval全数census + NC_6^hyp(8) 閉形式 K1433 (2026-11-29)

- HEAD pin: `2a99c0bd` (publish時点の最新main)。K番号K1433は仮番号 (main上のK1432まで確認済み・K1433は未使用)。
- 主題: K1432 completion resume (b)「q=8 hyperoval型6-cap 1,919,232の閉形式」に直接着手。実験dir = `research/experiments/ag2q-pg28-hyperoval-census-nc6hyp-closed-form-20261129/`。
- publish-then-execute: 本宣言後に fresh_run.sh で全成果を再生成し、kit・完了log・K1433 item を出版する。

## 事前登録 (宣言時点で確定させる値・全て dev 実行で確認済み、下記開示のとおり)

1. **PG(2,8) hyperoval全数census [EXHAUSTIVE]**: H = 32,704 (10-arc DFS・増加順・決定的)。#conics q²(q−1)(q²+q+1) = 64·7·73 = 32,704 と一致。
2. **全hyperoval正則 [EXHAUSTIVE]**: PG(2,8)の全hyperovalは正則 (conic ∪ nucleus)。conic+nucleus構成の集合がcensusと集合一致 (32,704/32,704)。hyperoval↔conic全単射。
3. **単一軌道**: PGL(3,8) (位数 16,482,816) 作用で hyperoval は単一軌道 (size 32,704)・安定化群位数 504 = |PGL(2,8)| (conic上の作用として同型)。
4. **conic類型別 (機械確定)**: 類似点数 k=9: 12,544 / k=8: 4,032 / k=7: 16,128 (K1429 char-free N_0/N_1/N_2 = q³(q−1)²/2, q²(q²−1), q³(q²−1)/2 と一致)。**nucleusはk=9,7でアフィン、k=8 (ℓ∞接線型) でのみ無限遠** (補題L1: char 2でNの直線はすべて接線 ⟹ N∈ℓ∞ ⟺ ℓ∞が接線、の機械全数確認)。
5. **主定理 (閉形式)**: **NC_6^hyp(8) = N_0·C(9,5) + N_2·C(7,5) = 12,544·126 + 16,128·21 = 1,919,232** = K1421/K1429出版値 (hyperoval型非conic 6-cap) と零逸脱。nucleus型6点集合 {nucleus + conicアフィン5点} は一意 (s_nuc 1,919,232個・重複ゼロ・conic型と非交)。
6. **包含一意性 [EXHAUSTIVE]**: census全hyperovalのアフィン6点部分集合 3,198,720 = 1,279,488 (conic型) + 1,919,232 (nucleus型)、多重度最大1 (全て一意)。
7. **AG(2,8) 6-cap census再導出 [EXHAUSTIVE]**: 総数 4,158,336 = conic型 1,279,488 + hyperoval(nucleus)型 1,919,232 + 完全 959,616 + 中間層 0 (K1429 t=6三分岐の中間層ゼロをhyperoval側から再確認)。完全6-capはすべてPG完全 (u=0・complete_but_pg_ext=0)。
8. **完全アフィンhyperoval 12,544** = K1421/K1424の完全サイズ10 cap数と一致。
9. **q=4対照 [EXHAUSTIVE]**: PG(2,4) hyperoval 168 (古典値)・conic 1,008・表現多重度6 (各hyperovalは6通りの (conic,nucleus) 表現を持つ)・完全アフィンhyperoval 48 = #AG6(4) で全てPG完全。**表現一意性はq=8で初めて成立** (q=4では多重度6) の対比を記録。
10. **一般偶数q式 (条件つき)**: NC_6^hyp(q) = q³(q−1)²/2·C(q+1,5) + q³(q²−1)/2·C(q−1,5)。「全hyperoval正則 + hyperoval内conic一意 + 6点包含一意」の条件の下で導出。q=8で全条件を機械検証。q≥16は不正則hyperovalが存在するため式は適用外 (過大主張しない)。

## 開示

- **dev実行の先行**: census DFS・分類パイプラインは宣言前に実行済み (上記1〜9はdev実行の確定値であり予測ではない)。宣言後に fresh_run.sh が出版byteから全出力を再生成し、byte再現性とexpected sha pinで検証する。
- **devバグ2件 (修正済み)**: (a) 点正規化 normId が z≠0 の点を「最初の非零係数=1」で正規化しアフィン代表 (x,y,1) と不一致 (z=1正規化に修正・nucleus座標が化けて検出)、(b) census読み込みで `int buf[10]` に `fread(buf,1,10,...)` を使いbyte読み込みを破壊 (census集合が32,704→13,815に潰れて検出・unsigned charに修正)。fail-close: 修正前に主張は一つも確定していない。
- **検証体制**: 主実装 C++ (zig 0.13.0・tarball sha d45312e6) + 独立検証器 pure Python (frozenset直線・別GF表・census 10-arc再検査・conic+nucleus構成の集合一致・辞書・AG6 DFS全数再導出 23秒) + q=4対照census (純Python)。2実装で全数値一致。
- **11×11接続**: AG(2,11) は奇数qでhyperovalは存在しない (全capは円錐側K1422/K1423/K1432の範囲)。本成果は有限幾何bookkeepingのみ・標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点UNKNOWN・verdict不消費。

## 実行計画

1. kit出版 (`src/` 5 file・`out/`・`PROOF.md`・`README.md`・`MANIFEST.json`・`fresh_run.sh`・`expected_sha256.txt`)。
2. fresh_run 実行 → 全出力sha照合 (byte-identical確認)。
3. 完了log + K1433 item (`research/knowledge/items/K1433-pg28-hyperoval-census-nc6hyp-closed-form.md`) 出版。relations: closes K1432 completion resume (b)・depends_on K1429/K1430/K1421・verifies K1429 (q=8中間層ゼロ)・K1424 (完全6-cap 959,616)。
