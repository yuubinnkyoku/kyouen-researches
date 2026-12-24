# 2026-12-24 高速レーン 0100z: 双璧ブリッジ (K3126) と予想 C クロージャー (K3127)

## 経緯

- 前セッション (2026-12-23 2350z) の K3109 クロージャーと同じ
  パターンで、K3052 予想 C 周辺の依存監査から着手した。
- 監査で判明したこと: K3067 Thm A(b)・K3079 (Thm A'/signcount/
  Theorem E) は「幾何学的双璧 (接線なし、定理 B 分類) ⟹
  代数的双璧 (Δ≡0、CC2)」というブリッジを暗黙に使うが、
  K3053 の CC2 は代数的定義からしか証明しておらず、逆方向は
  K3052 §9 に「verified only」と記録されたままだった。
  K3079 のチェーンでは Theorem E の τ が K3071 経由で幾何学的
  双璧の t 値である一方、CC2 は代数的双璧に適用される、という
  latent ギャップもあった。
- **解決**: ブリッジは K3077 Theorem S (分割文字の一様性
  σ(L) = χ(A²+BC)) + Theorem SZ (接線 0 ⟺ σ=−1) + K3052 Thm B
  の系として数行で証明できることに気づいた (誰も書き下ろして
  いなかった)。さらに K3079 (CL・Theorem E・Cor 1.1・Lemma R、
  すべて proved) を x レベルに読み下すと、**予想 C と強制残部の
  閉形式 y(t') = 1+σχ(t'−τ) が系として従う**ことも判明。
  K3052 §9 の open item 2 件 (逆方向・閉形式) と K3077 の限節
  (接線クラス数 ⟺ M-対型 は模型事実) が同時に閉じた。

## 独立検証 (B1-B4 + C1-C4)

- verify_twin_bridge_conjc.py を新規作成。collapse 機構
  (line_collapse.py・cl_explicit.py) を使わず、nmat・ラベルから
  直接、structure()・deck_analysis.py とも独立の実装。
- ブリッジ側: B1 (幾何学 ⟺ Δ≡0 ⟺ col-swap 3 条件一致)、
  B2 (per-line 一様 secant スプリット (1,1)/(2,0))、
  B3 (デッキ対合を正規化基底から再計算: ファイバー交換・
  ノルム比 ∈ GF(q)*・同軌道 ⟺ 平方・χ(比)=χ(A²+BC) 一様
  (Thm S)・不動点 = Cr²−2Ar−B=0 の根 (C=0 の ∞ 退化を含む)・
  その類 = 接線類対 (Thm SZ)・χ(A²+BC)=+1 ⟺ 非対称)、
  B4 (Lemma SWAP)。
- 予想 C 側: C1 (各 (双璧対, 拡散) で σ がちょうど 1 つ +
  Lemma R 符号予測 ±χ(2)(−1)^{(q+1)/2} と一致)、C2 (シグネチャ
  から構成した 2(q−1) 個の x が全点軌道の被覆条件を直接満たす・
  相異なる・シグネチャ復元)、C3 (全含/全除外の文字規則)、
  C4 (q≤19: 枝刈り DFS 全列挙との集合一致。q=23: 構成 44 =
  1717z 崩壊 census セル 44)。
- q∈{3,5,7,11,13,17,19,23} で ALL PASS (合計 ~30s、q=23 は 12s)。
- 実装バグ 2 件を修正してから全通過: (i) ι の不動点の二次式解
  の C⁻¹ 忘れ (解が接線点とずれていた。q=5 の debug 出力で
  発見)、(ii) C=0 (放物型退化なし・双曲型の ∞ 固定点) の扱い。
  B3 の接線点一致はこの修正後、全 q で完全一致。

## 教訓・備考

- 2350z の教訓「新規予想の出版前に既存 proved 項目の alias 精査」
  が再び効いた。今回は「証明攻撃」ではなく「既存定理チェーンの
  依存監査」で 2 つの open item が閉じた。
- 依存監査の見つけ方: proved item の relations (depends_on) を
  逆向きに辿り、「使っている定義・判定が証明側と同じ側か」を
  機械的に照合する。CC2 (代数) と Theorem E (幾何) の定義ずれは
  K3079 の本文を読むだけでは見えにくく、relations の
  depends_on K3067 (CC2) と depends_on K3071 (t 値) の
  2 系統を突き合わせて初めて顕在化した。
- エピステミックな位置づけを明記した: 本成果は新規の全称定理の
  「発見」ではなく、published proved 定理の系の書き下ろし
  (見落としクロージャー)。機械検証は独立実装の交差検証であって
  証明の代替ではない。
- 依存スクリプト 3 本は 2350z キットの MANIFEST と sha256 一致
  (byte-exact) を確認してから同梱した (2100z キット保全 lesson
  の予防適用)。

## 出版

- K3126 新設: research/knowledge/items/K3126-oddq-twin-delta-bridge.md
- K3127 新設: research/knowledge/items/K3127-oddq-conjc-closure.md
- K3052 更新: 予想 C → proved、§9 open item 2 件の閉鎖を記載、
  relations に K3126/K3127 を追加、artifacts に 0100z キットを追加。
- K3077 更新: scope・限界節・relations に K3126 での直接証明格上げ
  を記載。
- キット: research/experiments/oddq-twin-bridge-0100z-20261224/
  (README、notes/twin-bridge.md、notes/conjc-closure.md、
  scripts/verify_twin_bridge_conjc.py + 依存 3 本、
  outputs/verify_twin_bridge_conjc.{json,log}、MANIFEST-sha256)。
- claim: research/claims/2026-12-24-0100z-oddq-twin-bridge-conjc.md。

## 次回候補

- δ_{P,j} (軌道半ビット) の閉形式 (K3077 残課題): 予想 C の
  閉形式が x レベルで確定したので、z レベル (点側) の半ビットに
  同種の「既存定理の系」がないか監査する価値がある。
- K3127 の閉形式を点側 m=(q+1)/2 witness (K1732) の明示構成に
  変換する script 化 (低コスト・需要確認中)。
- K3079 残課題の点側半分 (C'/z-kill) への多項式法転移は
  引き続き高難度 (本セッションでは不接触)。
