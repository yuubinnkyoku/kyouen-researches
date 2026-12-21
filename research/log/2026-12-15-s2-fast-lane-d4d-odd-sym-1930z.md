# 2026-12-15 s2 fast-lane: D4d族奇数mの全称構造 (D4D-ODD-SYM, K2423)

## 実行環境・制約

PC到達不可（scheduled task実行）・repo checkoutなし・push_filesで反映。
GitHub API経由で最新main・K2415 item・K2415 session log・D4D-ALLM kit log・
K2466 itemを確認してから作業。check.py/build.py未実行
（fast-lane慣例・開示）。

## 対象と経緯

K2415（D4D-ORTH・19:16Z出版）の次課題(a)(b): 奇数mの rel=26・頂点5型・
rho²=(3m²+1)/4m² は m∈{3..13} の有限census+閉形式予想で、全称証明がopen。
前セッション（〜19:30Z開始・コンパクションで継続）で(b,t)座標による手解析
を確立し、本セッションでkit（d4d_odd_sym.js）を完成・全チェックPASS・出版。

## K番号の衝突と再割り当て（重要・並走との協調・2回）

- 暫定番号 **K2417** で構築開始。push直前の最新main再取得で
  K2417（TSMI-TWOCV・19:33Z）・K2418（TSMI-TWOFOLD・19:42Z）・
  K2419（TSMI-K7MECH・19:51Z）が並走TSMIレーンに取得済みと判明。
- **K2422** に再採番して出版ブロックを実行したが、プログラム内の
  事前検証（直近10コミット走査）が **K2422 TSMI-MASKGEO** の取得を検出し
  push前に安全abort（検証が機能した実例）。
- コミットメッセージ走査で K2423〜K2425 未使用を確認し **K2423 に再採番**。
  kit docstring・log.kitも更新・再実行・MANIFEST再生成
  （出版前なので検証チェーンへの影響なし）。

## 並走D4D-ALLM/K2466との協調（重複回避）

作業中の19:40-19:55Zに並走レーンが diag-d4d-allm-1945z（census 28格子+
Theorem H/E/O）を出版し、後に **K2466** としてitem化。本kit出版前に
同kitのlog.jsonとK2466 itemを取得し関係を確認:

- K2466は Theorem O として rel 26・rho² を全称決定（K2415(a)決着・
  (b)のrho²部分）。**t3,t4,t5第二ノルム頂点の全称分類は明示的に残置**。
- 本kitは**(b,t)座標という独立の経路**でrel 26・rho²を再証明（相互検証）。
  K2466は2Λコセット16類config解析+max恒等式2レジーム、本kitはパターン
  列挙+区間実行可能性+双変数多項式恒等式。
- **本kitのS2がK2466の残置課題(b)を決着**（5型56点の全称頂点性・
  tight {6,6,4,4,4}・rank-4・secondary norm²恒等式）。
- **S5（頂点on-set {5:40,8:16}全称決定）は本kit固有の新全称定理**
  （K2466は「census-range pins, not universal claims」と明示・
  その次課題(a)への寄与）。
- D4D-ALLMのcensusは奇数m∈{3..19}で、**m∈{21,23,25}は固定幅算術の
  xm guard でSKIPPED**。本kitのBigInt Fracはm非依存に正確で、
  m∈{21,23,25}を新規census（閉形式と一致）。
- m∈{15,17,19}は両kitで数値一致（rho2・f-vector・rel数・頂点on-set）。
- achの規約差（K2466の[2,3,4,5,8] facet最近接点サイズ vs K2415規約
  {1,2,4,5,8} bisectorcount）はK2466自身が注記済みで矛盾なし。

## 確定成果（K2423 item として反映）

1. **(b,t)座標系（新道具）**: x ↦ (β,τ)（正規直交）で格子特徴づけ
   x∈D4d_m ⟺ β∈Z³, τ=j/m, j≡Σβ (mod 2) が**m非依存**（Z4d奇数mの
   χクラス・K2466のT座標coset不変量と対照的）。u=1/m²で全relevance
   制約が整数A+B·uの線形に。
2. **rel=26 全称（S1+S3）**: S1は26パターンの全称relevance
   （q(w)=K+u·j'(j'−c)のcase分析・臨界は(c=2,j'=1),(c=−2,j'=−1)のみ）。
   S3は逆包含（v relevant ⟹ v/2∈V⊆V₂₆ ⟹ |j|≤2,|b_i|≤1のgrid上で
   q_v(w)=A+Bu>0のu∈(0,1/9]区間実行可能性・feasible集合==26パターン）。
   K2466 Theorem Oの独立再証明。V=V₂₆も従属。
3. **56頂点5型の全称頂点性（S2・K2466(b)残置課題の決着）**:
   β=β₀+β₁u, τ=κhの5型（8+8+8+8+24）が全奇数mでVの頂点
   （tight {6,6,4,4,4}・rank-4・norm²恒等式）。
4. **rho²=3/4+1/(4m²) 全称（S4）**: 2レジーム上界
   （x≤½: g(p)=3p²−4p+2単調減少、x≥½: 双変数多項式恒等式
   F(x)=u(x−½)((3u+1)x−(5+3u)/2)≤0・x=½代入はu恒等的零多項式として
   機械検証）。等号はちょうど16 iso点。
5. **頂点on-set {5:40,8:16} 全称（S5・新全称定理）**: tie方程式
   A'+uB''=0（A'∈Z≥0, B''∈Z）。A'≥2不可（(j'−κ)²<9で|j'|≤4）・
   A'=0∧B''=0は恒等的tight・例外u₀=1/m²なし。iso頂点の8点目は非relevant
   同伴点 w*=(σ(1,1,1),σ'h)型。
6. **S6**: V₂₆のcollapsed 3制約形
   {|τ|≤h}∩{|β_i|+|τ|h≤(1+u)/2}∩{|β_i|+|β_j|≤1}。
7. **census拡張**: m∈{3..13}はK2415 pin全一致・m∈{15,17,19}はD4D-ALLM
   一致・**m∈{21,23,25}は新規**（いずれも閉形式と一致）。

## 開発中のバグ（checksで即検出・誤PASSなし）

- S4b: bpSet（Map.set=上書き）で定数項の2回目のsetが 3/4・3u/2 を破壊し
  多項式恒等式がFAIL → 部品をbpAddで合成して修正。
- S3: 最初の実装は制約エンコーディングが誤り（競合側と候補側の取り
  違え）でfeasible集合が26にならずFAIL → V₂₆経由のgrid bound+区間実行
  可能性で全面的に書き直し。
- BigInt混入でJSON.stringifyが落ちた点はreplacerで文字列化。
- S4bの自明なcheck2件（trueリテラル）は実装に置き換え
  （3u+1>0の端点評価・x=½代入の恒等的零多項式検証）。
- censusOne内のplaceholder行（`|| true`）は出版前に除去。

## 検証

- kit: research/experiments/diag-d4d-odd-sym-1930z-20261215/
  （scripts/d4d_odd_sym.js 56,032B・output/log.json 54,401B・
  run{1,2,3}.{log,err}・MANIFEST-sha256・README.md）
- **205 checks failures=0**・3回実行byte-identical
  （stdout sha256 82db4419…・log.json sha256 cf00c24c…）。
  stderrは環境由来のnode [UNDICI-EHPA]警告のみ（PIDはrunごとに異なる）。
- 純JS・依存なし・決定論的・BigInt Frac・float不使用・自己sha256。

## スコープ区別（item本文にも明記）

- 全称機械証明: rel=26（S1+S3）・rho²と16 iso点（S4）・56頂点5型の
  全称頂点性（S2・⊆方向）・頂点on-set {5:40,8:16}（S5）・V₂₆ collapsed形
  （S6・テスト点）。
- 有限census: m∈{3..25}奇数12値。
- per-mのみ: f-vector・cells・ach witnesses・face-center hist・直交既約性・
  頂点集合の完全性（==方向）。**ach全決定はopen（K2415(c)残置）**。
- 11×11空盤はUNKNOWN不変・verdicts不消費。

## 次課題（K2423 item に記載）

(a) 奇数m ach 全決定（K2415(c)継承・S5の同伴点構造が寄与する見込み）
(b) 頂点集合の完全性（==方向）の全称化
(c) f-vector・Delaunay胞の全称化（K2466(a)と共同）
(d) 直交既約性の一般奇数m拡張
(e) (b,t)座標の偶数m側・D4dH変種への適用

## 11×11への接続

本成果は格子幾何の一般化（d=4・D4d族）の基礎データ。11×11巨大探索への
直接適用は長期レーン。空盤はUNKNOWN不変。