# 2026-12-02 w75: k=6 素数幂センサス + S₃ 共役類会計（高速レーン）

着手時 main 直近は w74 (K1547, 2b87d587) + w72 third (4acbad6c) + n11 69th
(ea94a771)。K1548 は repo 全体で未使用を確認（code search total_count 0）。

## やったこと

1. **k=6 素数幂全数センサス**（w74.js、q ∈ {8,9,16,25,27,32,49} +
   素数 5..41 の独立再現 11 体、計 18 体）: Burnside 18/18、
   closure 検査、軌道サイズ総和 18/18、分裂補題 18/18。
   素数 11 体は K1546 出版値と型多重集合まで完全一致（w73_cross 11/11）、
   q=13/25/27 は K1541 出版値とも一致。
2. **char 2 全称補題（L1–L3、証明つき）**: 元の位数は奇数か 2、対合は
   unipotent で不動点 1、C₂ 型は 2+2+2、C₄/S₄/D₁₂ 不成立。
   q=8 は 6-homogeneous、q=16 は generic 軌道なし、q=32 の型目録も整合。
3. **subfield swallow の特定**: q=25 の S₅ 軌道 = F₅-subline 族で
   位数 6 元の 6-cycle と厳密一致（650×4 = 130×20）。q=49 の D₁₂ 軌道 =
   F₇-subline∖無順点対（350×28 = 9800、6-cycle 族と一致）。
   w73 の「6|q²−1 ⟺ D₁₂ 型 1 軌道」は素数幂では安定化群肥大化で修正要。
4. **S₃ 共役類会計（w75_s3classes.js、K1547 の一般化）**:
   total = Σ_c |class_c|·nExact(rep_c)/(|G|/6) で素数幂 7 体 + 素数 13 の
   S₃-regular 総数（1,0,2,3,4,5,6,0）を 8/8 再現。
   - q=25/49 は 2 共役類（τ split/nonsplit、σ は両類とも split）
   - q=13 は 2 類 = K1547 の 2 フレーバー（各 182、全吸収: D₁₂ + S₄×2）
   - 吸収の安定化群を特定: S₅ subline（q=25、stab 120）、S₄（q=9/13/49）、
     D₁₂（q=13/49）— K1547「Absorption (open)」の q ≤ 49 解決
   - char 3: σ unipotent、f₆ = 1 強制（T = q−3）
   - char 2: σ nonsplit + τ unipotent（T = q−2）
   - K1547 定理 A（nH = T/6）は類ごとに成立、定理 B（nOrb = nExact/2）は
     |N_G(H)| = 12（8 体検証）から類版として成立

## 出版

- research/experiments/w75-k6-primepower-census-20261202/
  （README.md, proof.md, w74.js, w74_cross.js, w74_table.js, w74_combine.js,
  w74_sixcycle.js, w75_s3classes.js, outputs/ 23 ファイル）
- research/knowledge/items/K1548-k6-primepower-census.md
- research/log/2026-12-02-w75-k6-primepower-census.md（本ファイル）

## 開示

- check.py / build.py は sandbox に repo 全体が無く未実行（慣例開示）。
- 11×11・closure class は全時点 UNKNOWN・verdict 不消費・k-chain 測定なし
  （長期レーンと独立）。
- 類ごとの nExact の一般閉形式（吸収の一般 q での予測）は open。

## fetch-back 検証（追記）

- 出版コミット: fa588456（初回、content+'\n' 補正つき）→ aeee4215
  （byte-exact 再出版）。両コミットの README blob SHA が同一（3f5f68d9）
  だったことから、push transport が末尾の改行を**すべて**取り除くことが
  確定（content+'\n' 補正は無効、w73 時の「末尾改行のみの差」と同一事象）。
- 全 32 ファイルを get_file_contents の blob SHA で照合:
  - 19 ファイル（末尾改行なし: JSON 出力類）byte 完全一致
  - 13 ファイル（改行終端: README/proof/コード/log/K item）は
    「末尾の単一改行のみ」の差（local から末尾改行を除いた内容の
    git blob SHA が remote と 13/13 一致で機械確認）
- 教訓: push_files で改行終端ファイルの完全 byte 一致は不可能。
  改行を付けないで出版するか、この既知差として記録する。