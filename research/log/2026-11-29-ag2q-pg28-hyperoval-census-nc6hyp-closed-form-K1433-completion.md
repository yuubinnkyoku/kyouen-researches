# 完了: ag2q PG(2,8) hyperoval全数census + NC_6^hyp(8) 閉形式 K1433 (2026-11-29)

- 宣言 `0a40ab98` (HEAD pin `2a99c0bd`・並走n11レーン `fd960838` とは主題・path非重複) → kit part1 `5007ca79` + part2 `9d1f0f8c` → 本完了log + K1433 item。実験dir = `research/experiments/ag2q-pg28-hyperoval-census-nc6hyp-closed-form-20261129/`。
- **fetch-back: 出版20 file 全て byte-exact** (18 file は GitHub API ref=main + TS内純JS SHA-256 で検証・`out/hyperovals.txt` 936,320B と MANIFEST.json は raw CDN commit-pin で sha一致・cmp byte-exact)。

## 主成果

1. **[EXHAUSTIVE] PG(2,8) の hyperoval はちょうど 32,704 個で全て正則** (conic ∪ nucleus・hyperoval↔conic 全単射)。10-arc DFS census (1.4s) と 2次形式37,449本からの conic+nucleus 構成 (32,704 個・全て10-arc) が集合一致。
2. **[EXHAUSTIVE] 単一 PGL(3,8) 軌道** (生成元BFS・orbit size 32,704 ⊆ census・安定化群 504 = |PGL(2,8)|・|PGL(3,8)| = 16,482,816)。
3. **[EXHAUSTIVE+組成] 閉形式 (K1432 completion resume (b) を閉鎖)**: **NC_6^hyp(8) = N₀·C(9,5) + N₂·C(7,5) = 12,544·126 + 16,128·21 = 1,919,232** = K1421/K1429 出版値と零逸脱。nucleus型6点集合 {nucleus + conicアフィン5点} は一意 (s_nuc 1,919,232 個・conic型と非交・hyperoval包含多重度全数1)。conic類型: k=9: 12,544 / k=8: 4,032 / k=7: 16,128 (K1429 char-free N_i と一致)。nucleus は k=9,7 でアフィン、k=8 (ℓ∞接線型) でのみ無限遠 (補題L1: char 2 で nucleus を通る直線はすべて接線・N∈ℓ∞ ⟺ ℓ∞ が接線、の全数機械確認)。
4. **[EXHAUSTIVE] AG(2,8) 6-cap partition 再導出**: 4,158,336 = conic型 1,279,488 + hyperoval(nucleus)型 1,919,232 + 完全 959,616 + **中間層 0** (K1429 t=6三分岐の中間層ゼロをhyperoval側から再確認)。完全6-cap はすべて PG 完全 (u=0・無限遠追加可能な完全6-capゼロ・K1424の959,616と一致)。完全アフィンhyperoval 12,544 = K1421/K1424 の完全サイズ10 cap 数。
5. **[EXHAUSTIVE] q=4 対照**: PG(2,4) hyperoval 168 (古典値)・conic 1,008・**表現多重度6** (各hyperovalは6通りの (conic,nucleus) 表現)・完全アフィンhyperoval 48 = #AG6(4) (すべてPG完全)。**一意性 (と項の和=集合数) は q=8 で初めて成立**。
6. **条件つき一般偶数q式**: NC_6^hyp(q) = q³(q−1)²/2·C(q+1,5) + q³(q²−1)/2·C(q−1,5)。「全hyperoval正則 + hyperoval内conic一意 + 包含一意」の条件下。q=8で全条件機械検証。**q≥16 は不正則hyperovalが存在するため適用外と明記** (過大主張回避)。

## 検証

- 主実装 C++ (zig 0.13.0 tarball `d45312e6`・census 1.4s・分類4.9s) + 独立検証 pure Python (`verify_indep.py` V1..V4: census 10-arc再検査・conic+nucleus構成集合一致・辞書・**AG6 DFS全数再導出23秒・8 chunk合算**) + q4対照census。2実装で全数値一致。
- 2連続 fresh run で決定的出力8 file が byte-identical (`expected_sha256.txt` pin・wall_s計時行は除外)。

## 開示

- devバグ2件 (宣言に記載済み・PROOF.md §8): normId の z≠0 正規化誤り・census読み込み `int buf` による fread 破壊。両方 fail-close で検出・修正前に主張確定なし。
- K番号: K1433 は仮番号 (宣言時点で main 上に K1433 無しを検索確認済み)。

## レジューム (着手前に必ず最新main再取得・hourly並走注意)

高速レーン次候補: (a) **q=16 の不正則hyperovalの機械census** (conic正則分の寄与は閉形式で予測可・不正則分の6-cap寄与が新規・列挙規模はPG(2,16) 271点でC++必須・長時間注意)。 (b) NC_7(q)/NC_t(q) 拡張 (t≤5はNC=0既知・t=q奇数はK1422定理5でNC_q(q)=0・K1432 item限界欄)。 (c) K1429 resume (a) 中間層ゼロの一般偶数q化 (本成果で「不完全非conic 6-cap ⊆ hyperoval」が q=8 全数・q=4 対照とともに確定・一般qは未証明)。 (d) K1431 resume (c) A5作用の幾何学的同定 (PG(2,9) icosahedral配置)。**標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点UNKNOWN・verdict不消費 (本成果も有限幾何bookkeepingのみ)。** 作業tree `/home/user/work/kfast29/` はenvリセットで消滅し得る (kitはmain出版byteから再構成可・fresh_run.sh 約2〜3分で全再生成・zig自動取得つき)。
