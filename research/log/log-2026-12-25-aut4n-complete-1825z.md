# 2026-12-25 1825z fastlane: aut4n-complete — Aut(E_4×E_n) の完全決定（K3273・K3256/K3258/K3260 の open 解決）

## レーン選定

前セッション群は emxen dim25 heavy（1725z 並走・K3269 残 3 ケース +
A78-LEM を OPEN claim 中）と n11 battery・円整数論（1705z の
slack-symmetry-ext・K3270-K3272 出版済み）に集中。emxen 系では
K3256 の主 open「Aut(E_4×E_6) の完全同定」（G_6 = 4,423,680 は下界
のみ・上界に重量 12 クラス 96 語の構造解析か決定集合完了法が必要と
されていた）と K3258 AUT-M4 予想（m ≥ 7 上界）が未着手のまま残って
おり、両者は同一の数学的機構（E_4 = RM(1,2) のアフィン leak）で
閉じられる見込みが高かったため、(4,n) 族の Aut 完全決定を課題として
選定。1725z 並走の claim（emxen-dim25-heavy）とは無衝突。

## 実行内容

1. **機構の発見**: K3256 の G-EMBED 下界（Σg = 0 の (A,g,τ) 群）の
   所属条件 Σg = 0 が n の偶奇性依存であることに着目し、上界側を
   「最小類の脊柱 → Aut ↠ S_n → 核 = 列毎置換 → アフィン解析」
   の 3 段階で構成。
2. **脊柱の偶奇二分**: n 偶 ≥ 6 は (1_4,1_n) 核で dim = n+1・
   最小類 = 重量 8 列ペア語 C(n,2) 個（一意）・share-graph J(n,2) の
   サイズ n−1 クリーク = n 個の star（EKR）で Aut ↠ S_n。
   n 奇 ≥ 3 は核が消え dim = n+2・最小類 = 重量 4 単列語 n 個
   （台非交）で直接 Aut ↠ S_n。どちらも核 = 列毎置換。
3. **核のアフィン解析**: 列毎 φ_j ∈ S_4 = AGL(2,2) について語像の
   homogeneous 部の列間一致から共通線形部 A（線形形は点を分離）・
   定数部の偶奇性から Σt = 0 ⟺ n 偶（n 偶は語非依存条件・n 奇は
   語毎の c' で常に達成可能）。下界 G-EMBED と一致で
   **Aut = G_n（偶）/ H_n（奇）が確定**。
4. **COR-NO4N**: full 4n-cycle があれば τ は n-cycle・返り写像 ρ_j は
   アフィン 4-cycle で線形部位数 2 を要求するが、n 偶では A^n は
   位数 2 を取れない（ord A ∈ {1,2,3} の偶数冪）⟹ 矛盾。
   全偶数 n ≥ 6 で cyclic 不可能（G-NO24 の full Aut 拡張）。
   奇数側は A^n = A が位数 2 を取れ、CRT-cyclic（K3225）と整合。
5. **検証器**: 単一ファイル（stdlib のみ・約10.7秒・決定的・
   別 cwd 再実行で log byte-identical・JSON は meta.elapsed_sec 以外
   byte-identical）が 10 checks ALL PASS。核を n ∈ {3,5,6,7,8} で
   完全列挙（偶数側は全 common-A タプルで valid ⟺ Σs = 0 を両方向
   完全・奇数側は全タプル valid を完全）・pairwise compatibility
   576 対完全（必要性を機械完結）・脊柱クリーク完全・no-4n-cycle
   を n=6,8 で完全（共役削減）・K3256/K3258/K3221 回帰込み。

## 判定

- **K3256 主 open 解決**: |Aut(E_4×E_6)| = 4,423,680 = |G_6|
  （下界 = 上界・差 0）。n ≥ 8 側も差 0（|Aut(E_4×E_8)| = |G_8|）。
  「アフィン性が Aut 超過の必要条件か」に (4,·) 族で YES。
- **K3258 AUT-M4 予想解決**: 転置双対で |Aut(E_m×E_4)| =
  24·4^{m−1}·m!（m 奇 ≥ 3 全称・m=3,5 は DFS 値と一致）。
- **K3260 open#1 解決**: leak 家族 ratio = 偶 0（#full = 0）・
  奇 n=3,5 は 1（単一類）。奇 n ≥ 7 は open のまま。
- **COR-NO4N**: 全偶数 n ≥ 6 で cyclic 不可能（gcd>1 予想の
  (4, 偶 n ≥ 6) 無限族への全称寄与・K3263 CYC-OBS と独立ルートで
  n=6 再確認）。
- 新規確定値: |Aut(E_4×E_7)| = 495,452,160・n ∈ {3,5,7,8} の
  dim・ヒストグラム・最小類（偶奇二分: n+1/n+2・重量 8 列ペア/
  重量 4 単列）。

## 出版

- キット: `research/experiments/aut4n-complete-1825z-20261225/`
  （README・scripts/verify_aut4n_complete.py・outputs 2・MANIFEST-sha256）
- K 項目: K3273（新規・定理パッケージ）+ K3256（open_questions・
  relation 更新）+ K3258（AUT-M4 解決を反映）+ K3260（open#1 の
  部分解決を反映）
- claim: claim-2026-12-25-1825z-aut4n-complete を CLOSE

## エピステミック状態

THM-AUT4N-ODD/EVEN・COR-NO4N は全称証明（初等・紙）。機械は
n ∈ {3,5,6,7,8} の有限アンカー（核完全列挙・compatibility 576 対
完全・no-4n-cycle n=6,8 完全）。n ≥ 9 は紙証明のみで個別機械確認
なし（過大主張せず）。奇 n ≥ 7 の単一類・両側偶 m,n ≥ 6 非正方
（(6,8) 型）の Aut 分類は open。11×11 空盤は UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施（repo checkout なし・
慣例開示）。

## 次課題（高速レーン）

1. **奇 n ≥ 7 の単一類検査**: H_n での EQUAL-CHAR (i) R 上推移・
   (ii) μ 全射の直接検査（n=7 は |Aut| = 495,452,160 で全要素収集
   は重いが R の軌道は乗数冪で抑えられる見込み）。
2. **両側偶 m,n ≥ 6 非正方（(6,8) 型）の Aut**: 両側アフィンでない
   ため本機構は直接適用不可。最小類の signature 解析から
   S_m×S_n 上界を立てられるか（K3258 の TIE-SIG 流の拡張）。
3. **n=4 例外の完全決定**: E_4×E_4 は K3254/K3255 領域だが
   (4,4) の Aut が G_4 = 9216 を超えるかは未確定（AGL(4,2) 内で
   目立たない）。
4. **重量 16 クラス（n=8 の 454 語）の構造**: 11×11 探索の枝刈りに
   効く構造補題の有無（長期レーンへの接続）。
