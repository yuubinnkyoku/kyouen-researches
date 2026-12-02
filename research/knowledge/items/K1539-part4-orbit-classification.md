---
id: K1539
title: "part4 4点集合（単一 p0 通過直線上・np0=0/1）の G0 軌道の完全分類定理: 高さ集合の AGL(1,q) 軌道への完全帰着、完全不変量 κ（正準アフィン形）、安定化群 |Stab| = q²·|Stab_AGL|、軌道数の Burnside 閉形式 N₄(q)・N₅(q)（N₅ は K1531 F5 アンハーモニック類と同一）、w64 の part4 解析ノート（平方スケーリング説）の訂正"
kind: proposition
status: proved
topics: [geometry, group-theory, verification]
aliases: [w67, part4-orbit-classification, single-direction-quadruples, agl1q-reduction]
relations:
  - {type: extends, target: K1536, note: "H 内 4 点センサスの単一方向族（part4・p0+part3）の残余構造を完全解決。q=8 の F₂-部分空間型特別軌道 {0,1,2,3}（stab 256）は Stab_Γ = q²·4 として説明され、generic（stab 64）は q²·1。w64 README の『直線上作用は平方スケーリングのみ（位数 q(q−1)/2）』という解析ノートは誤りで、誘導作用は AGL(1,q) 全体（位数 q(q−1)）。w64 の実測値自体は全 AGL 公式と整合。"}
  - {type: depends_on, target: K1537, note: "形状補題（[[A,0],[a,1]]・A ∈ SL(2,q)）・A-block 全射と kernel 明示語（(A,a) による Γ の全単射パラメトライズ）・P¹ 推移性を引用。part22 に続き 4 点族の2番目の全称分類。"}
  - {type: related, target: K1538, note: "K1538（並走出版）が p0 避け直線上の 4 点（part1111 の PSL(2,q) 帰着）を分類。本項は相補的な p0 通過直線上の族で、単一方向族は AGL(1,q)（直線の点安定化）に、p0 避け直線族は PSL(2,q)（直線全体の推移群）に帰着するという対比が確定。"}
  - {type: extended_by, target: K1540, note: "N_k(q) の Burnside 閉形式を任意の k に拡張し、単一方向族 Λ_k・Λ_k⁺ の軌道数を全 k で確定。"
  - {type: extends, target: K1531, note: "F5（p0 を含まない3点版）のアンハーモニック類分類と N₅(q) = ((q−2)+3[奇]+2n₃)/6 を、『6 通りのアフィン正規化の第3点値がちょうどアンハーモニック軌道をなす』初等論法で再導出し、p0 を含む4点版に拡張。"}
artifacts:
  - {path: research/experiments/w67-part4-orbit-classification-20261202/proof.md, role: proof, note: "全称証明: 補題A（方向安定化群の直線上誘導作用 = AGL(1,q)・kernel q²・(α,t) あたりちょうど q² 元）、補題B（直線間の任意アフィン同型の実現）、分類定理（Γ-軌道 ⟺ 高さ集合の AGL 軌道）、系（|Stab_Γ| = q²·|Stab_AGL|）、補題C（正準アフィン形 κ = 完全不変量）、Burnside による N₄/N₅ の完全場合分け（α ≠ 1 のサイクル構造: fp+3-サイクル/2×2-サイクル/4-サイクル、平行移動の標数 2 の場合）、特別軌道の構造観察。"}
  - {path: research/experiments/w67-part4-orbit-classification-20261202/README.md, role: manifest, note: "主張と根拠の区別・数値表（Γ 側 q≤27・AGL 側 q≤41）・再現方法・慣例的開示・並走との番号衝突回避の教訓。"}
  - {path: research/experiments/w67-part4-orbit-classification-20261202/w67.js, role: verifier, note: "両族の全数 BFS 軌道分解（q∈{2,3,4,5,7,8,9,11,13,16,25,27}）: 軌道数=閉形式・κ purity/injectivity・方向バランス・|軌道|·q²·stabAGL=q³(q²−1)・独立 AGL ミニセンサス一致が全 PASS。mini モード（AGL 側のみ）で q∈{19,23,29,31,32,37,41}（+q=49 k=3）まで拡張。"}
  - {path: research/experiments/w67-part4-orbit-classification-20261202/outputs/w67_out_q8.txt, role: output, note: "q=8: np0=0 で F₂-平面型特別軌道 {0,1,2,3}（stabAGL 4・Stab_Γ 256）+ generic（64）。w64 実測と定量的に一致。"}
  - {path: research/experiments/w67-part4-orbit-classification-20261202/outputs/w67_out_q16.txt, role: output, note: "q=16: F₂-平面型 3 軌道（stabAGL 4,4,12・12 は部分体 F₄ 型）・N₄=10。"}
  - {path: research/experiments/w67-part4-orbit-classification-20261202/outputs/w67_out_q25.txt, role: output, note: "最大 Γ 側ケース: N₄=25・N₅=5・328,900+59,800 集合。"}
  - {path: research/experiments/w67-part4-orbit-classification-20261202/outputs/w67_out_q27.txt, role: output, note: "w65 を超える q=27 まで Γ 側全数で検証（N₄=28・N₅=5）。"}
---

## 命題・範囲

任意の素数冪 q に対し、H = p0^⊥ 内の

- **Λ4**（part4・np0=0）: 同一方向 d 上の相異なる 4 点（p0 を含まない）、
- **Λ3⁺**（np0=1）: {p0} ∪ 同一方向上の相異なる 3 点

の G0 誘導像 Γ（位数 q³(q²−1)）による軌道を完全分類する:

1. **帰着**: S の軌道は高さ集合 h(S) ⊂ F_q の
   AGL(1,q) = {x ↦ αx + t} 軌道のみで決まる（方向は軌道パラメータではなく、
   各軌道は q+1 方向に AGL 類サイズずつ均等分布）。
2. **完全不変量**: 正準アフィン形
   κ(T) = lex-min{sorted(α(T−p)) : p ∈ T, α ∈ F_q^×}。
3. **安定化群**: |Stab_Γ(S)| = q²·|Stab_AGL(h(S))|。
4. **軌道数**（Burnside・全称）:
   - N₄(q) = [C(q,4) + q·C((q−1)/2,2)·[q奇] + 2q(q−1)/3·[3|q−1]
     + q(q−1)/2·[4|q−1] + (q−1)C(q/2,2)·[q偶]] / (q(q−1))
     （値: 4:1, 5:1, 7:2, 8:2, 9:3, 11:4, 13:7, 16:10, 19:14, 23:20,
     25:25, 27:28, 29:33, 31:38, 32:40, 37:55, 41:67）。
   - N₅(q) = ((q−2)+3[q奇]+2n₃)/6 = K1531 F5 のアンハーモニック類数
     （n₃ = ρ²−ρ+1 の相異なる根の個数）。

## 現在の根拠と限界

- 証明は proof.md に全称記述（補題A/B/C・定理・系・N₄/N₅ の場合分け）。
  引用は K1537 の形状補題・A-block 全射・kernel 明示語と初等的 Burnside
  計算のみ。
- Γ 側全数センサスは q ∈ {2,3,4,5,7,8,9,11,13,16,25,27} で全チェック PASS
  （軌道数・purity・injectivity・方向バランス・安定化群関係式・独立
  AGL ミニセンサスとの一致）。q=32 は生成元簡約の実行時間制限で未カバー
  （AGL 側 mini で N₄(32)=40 は確認済み）。
- AGL 側（定理により Γ 側個数と同一）は q ∈ {19,23,29,31,32,37,41}
  （+q=49 の k=3）で閉形式と全数一致。
- q=49 の k=4 は実行時間制限で未完了（明示的な未カバー範囲）。

## w64 実測との整合

- q=8 part4 特別軌道 {0,1,2,3}: stab 256 = q²·4、generic 64 = q²·1。
- q=9 part4 3 軌道 = N₄(9)。
- q=4 の唯一の 4-部分集合は F₄ 自身（stabAGL = q(q−1) = 12）、
  q=5 は F₅∖{x₀} 型（stabAGL = q−1 = 4）で、q ≤ 5 の退化ケースも
  閉形式と censused 値が一致。
