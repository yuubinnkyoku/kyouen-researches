# 2026-12-02 w52: 順序対安定化群の構造同定（K1525）＋ K1520/K1521 K番号衝突の解消

## セッション前半: K番号衝突の解消（統合作業）

main を確認したところ id 衝突が 2 件存在した:
- **id: K1520** ×2: K1520-ghost-theorem-and-linear-blindness（941f65e4 先発）と K1520-polar-pair-identity-and-arithmetic-blindness（51091f6c 後発）
- **id: K1521** ×2: K1521-pair-stabilizer-orders（fe8b0ebd・w50 先発）と K1521-moment-hierarchy-degenerates（9a5ef900 後発）

AGENTS.md「K番号」規約（後発を移す）に従い:
- K1520-polar-pair → **K1523** に再採番（K1520-ghost は維持）
- K1521-moment-hierarchy → **K1524** に再採番（K1521-pair-stabilizer-orders は維持）

参照更新: K1524 内 relations/scope の K1520→K1523、K1519 本文の K1520（2箇所）→K1523、
docs/FINITE_RING_STATUS.md「極性対の恒等式（K1520）」→K1523。
統合log `2026-12-02-k1520-k1521-collision-renumber-fastlane.md` を出版。
commit: `97eb08e1`（更新一式）+ 削除 2 件（`66553503`/`78a37fc7` 相当）。
fetch-back で新ファイル 2 件の id 修正と旧ファイル 2 件の消滅を確認。
並走 n11 レーン（`53610d68` 50th host second log）と衝突なし。

## セッション後半: K1525（w52）

K1522 の次候補 (a)(b) に着手。全称証明＋q=2..13 の G0 全要素列挙検証で**順序対安定化群の明示族と構造**を確定:

- P1 ≅ B⁻（l_[a,0,c,a⁻¹]、q≥3 非可換）
- P2 ≅ F_q^* × F_q^+（可換、Z(G0) とトーラスの直積）
- P3 ≅ (F_q,+)³（**可換** — K は Heisenberg 非可換なのに l と κ を混ぜた別の可換 q³-群）
- P4 ≅ F_q^+（h(c) = l_[1,0,−c,1]κ(c,0,−c) のグラフ型）
- P5 = P6nc = U⁻ = {l_[1,0,c,1]}（**同一部分群**）
- P6coll = L ≅ SL(2,q)（κ 部分自明、L 射影像は SL(2,q) 全体・t 非依存）
- 補題Z: Z(G0) = {κ(0,0,x3)}（位数 q、共役 (c0,c2)·(M⁻¹)ᵀ の解析で全称証明）
- 系: P2 無秩序 ≅ N(T)×F_q^+（Weyl 反転、s² = l_{−I}、q=3..9 別検証 PASS）、標数2 P6coll 無秩序 ≅ SL(2,q)×C₂

各 key の導出は w51 と同じ基本式の成分比較（全標数）。
q=2 の初期出力の「P1 abelian=no」は強制ラベルの誤り（位数 2 で可換）と判明し、
q=2 は実測に切り替えて全出力を再生成（全 ALL PASS 確認済み）。

## 検証

- w52.js: FAM（族が代表ペアを順序付き射影固定・期待位数一致）/ CLO（積の閉性、l·κ 一意分解 decode で照合）/ EXH（G0 全列挙で順序対安定化群と**集合一致**・無秩序位数 = |S|×swap倍率）/ STRUCT（可換性・P5≡P6nc・Z 中心性/極大性 q≤5）。
  q=2..13 全 ALL PASS（q=13 は 4,798,248 要素・49.0s、Node v22.23.5 upgraded sandbox）。
- w52-p2unord.js: sT_a s⁻¹ = T_{a⁻¹}・sZs⁻¹ = Z・s² = l_{−I} を q ∈ {3,4,5,7,8,9} で PASS。

## lesson

1. run_typescript（軽量sandbox）の計算は 2 秒制限があり、本格検証には `upgrade_execution_environment` 後の Node 実行が必須（w50/w51 と同じ。今回は最初に軽量側で q=2..5 を通し、行列の行/列入れ替えバグ〔w51 lesson ①の再発〕を検出してから upgraded 側で全 q を走らせた）。
2. l・κ の 4×4 行列は「列 = 基底の像」。行優先で書くとき w51 と同じ転置バグが起こる。decode（再エンコード全成分照合）が検出した。
3. K番号は push 直前だけでなく、他レーンの item 出版（30-file cap で commit message からは見えない）を search_code "id: Kn" で掃出す必要がある。今回は "id: K1520" が 4 ファイルに現れて衝突が確定した。
4. 過去レーンの commit message（9a5ef900 の「K1521 モーメント階層」等）は旧仮番号のまま残る。歴史 log は書き換えず、統合log で新旧対応表を残す方針。

## 次候補

- (a) P3 無秩序拡大（2q³）の swap 元の S_P3 への共役作用の明示。
- (b) P5 = P6nc が同一部分群になる幾何的理由（e1 を固定する 2 つの B-軌道代表の関係）。
- (c) K1516-w49 の SL(2,q) 生成修正の更なる帰結・keycensus q=29,31 拡張。
- (d) r 人対戦・d 次元版への安定化群構造の一般化。

標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class は全時点UNKNOWN・verdict不消費・本項はk-chain測定なし（新規WIN/LOSS行なし）・WIN行裁定はchain owner待ち。
