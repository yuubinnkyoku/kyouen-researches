# 2026-11-30 K1456: 六角形の五角形点は 6-arc (定理W)・C(S)∩H=S (定理I)・補題Pair

高速レーン。着手時 HEAD `2519e1ce`。K番号は出版直前に再確認 (下記)。
check.py/build.py は沙箱で PyYAML 導入不可のため未実行 (K1455 と同じ開示)。

## 経緯 — K1455 並走重複と再構成

本セッションは着手時 HEAD `2519e1ce` から「D6 逆方向 (退化 ⟹ conic 上)」
を主目標に開始し、補題Pair (σ₁=σ₃=0 不可能) 経由で全称証明 (TheoremC6)、
定理I、定理W (五角形点六角形の 6-arc)、W の conic 非内接の観察まで到達。
実験中に同じ HEAD から走った hourly 並走実行が **K1455** (定理D6c:
conic ⟺ D6 退化 ⟺ 2 点一致、補題N4 pencil nucleus 単射性による全称証明)
を先行出版していたため、TheoremC6 は重複と判定。本 item は W/I/Pair を
主成果とする **K1456** に再構成し、C6 は実験 PROOF.md §3 に「K1455
定理D6c の H 内独立別証明」として記録した (主張の新規性なし)。
出版直前に search_code で `K1456` を再確認 (log 1 件のみ・item なし)。

## 発見と証明 (PROVEN・全称 q=2^h)

**補題Pair**: 相異なる a,b,c,d で σ₁=σ₃=0 は不可能。
σ₁=0 → a+b=c+d=:s、σ₃=s(ab+cd)。s=0 は a=b、ab=cd は根対一致で矛盾。

**定理I**: H 内 5-subset、N∈S → C(S)∩H=S。C(S)≠C₀ (N∉C₀)、
2 conic の交点 ≤4、S の 4 C₀ 点+N で確定。S⊆C₀ → C(S)=C₀。
K1454 レジューム (a) を閉鎖。

**定理W (主成果)**: 非退化 6-subset S⊂H の 6 pentagon 共有点は 6-arc。
K1454 系H 閉形式を記号展開し、すべての 3 点組の det/cross 成分が
「相異なるパラメータ差の積」の GF(2) 多項式恒等式になる:
- par5+N: W1 det[w_a,w_b,w_c]=(a+b)(a+c)(b+c)(d+e)³、
  W2 det[w_a,w_b,N]=(a+b)(c+d)(c+e)(d+e)、
  W3 cross(w_a,w_b)_Y=(a+b)(c+d)(c+e)(d+e)
- mixed: M1 det[u_a,u_b,u_c]=(a+b)(a+c)(b+c)、M2 det[u_a,u_b,v4]=(a+b)(c+d)³、
  M3 det[u_a,u_b,N]=(a+b)(c+d)、M4 det[u_a,v4,N]=(b+c)(b+d)(c+d)、
  M5 cross(u_a,u_b)_X=(a+b)、M6 cross(u_a,v4)_Y=(b+c)(b+d)(c+d)
恒等式は GF(2) 多項式として厳密 → 全 GF(2^h) で成立。右辺は非零 →
6 点相異なる・3 点共線なし。K1455 系2 を「相異なる」→「6-arc」に強化、
K1455 残務 を閉鎖。

**系 (δ の塔)**: 非退化六角形 → 6-arc (K1454 定理P 再適用可能)、
退化 (S⊆C₀) → 一点 N で停止。K1455 D6c と合わせ塔の意味論が確定。

**観察 (EXHAUSTIVE)**: W は conic 上に乗らない (q=8/16 全件・
q=32 par5+N 201,376 全件。mixed q=32 は未全件)。W が conic 上なら
次段は K1455 D6c で退化するため、「塔は最初の 6-arc でも停止しない」
予想の根拠。全称主張はしない。

## 検証

- probe_k1456.py 37 checks PASS: S1-S9 記号恒等式 (GF(2) 正確多変数
  多項式演算)、N1 hyperoval、N2 補題Pair q=16/32/64 全件 (1,820/
  35,960/635,376)、N3 分類 q=8/16 全列挙 (210/18,564・deg=C(q+1,6)
  一致)・q=32 N含有 237,336 全件非退化・C₀のみ 1,107,568=C(33,6)、
  N4 定理I q=8/16 全 5-subset・q=32 閉形式全件 (35,960+4,960)、
  N5 定理W q=8/16 直接機構全件・q=32 閉形式全件 (201,376+35,960)、
  N6 恒等式数値 q=32/64 各 3,000 標本×2、N7 conic 非内接観察。
- verify_k1456.py 34 checks ALL_OK (完全独立実装: log/exp 表 GF・
  原始元探索・第2既約多項式 (h=3: x³+x²+1、h=4: x⁴+x³+1、h=5: x⁵+x³+1、
  h=6: x⁶+x³+1)・nucleus は C₀ の 2 接線の交点として復元+接線の
  単接触確認・分類は閉形式のみ・両 modulus で全 counts 一致)。
- 2 走 byte 同一: probe out sha256
  `c8b7b3757223e010e3fe81c9fca72fbfbf899256233934487910e7fd000557ad` /
  verify out sha256
  `e7fb3310b1fb50bef335d09dfcbb43d43e828ebb8ec278c1c936f5e900dfa5e4`。

## 開発バグ (PROOF.md §7 開示)

1. C₀ の conic 係数順序の誤記 (0,1,0,0,1,0 に修正) で N4 の C₀ 比較と
   N6 の M 部が誤 FAIL。
2. 恒等式 M3 の初稿 (a+b)²(c+d) は誤り、数値デバッグ (24==24) で
   正しくは (a+b)(c+d) と特定し記号証明と一致。
3. 表示変数名の誤読で誤った H 式を立て、q=32/64 で偽 witness 5,996/
   116,195 件を一時「発見」したが式の再導出で解消。
4. verifier の log/exp 表 refill ループで x を進め忘れ exp 表が定数 1
   になる自明にしか見えないバグ (接線交点チェックが FAIL したことで
   発覚)。加えて第2既約多項式のビット幅/キーずれ 2 件。
5. 環境リセット 2 回で作業 tree 全喪失。全ファイル再構築・再実行で
   出力 hash が完全一致 (決定性の独立確認になった)。

## 出版

experiment dir `research/experiments/ag2q-hexagon-pentagon-6arc-20261130/`
(kit 4 + out 4) + K1456 item + K1454 item 更新 (系D6 alias/scope に
K1456 への言及・relation 追加) + 本 log。1 commit。

## 残務 (次の候補)

- (a) mixed q=32 の W conic 非内接全件確認 (35,960 件・軽い)。
- (b) 一般 6-arc (H 外) の pentagon 非共線の全称証明 (K1455 残務)。
- (c) W の conic 非内接の全称証明 → δ 塔の非停止定理。
- (d) LS/monomial hyperoval (K1453) 内 6-subset への適用。
- 次の K 番号: **K1457** (着手時に search_code で `id: K1457` の実在を必ず確認)。

標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
