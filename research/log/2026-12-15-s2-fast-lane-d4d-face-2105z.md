# 2026-12-15 s2 fast-lane: D4d族奇数mの面構造の全称決定 (D4D-FACE, K2469)

## 実行環境・制約

PC到達不可（scheduled task実行）・repo checkoutなし・push_filesで反映。
GitHub API経由で最新main・AGENTS.md・K2423 item・K2466 item・
K2415 item・D4D-ODD-SYM kit README・session logを確認してから作業。
check.py/build.py未実行（fast-lane慣例・開示）。

## K番号の再採番（並走との協調）

暫定番号 **K2468** で構築。push直前の最新main再取得で、並走レーンが
**K2468（ダイヤモンド: Q = C^H/im t のアーベル群複体計算・21時台前半）**
を出版済みと判明。**K2469 に再採番**（item・session log・README表題を
更新）。kit docstringの暫定番号表記は「renumbered in-flight」固定で
検証チェーンに影響なし（log.jsonのkitフィールドはkit名でK番号を含まない）。

## 対象と経緯

K2423（D4D-ODD-SYM・前セッション出版）の次課題:
(a) ach全決定・(b) 頂点集合の完全性(==方向)の全称化・
(c) f-vector (56,144,114,26) とDelaunay胞 {40単体+16交叉多面体} の全称化
（いずれもper-m census m∈{3..25}のみで全称がopen）。K2466(D4D-ALLM)
次課題(a)「奇数mの f・ach・胞型の全称決定」と同一課題群。
前セッション（コンパクションで継続）でkit d4d_face.js の骨格と
pin抽出（K2415出版pin m=3..13 via K2423 PINS_ALL・K2423 census
m=15..25）を完了済み。本セッションでsweep制約の線形化バグを修正し、
全チェックPASS・出版。

## 中心的観察（2つ）

1. **u-アフィン化**: 未知数を(β, w := u·j)にすると26制約のviolationは
   uについてアフィン（g₂≡0）。前セッション実装はjを未知数にした
   二次式（g₀+ug₁+u²g₂）だったためsweep分類が全面破綻
   （inf_ident=0・bounded=7440=dead）。線形化で
   det·2·v(u)=g₀+u·g₁・実行可能性はsdet(g₀m²+g₁)≤0（m²線形）に
   書き直し、分類が完結（bounded 7,208のmmax≤1・∞-feasible 232は
   全て56閉形式に恒等）。
2. **tie補題**: A=b·β₀−|b|²/2∈½Z≤0・grid全体でB≤2（maxB=2）。
   A<0ならm²=B/|A|≤4<9で例外mなし。面重心はA^c∈(1/(2k))Zまで下がる
   ため例外列挙（m²=B/|A|が奇数平方）は厳密実行し0件。
   grid充足性は|p|≤2|c|≤2ρ（Cauchy-Schwarz・ρ²=3/4+u/4はK2423 S4）
   と|b|²∈Zでb∈{−1,0,1}³・|j'|≤4が従属。

## 確定成果（K2469 item として反映）

1. **頂点集合の完全性（==方向）全称（K2423(b)決着）**:
   C(26,4)=14,950部分系sweep。det=0 7,510・det≠0 7,440のうち
   ∞-feasible 232は全て56閉形式に恒等（identityMatch:
   P/det=β₀, Q/det=β₁c, P₃=0, Q₃/det=κ）・bounded 7,208はmmax≤1<3。
   chosen 4制約はCramer構成から恒等的tight（chosenTightBad=0）。
   falsification 0件・M*=1・m∈{3..25}で56閉形式被覆確認。
   K2423 S2（⊆）と合わせ**頂点集合==56点が全奇数m≥3で全称確定**
   （初の全称完全性証明）。
2. **tight/incidence構造のm独立性（U2）**: per-m tight集合==
   always-tight集合（全奇数m）⟹**面格子・f-vector (56,144,114,26)・
   Delaunay胞 {40単体+16交叉多面体} はm非依存（K2423(c)決着）**。
   胞構造は整数(b,j')座標で検証（5点組アフィン独立・8点組4対蹠対+rank4）。
3. **relint on-setスペクトラム{1,2,3,4,5,8}全称（U4・K2423(a)=K2415(c)
   決着）**: 全340面+内部の重心c_F∈relint(F)（標準事実）のon-set=
   always-tie集合・u非依存。**サイズは次元だけで決まる**:
   dim0 5(×40)/8(×16)・dim1 4(×144)・dim2 3(×114)・dim3 2(×26・
   on-set={0,w_F}でw_Fはfacetパターン)・内部1。m∈{3,25}で全340面の
   window on-setと集合単位で一致。
4. **face_center_onset_histの構造確定（新発見）**: K2423の
   affineHullCenterはGram特異（k≥dim+2）時に先頭頂点v₀へフォールバック。
   出版値 {1d:1:64,1d:4:80,2d:2:24,2d:5:54,2d:8:36,3d:5:14,3d:8:12} は
   真射影（辺144・三角形2-face 24）と頂点on-set（四角形2-face 90・
   全facet 26）の混合統計。本kitは出版値をpin再現+フォールバックなし
   真射影統計 {1d:1:64,1d:4:80,2d:2:24,2d:3:90,3d:2:26}（新規・
   12値で同一）を計算。3規約（重心relint・真射影・K2415混合）が同一kit
   内で確定し、K2466次課題(c)の規約差も説明（K2405/K2466の[2,3,4,5,8]
   は重心スペクトラムから1を除く集合・矛盾なし）。
5. **per-m census**: m∈{3..25}奇数12値。m∈{3..13}はK2415 pin・
   m∈{15..25}はK2423出版値と全項目一致（相互検証）。

## 開発中のバグ（checksで即検出・誤PASSなし）

- **sweep制約の二次式バグ（最重要）**: jを未知数にしたu²項（g₂）を
  残した実装で∞-feasible分類が全面破綻（inf_ident=0）。(β,w)未知数化で
  線形化し修正。
- **relm/PATTERNSインデックス不一致**: per-m tight行列をrelm（vcmp
  ソート済み）の添字でPATTERNS[w]の行と組み合わせていた（rank-4
  cross-checkが全m失敗）。pattern-indexed ambient（patAmb）基準に統一。
- **universal always-setからの原点抜け**: on-set定義は最近接点集合で
  原点を含むが、always-tie列挙で原点(b,j')=(0,0,0,0)をskipしていた
  （全頂点×全mでon-set比較が失敗）。原点を比較集合に追加し全PASS。
- yNeed境界計算の式が乱れていた（ceil(|h1|/|h0|)に整理）。

## 検証

- kit: research/experiments/diag-d4d-face-2105z-20261215/
  （scripts/d4d_face.js 49,530B・scripts/pins.json 7,000B・
  output/log.json 32,678B・run{1,2,3}.{log,err}・MANIFEST-sha256・
  README.md）
- **311 checks failures=0**・3回実行stdout byte-identical
  （sha256 5354eb8e…）・log.json決定論的（b6c85e18…・4回目実行で
  cmp検証）。stderrは環境由来node [UNDICI-EHPA]警告のみ（PIDはrunごとに
  異なる・内容は警告のみ）。
- 純JS・依存なし・決定論的・BigInt Frac・float不使用・自己sha256。

## スコープ区別（item本文にも明記）

- 全称機械証明: 頂点完全性（==）・tight/incidence m独立性・面格子・
  f-vector・Delaunay胞型・relintスペクトラム{1,2,3,4,5,8}と次元別サイズ。
- 有限census: m∈{3..25}奇数12値・真射影統計（12値同一・全称は次課題）。
- 11×11空盤はUNKNOWN不変・verdicts不消費。

## 次課題（K2469 item に記載）

(a) 真射影統計の全称化（射影足のrelint帰属とon-set一般m証明）・
(b) 偶数m側との面構造の統一記述・(c) 胞f-vectorの明示的組合せ証明の
kit内実装・(d) 11×11接続は長期レーン（不変）。
