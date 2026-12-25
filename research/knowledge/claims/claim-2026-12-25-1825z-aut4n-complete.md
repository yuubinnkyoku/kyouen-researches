# claim 2026-12-25 1825z: aut4n-complete

- **status: CLOSED**
- session: 2026-12-25 1825z fastlane
- lane: emxen Aut（K3256 残 open「Aut(E_4×E_6) の完全同定」・K3258 open「AUT-M4 予想の m≥7 上界」・K3260 open#1「leak 家族の ratio」・1725z 並走は emxen dim25 heavy + A78-LEM を claim 済みで無衝突）

## claim

E_4×E_n（n ≥ 5）の自己同型群を完全決定する定理パッケージ AUT4N-COMPLETE を出版する:

1. **THM-AUT4N-ODD（全称・初等証明）**: n ≥ 5 奇なら
   Aut(E_4×E_n) = H_n = {(A,g,τ): A ∈ GL(2,2), g: Z_n→F₂², τ ∈ S_n}
   （Σg 制約なし・G-NEC の制約が n の偶奇性依存であることを定理化）。
   |Aut| = 6·4^n·n! = 24·4^{n−1}·n!。**K3258 AUT-M4 予想を解決**
   （m=3 は K3258 機械値 2304 と一致・m ≥ 5 奇は本証明）。
2. **THM-AUT4N-EVEN（全称・初等証明）**: n ≥ 6 偶なら
   Aut(E_4×E_n) = G_n（Σg = 0）そのもの・|Aut| = 6·4^{n−1}·n!。
   **|Aut(E_4×E_6)| = 4,423,680 = |G_6|（K3256 主 open 解決・
   下界との差 0）**。n ≥ 8 側の full Aut との差も 0
   （K3256 open「n ≥ 8 側の差の測定」に答え: 差 = 0）。
3. **COR-NO4N（全称）**: n ≥ 6 偶で Aut = G_n は full 4n-cycle を
   含まない（列射影 τ は n-cycle・返り写像 ρ_j の線形部 A^n は
   n 偶で GL(2,2) 上位数 2 を取れない ⟹ ρ_j は 4-cycle になり得ない）。
   ⟹ **E_4×E_n は全偶数 n ≥ 6 で cyclic 不可能**
   （K3256 G-NO24 の full Aut・全 n への拡張・gcd>1 予想の
   (4, 偶 n≥6) 無限族の全称寄与）。
4. **COR-RATIO（K3260 open#1 解決）**: leak 家族の ratio
   #full/(|Aut|/N): 偶 n ≥ 6 は #full = 0（ratio 0・R(Aut) = ∅）。
   奇 n ≥ 5 は cyclic（CRT・K3225）で n=3,5 は ratio 1
   （K3258 機械値 2304/192・737280/36864 と閉形式一致）。
5. 証明の柱: (i) 最小類 = 列ペア語（重量 8・一意）の star/EKR
   脊柱で Aut ↠ S_n（像は S_n・核は列毎置換）、
   (ii) 列毎置換のアフィン解析（E_4 = RM(1,2): 語像の
   homogeneous 部の列間一致から共通線形部 A・定数部の
   偶奇性から Σg = 0 ⟺ n 偶）、(iii) G-EMBED による下界との一致。
6. 検証: 単一ファイル検証器（stdlib のみ・決定的）:
   n ∈ {5,6,7,8} の核を完全列挙（偶数側は全 common-A タプルに
   対し valid ⟺ Σs = 0 を両方向で完全・奇数側は全 common-A
   タプルが valid を完全）・pairwise compatibility 576 対完全
   （valid ⟹ 共通線形部の必要性を機械完結）・脊柱のクリーク
   列挙（max clique = star を n ∈ {5,6,7,8} で完全）・
   no-4n-cycle を n=6,8 で完全（共役削減）・K3256/K3258/K3221
   回帰（18432 G-NEC・6144+720+36864 G-EMBED・重量ヒストグラム・
   |Aut| 既知値）。

並走注意: 反映前に最新 main を取り直す。1725z の emxen-dim25-heavy
claim とは無衝突（dim25 掃引・A78-LEM には触れない）。11×11 空盤
UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なし
運用の慣例開示。

## 結果（CLOSE 時点）

- **出版完了（commit a3fe57a4・fetch-back照合 10/10 git blob SHA-1 一致）**:
  K3273-aut4n-complete（定理パッケージ）+ kit
  `research/experiments/aut4n-complete-1825z-20261225/`（README・
  verify_aut4n_complete.py・outputs 2・MANIFEST-sha256）+ K3256/K3258/K3260
  の最小差分更新 + log。
- **検証**: 10 checks ALL PASS・約10.7秒・stdlib のみ・決定的
  （別 cwd 再実行で log byte-identical・JSON は meta.elapsed_sec 以外
  byte-identical）。核の完全列挙 n ∈ {3,5,6,7,8}・pairwise
  compatibility 576 対完全・no-4n-cycle n=6,8 完全。
- **判定**: K3256 主 open（|Aut(E_4×E_6)| = 4,423,680 = |G_6|・
  下界 = 上界・n ≥ 8 側の差も 0）・K3258 AUT-M4（m 奇 ≥ 3 全称）・
  K3260 open#1（偶 0・奇 n=3,5 は 1）すべて解決。
  COR-NO4N で全偶数 n ≥ 6 で cyclic 不可能を確定。
  新規確定値: |Aut(E_4×E_7)| = 495,452,160・|Aut(E_4×E_8)| =
  3,963,617,280・n ∈ {3,5,7,8} の dim/ヒストグラム/最小類。
- **残 open（K3273 open_questions に記録）**: 奇 n ≥ 7 の単一類
  （EQUAL-CHAR (i)+(ii) の H_n での充足）・両側偶 m,n ≥ 6 非正方
  （(6,8) 型）の Aut 分類・n=4 正方。
