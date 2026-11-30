# 完了: K1444 — hyperovalチャート4点部分集合の決定方向数スペクトル（高速レーン）

日付: 2026-11-30 / 宣言: ac5a8fe52c41f3e4707b1d51506c30768d9966a7 / kit: db5d0aadffd1c78d89ca95d32f86ae0f32b2e7da

## 出版した成果

- **定理 A [PROVEN・全称]**: tangent chart で 4 点部分集合の決定方向数
  u ∈ {3,6}。3 つの matching 方程式は K1443 補題 T1 (dir=Φ(u_x+u_y) 単射)
  のもとで char 2 ですべて「u 値総和 = 0」と同値。
- **定理 B [PROVEN・全称]**: conic-secant chart で u ∈ {3,5,6}、
  **u=4 は構造的に不在**。K1443 方向公式 D1–D4 による 4 ケース
  ((i) 4f: 積→Frobenius 矛盾、(ii) INF+3f: A_a=1 矛盾、
  (iii) N+3f: E1∧E2 の積=E3、(iv) INF+N+2f: E2∧E3→A_s³=1→E1 自動)
  すべて「どの 2 つも残りか矛盾」。u=3 ⟺ 平行四辺形 (K1443 定理 S)。
- **定理 C [PROVEN・全称]**: max_u(4) = q+1 − min u(S):
  tangent 全 h で q−2、secant h 偶数で q−2、
  **secant h 奇数 q≥8 で q−4**（u=5 の A 値構成 {α,β,γ,αβ/γ} +
  counting (γ の不良値 ≤3 < q−4) で存在証明。K1443 完了ログの有限実測
  (q=8,32) を全称定理に昇格）。external h 奇数 q−2 は K1442 から PROVEN。
- **補題 L [PROVEN・全称]**: external chart の方向ラベルのスカラー簡約:
  λ(P(s),P(t))=(st+c)/(s+t+1)、λ(P(s),N)=s²+c、λ(P(s),INF)=s、
  λ(INF,N)=∞（全ペア PG 幾何照合 q≤256）。
- **観察 D [EXHAUSTIVE + CONJECTURE]**: external chart でも u=4 が
  一切現れない（全 chart q≤16、先頭 3 chart で q=32, 64 を完全列挙）。
  全称証明は未提出: 退化 polar B=xz'+zx' (radical=⟨N⟩) による証明の試みが
  失敗した経緯（char 2 で inscribed quadrangle の対角三角形 self-polar 性の
  不成立の具体例、N 含有集合への退化 quadrangle 極限論法の破綻）を
  PROOF.md に開示。external h 偶数 max_u(4)=q−4 は q≤64 で EXHAUSTIVE、
  全称は CONJECTURE。K1441 の external q=64:60 セルと整合。
- **機械パターン [FINITE]**: secant h 奇数の u=5 witness が
  q∈{8,32,128,512,2048} すべてで {P(2),P(3),P(4),P(5)}、
  external h 偶数の witness が先頭 chart で {P(0),P(1),P(2),P(3)}。
  象徴的説明は未提出（データとして記録）。

## 検証プロトコル（publish-then-execute）

- kit: research/experiments/ag2q-uspectrum-4subsets-20261130/（8 ファイル）。
- probe: 決定的・12 checks ALL true・2 走 byte 同一
  (out/probe_k1444.json sha256 86aaada3…)。
- 独立 verifier: 桁ごと多項式環 GF・行簡約交点計算・別 brute
  (正規形 q≤32、全 external chart q≤16)・witness 独立再検証・
  probe 出力 cell-by-cell 突合。ALL_OK・2 走 byte 同一
  (out/verify_k1444.json sha256 4eb2bd53…)。
- fresh_run.sh: クリーン再実行で全ハッシュ同一・FRESH-RUN OK（約 2 分）。
- 宣言の事前登録表（定理 A/B/C・補題 L・観察 D のステータスと機械範囲）
  と実測の偏差ゼロ。

## 開発バグ開示

- (a) 最初の #held 構造予想では secant の N 含有ケースを {0,3} と
  予想したが、probe 1 走目で held=1 の N+3f 集合が現れ、
  {0,1,3}（u=5 を含む）に訂正した（PROOF.md の場合分けはこちらが正しく、
  手分析の記憶違い。宣言より前に修正済み）。
- (b) K1443 同様、GF 演算の log/exp テーブル経由に統一し、多項式簡約の
  手計算混入バグは verifier 側の桁ごと実装で排除。

## スコープの明示

- 観察 D は有限 (q≤64) + CONJECTURE。過大主張していない。
- u-ヒストグラム {5,6} 内訳の閉形式は未提出（データとして kit に記録、
  今後の課題）。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手・S2・全 closure class
  の verdict は全時点 UNKNOWN・本項で不消費。

## 次の候補（高速レーン）

- 観察 D の全称証明: 補題 L の λ-スカラー方程式系で
  「どの 2 つも残りか矛盾」を external 4 ケースで示す。
- u-ヒストグラム {5,6} の閉形式（tangent は零和計数で既に閉形式）。
- LS / monomial hyperoval への本項の拡張（K1441 LS q=16 の観察 8/14 との
  対比）。
