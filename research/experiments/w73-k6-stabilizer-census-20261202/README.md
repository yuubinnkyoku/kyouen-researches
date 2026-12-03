# w73: PGL(2,q) の P¹ 6点部分集合 安定化群センサス（q 素数 5..41）

w72/K1545（k=5 安定化群全称分類）の次候補「k=6 への拡張」の第一歩として、
k = 6 の全数軌道センサスと安定化群型目録を実施した。
K1541/K1542 で軌道数 N₆^PGL/N₆^PSL の閉形式は既知だが、
**軌道ごとの安定化群の型・フレーバー・PSL 分裂**は本実験が初のデータ。
proof.md に C5 / D₁₂ / S₄（八面体）/ C3→S3 lifting の全称証明と
フレーバー別分裂則の導出を収録。

## 実行方法

- `node w73.js` — 既定: q ∈ {5,7,11,13,17,19,23,29,31,37,41}（素数）の
  k=6 全数軌道分解（orbit BFS、1 軌道につき |G| 適用）。
  軌道ごとに size, stabOrder, 要素位数プロファイル, 集合内 fp / 大域 fp
  プロファイル, 安定化群軌道分割 (part), Stab ⊆ PSL, を記録。
  |PGL| = q(q²−1) 検査・6 重ループ総数検査・Burnside（各要素の
  サイクル構造から固定 6 集合数を数え上げ）との軌道数一致検査・
  軌道数×安定化群位数 = |G| 検査をすべての q で実行。
- `node w73.js 5,7,11,13,17,19,23,29,31 pslcheck` — PSL(2,q) 直接センサス
  （det の Legendre 判定で PSL 要素を抽出）と index-2 分裂補題の予測比較。
- `node w73.js 5 lawcheck` — フレーバー別分裂則（proof.md 定理5）の
  69 フレーバー群 一括機械照合。
- `node harmonic.js` — 八面体集合 O = {0,∞,±1,±α} の調和对判定の検証。

## 主結果（詳細は proof.md・outputs/）

型目録（安定化群の同型型・軌道分割・分裂）:

| 型 | part | 条件 | 軌道数の観測 | 分裂 |
|---|---|---|---|---|
| S₅ (=PGL(2,5)) | 6 | q = 5（P¹(F₅) 全体） | 1 | しない |
| D₁₂ (≅S₃×C₂) | 6 | 6\|q²−1 | ちょうど 1 | ⟺ q ≡ 1 (mod 12) |
| S₄ (八面体) | 6 | 4\|q−1, q≥13 | ちょうど 1 | ⟺ q ≡ 1 (mod 8) |
| S₃ (regular) | 6 | 3\|q²−1 | q=17:1, 19:2, 23:3, 29:3, 31:4, 37:4, 41:5 | フレーバー別 |
| C5 | 5+1 | 5\|q−1 | ちょうど 1 | 常に |
| V₄ | 4+2 | — | q 依存 | all-split フレーバー ⟺ q ≡ 1 (mod 4) |
| C2 | 2+2+2 | — | q 依存 | split fw ⟺ q≡1 (4), nonsplit fw ⟺ q≡3 (4) |
| T1 | 1⁶ | q ≥ 17 | q 依存 | 常に |

C3, C4, C6, C7, D₄, D₅, F₂₀, A₄, A₅ は q 素数 5..41 の全 6 集合に
出現しない。C₄/D₄ は定理3（八面体定理）で、C₃ は定理4（normalizer
lifting）で全称除外済み。

## 検証

1. **Burnside 独立一致**: 軌道 BFS の数え上げ = 各要素サイクル構造からの
   Burnside 和、全 q（11 体）。
2. **PSL 直接センサス**（q ≤ 31）: N_PSL^direct = N_PGL + #split-orbits
   （index-2 補題の実装予測）が 9/9 一致（outputs/psl_direct_check.txt）。
3. **w70 との外部照合**: w70 の要素ごと Burnside（pgl_el/psl_el/gsplit_cf）
   と N_PGL・N_PSL・nSplit が 11/11 完全一致（outputs/w70_cross.txt）。
   w69 出版値（q=13 k=6: PGL 5 → PSL 7）も一致。
4. **分裂則 lawcheck**: 69 フレーバー群すべてで予測 = 観測（FAIL 0）。
5. **調和判定**（harmonic.js）: 対 = 調和パートナーちょうど 2、非対 = 0、
   q ∈ {13,17,29,37,41} で不一致 0。

## 限界・未カバー

- q は素数のみ（GF(9)/GF(25)/GF(27)/偶素数 leg は未実施。
  GF(9) では char 3 で調和判定が崩れ八面体型 stab > 24 の可能性、
  GF(25) では subfield 型 P¹(F₅) 6 集合で stab = S₅ が現れるはず）。
- A₄/A₅/S₅(nonsplit 以外)/混合型の全称除外は未完了（w72 の
  Borel Sylow-2 路線の k=6 適用が w74 候補）。
- S₃-regular の軌道数閉形式は未解決。
- check.py / build.py は sandbox に repo 全体が無く未実行（慣例的開示）。
- 標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費・k-chain 測定なし。

## outputs

- `w73_census.json` — q 別の軌道数・分裂数・型別集計（機械読み取り用）
- `w73_census_table.txt` — 人間可読表（型[part] gf=大域fp SPLIT x軌道数）
- `psl_direct_check.txt` — PSL 直接センサスと index-2 予測の比較
- `w70_cross.txt` — w70 出力との外部照合
- `lawcheck.txt` — 分裂則 69 フレーバー照合結果
- `harmonic_criterion.txt` — 八面体調和判定の検証

## 関連

- K1545（k=5 分類）の k=6 拡張。k=5 に出た C₄/S₃(3+2)/D₅/F₂₀ は k=6 では
  消え、代わりに S₃ regular / D₁₂ / S₄（八面体）/ V₄(4+2) が現れる。
- K1541/K1542（軌道数閉形式）の per-orbit 解剖の出発データ。
