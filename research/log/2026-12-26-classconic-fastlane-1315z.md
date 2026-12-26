# 2026-12-26 classconic fastlane 1315z — CLASS-CONIC 定理・h≤99999 census・ray過剰の構造データ（K3468）

fastlane セッション（1315Z 開始）。前段: 1251z セッションが K3467
（WINDOW-EQV / Y3-CLOSED-ALLJ / CLASS-SIGN-SQ）を出版し、
残課題の筆頭が「ray 過剰の特徴付け」だった。本セッションはその直接攻撃。

## 発見の経緯

1. K3467 CLASS-SIGN-SQ によりクラス = {o ≡ +A1 (mod h²)} ∪
   {o ≡ −A1 (mod h²)}（2 ray）であることが証明済みだった。
   o と A1 の差が h² の倍数であることから、o = |A1 − 2ch²| と
   パラメータ化し、norm 等式 o² + (2hy)² = M に代入したところ
   c についての二次式が完全に崩れて
   **y² = y1² + cA1 − c²h²**（c について平方完成すると楕円）が出た。
   h 奇（h ≡ 3 mod 4 帯）が (o−εA1)/h² の偶性（m = 2c）に必須。
2. 標準 3 点が c = 0, 1, k に正確に落ちることを確認し、
   ray 境界 c* = A1/(2h²) が楕円の中心そのものであることに気づいた
   （+ray = 左半分、−ray = 右半分）。A2 > 0 と A3-NEG から
   1 < c* < k が常に成立。
3. この帰結として、クラスサイズが M の因数分解なしで計算できる
   （CONIC-ORACLE）。出版 Gaussian 法（repRoster + goodPairs、
   M の完全因数分解と 200000-combo 上限つき roster 列挙）と
   独立な実装になるため、検証に使える。
4. h ≤ 999 の 992 候補で conic 点集合 == 出版 Gaussian inClass 集合
   （セット不一致 0・標準点不一致 0・famBand≡rawBand 0・
   失敗リストが出版 survey999.json と完全一致）。
   h ≤ 9999 の 19011 候補・226 失敗も出版 ladder-census-9999.json と
   (h,F,t,b,ic) 全件一致。
5. census を h ≤ 99999 まで 10 倍拡張（6 チャンク・計約 8 分）。
   312176 候補・失敗 897・ic 分布 {4:883, 5:13, 6:1}。
   **inClass ≥ 7 不在**（最大 h=127 の 6）。
   万能 assert が全候補で成立（K3466/K3467 機械証拠の 10 倍拡張）。
6. 過剰点 912 個の構造解析:
   - ray 内訳 +392 / −520、c < 0 が 18 点。
   - **候補間共有仮説を反例 0 で完全否定**: 過剰点が同 h の他候補の
     標準要素（または o のみ）と一致する例は 912 点中 0。
   - 31 過剰点の直接 BigInt 検証（norm・奇奇・ray 合同・(E)）で bad 0。
7. ガウス因子パターン解析（h ≤ 9999 の 226 失敗・913 クラス点）:
   full 型は 452 = 2×226 でちょうど各候補の Z1/Z2。
   Z3 は全点 proper、過剰 235 点も全て proper。
   ここから **FULL-ONLY 命題**（full 型クラス点 = {Z1, Z2}、
   全称・自明に証明可）を抽出した。
8. richness 相関: 失敗候補は witness よりガウス分解が豊か
   （h ≤ 9999: R = ∏(e_p+1) 平均 819.6 vs 310.3）。
   相関であって判定条件ではない（witness の R_max 5760 > 失敗 4608）。

## バグ lesson（重要・README にも記載）

- conic-census.js の初回実装で `y1*y1` を Number で計算したところ、
  h ≥ 10003 チャンクで ic=0 が 5287 件発生。y1 > ~9.5×10⁷ で
  y1² > 2⁵³ が精度オーバーフロー。構造保証（inClass ≥ 3）との
  矛盾で即座に検出できたが、h ≤ 999 の検証は小さい y1 で偶然
  パスしていた点が危険。`BigInt(y1)*BigInt(y1)` に修正後に
  全チャンク再実行した。平方判定は常に BigInt で。

## 出版

- kit: research/experiments/conicclass-1315z-20261226/
  （scripts 8 本・outputs 11 本・README・MANIFEST-sha256）
- knowledge item: research/knowledge/items/K3468-classconic.md
  （K3466/K3467 の次の空き番号。push 直前に K3468/K3469 未使用を
  search_code で確認済み）
- CLASS-CONIC / RAY-CENTER / FULL-ONLY は全称・証明本文つき。
  census・共有否定・richness は有限観察として明確に区別。
- check.py/build.py は repo checkout なしのため未実施（慣例開示）。

## 未解決の引き継ぎ（次の fastlane）

1. ray 過剰の特徴付け: 楕円 (E) が c ∉ {0,1,k} に整数点を持つ条件。
   消去済み: 候補間共有（反例 0）、c 分布の clustering（なし）、
   ガウスパターンの full 型（FULL-ONLY で全称否定）。
   残る攻め方: (E) の格子点数の解析的評価（楕円の薄さ √M/h² と
   格子点密度）、richness を超えた除数論的特徴量。
2. inClass 有界性予想（K3468 で提起・未証明）: ic ≤ 6？
   h ≤ 99999 で ic ≥ 7 不在。失敗率の ~1/h 減衰と楕円の薄化が
   裏付けだが、全称には遠い。
3. c < 0 の過剰点 18 点の理論的位置づけ（o > A1 となるクラス要素）。
4. 11×11 長期レーンへの接続: 本成果は直接には独立だが、
   CLASS-CONIC で ladder 前段のクラスサイズ計算が因数分解なしで
   できるため、ladder サーベイの高速化に使える可能性。
