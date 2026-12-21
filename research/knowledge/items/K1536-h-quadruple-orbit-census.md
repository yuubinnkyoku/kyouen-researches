---
id: K1536
title: "H=p0^⊥ に含まれる順序なし4点集合の G0 像軌道の完全センサス（q∈{2,3,4,5,7,8,9}・非素体 GF(4)/GF(8)/GF(9) 含む）: 軌道数 5/10/22/20/43/70/67、purity 検証済みの軌道不変量 sieve（np0・方向分割・部分三点クラス多重集合・chiTT/chiT4）、像位数 q³(q²−1) の生成元 membership 全確認、part22 軌道数の予想（奇 (q−1)/2・偶 q−1）"
kind: proposition
status: computed
topics: [geometry, group-theory, verification]
aliases: [w64, h-quadruple-census, four-point-orbits]
relations:
  - {type: extends, target: K1531, note: "K1531（H 内三点の G0 軌道完全分類）のランク上げ。4 点集合の sieve key は部分三点の K1531 軌道クラス（F1c/F5a/F6χ・F6x/F2x/F3x/F4x）の多重集合で構成し、purity check により軌道不変量であることを機械検証。F6 の χ(D) は q≡1 mod 4 でない限り 4 点文脈ではラベルとして不変でない（purity が q=3,7 で検出）。"}
  - {type: related, target: K1530, note: "部分三点クラスの定義（定理B の高さ不変量 I、アンハーモニック類）をそのまま 4 点 sieve に再利用。"}
  - {type: related, target: K1527, note: "像位数 q³(q²−1) は補題 Z（kernel = Z(G0)）から従い、全 7 q で Schreier-Sims 位数と一致、全 transvection 生成元の membership sift で ALL IN。"}
  - {type: related, target: K1535, note: "三点系列の E2 完全分類に続き、四点の H 内側面（nExt=0）の有限 q での全構造を確定。H 外点を含む 4 点族は open。"}
  - {type: related, target: K1537, note: "本項の予想セクションの part22 軌道数予想（奇 (q−1)/2・偶 q−1）と part22 residual split の大域不変量は K1537 で全称証明（ι = ΔhA·ΔhB/D の F_q^×/{±1} 類による完全分類・安定化群 4/8）。素朴不変量群の purity fail の原因は D(dA,dB) 補正の欠落と特定。census 数値は q∈{2,...,25} に拡張し全一致。"}
  - {type: extended_by, target: K1538, note: "次候補 (b) は K1538 で全称解決。part1111-all-F6（= Λ_4）の Γ-軌道は PSL(2,q) の P¹ 4 点軌道に完全帰着（定理 R）、q=7 の残差分裂 2058/686/686 と q=8/9 の census は定理 P4 の類別分類（アンハーモニック類・Stab ⊆ PSL 分裂判定）で完全説明。GF(9) の part1111 stab 48 = 2·24 の正体は char 3 で harmonic アンハーモニック類が 1 元に潰れるため安定化群が S4 になること（補題 C、GF(27) でも確認）。"}
  - {type: extended_by, target: K1539, note: "単一方向族（part4・np0=0/1）は K1539 で全称解決。Γ-軌道 ⟺ 高さ集合の AGL(1,q) 軌道・完全不変量 κ・N₄/N₅ 閉形式・|Stab_Γ| = q²·|Stab_AGL|。q=8 の特別軌道 {0,1,2,3}（stab 256）は F₂-アフィン平面型（stabAGL 4）として説明。w64 README の『平方スケーリングのみ・位数 q(q−1)/2』解析ノートは誤りと訂正（誘導作用は AGL(1,q) 全体・w64 の実測値自体は整合）。"}
  - {type: extended_by, target: K1544, note: "part211 族は K1544 で全称完全解決。w64 sieve が I = Θ²/Δ を χ 類に潰したため残っていた残差分裂（特に q=9 の 10 key → 20 軌道・6 グループ）は、I の厳密値と ν = Θ1Θ2/Δ（pair 点 2 個の Θ の相対符号情報）で完全解消。軌道数閉形式は奇 (q²−1)/4・偶 q(q−1)/2。K1536 の residual splits で未解決として残るのは part1111 の部分族のみ。"}
artifacts:
  - {path: research/experiments/w64-h-quadruple-census-20261202/w64.js, role: verifier, note: "H 内 4 点全列挙（colex combinadic rank）→ BFS 軌道分解 → sieve purity check → residual splits 列挙。q∈{2,3,4,5,7,8,9} 全 PASS（stabOK・sumOK・purity=true）"}
  - {path: research/experiments/w64-h-quadruple-census-20261202/README.md, role: manifest, note: "主張と根拠の区別（証明済/有限計算/purity 検証/予想）・数値表・発見と教訓（purity が弾いた素朴不変量群）・慣例的開示"}
  - {path: research/experiments/w64-h-quadruple-census-20261202/outputs/w64_q9.txt, role: output, note: "最大ケース: NH=91・2,672,670 4点集合・67 軌道・45 keys・purity=true。part22 は 4 軌道 = (9−1)/2"}
  - {path: research/experiments/w64-h-quadruple-census-20261202/outputs/w64_q8.txt, role: output, note: "非素体 GF(8): 70 軌道。part4 が F_2 部分空間型特別軌道 {0,1,2,3}（stab=256）と generic（stab=64）に分裂"}
  - {path: research/experiments/w64-h-quadruple-census-20261202/outputs/w64_q7.txt, role: output, note: "part22 グリッド（方向対 {0,2}）・part1111-all-F6 の PSL(2,q) 帰着の残差分裂（2058/686/686）"}
  - {path: research/experiments/w64-h-quadruple-census-20261202/outputs/w64_q2.txt, role: output, note: "q=2 は key 完全（keys=orbits=5）"}
  - {path: research/experiments/w64-h-quadruple-census-20261202/outputs/w64_q3.txt, role: output, note: "q=3 も key 完全（keys=orbits=10）"}
---

## 内容

H = p0^⊥ 内の順序なし 4 点部分集合全体 C(NH,4)（NH = q²+q+1、
p0 を含めて NH+1 点）に対する G0 の H 誘導像（位数 q³(q²−1)、
kernel = Z(G0)）の軌道分解を、有限素数冪 q ∈ {2,3,4,5,7,8,9}
で完全計算した。軌道数は 5/10/22/20/43/70/67。

- 像位数 q³(q²−1): K1527 補題 Z により全称従属。全 q で
  簡約生成元の Schreier-Sims 位数が一致し、全 transvection 生成元が
  membership sift で像に属する（ALL IN）。
- 全軌道サイズは像位数の約数、総和は C(NH,4) に一致（全 q PASS）。
  代表的な安定化群位数: part22 で 8（q=4）・4（q=5,7,9）、
  part4 特別軌道（q=8 の {0,1,2,3}）で 256、part1111 で
  最大 24（q=7）。
- sieve key = (np0, 方向分割 part4/31/22/211/1111/3/21/111,
  4 部分三点の K1531 クラス多重集合, part211-generic の
  chiTT=χ(ΘxΘy), part1111-generic の chiT4=χ(ΠΘ),
  p1|part111 の chiT（q≡1 mod 4 gate）) は全 q で purity=true、
  すなわち軌道不変量（有限機械検証）。
- key ⟺ 軌道は q=2,3 で完全全単射。q≥4 では residual splits
  （同一 key に複数軌道）が残り、全列挙済み:
  part22（全 q≥4）、part4（q=8,9）、part1111（q≥7 の部分族）、
  part211（q=9）。

## 予想（conjectured・未証明）

part22（p0 通過・2 方向 2 点ずつ）の軌道数は
q=2:1, 3:1, 4:3, 5:2, 7:3, 8:7, 9:4 であり、
**q 奇数: (q−1)/2、q 偶数: q−1** と一致する。
q=2 の 1 = q−1、q=3 の 1 = (q−1)/2 は両式で整合。
素朴な不変量候補（生の d_A·d_B・±類・D(v_A,v_B) 補正類）は
purity check で全て反例検出済みのため、証明には新しい構造が必要。

## 発見・教訓

1. F6 三点の χ(D) は三点としては分類子だが、4 点集合の構成要素
   ラベルとしては q≡1 mod 4 以外で軌道上不変でない（purity が
   q=3,7 で実際に violation を検出）。故に sieve では F6x に簡約。
2. part211-generic の 2 個の F1 三点の I 値符号反転は同時
   （chiTT で pure）。part1111-generic の 4 個の符号反転は独立
   （chiT4 は pure だが q≥7 では分類に不十分）。
3. part4 の直線上作用は平方スケーリングのみの AGL 部分群
   （位数 q(q−1)/2）。q=8 では F_2 部分空間型の特別軌道
   （{0,1,2,3}、stab=256）が generic（stab=64）から分裂。
4. part1111-all-F6 は PSL(2,q) の P¹ 4 点部分集合作用に帰着
   （K1531 F6 の 4 点版）。q=7 で 1 key に 3 軌道（2058/686/686）、
   PSL(2,7) 4 点軌道の古典的構造との接続が次の課題。
   → K1538 で完全解決（定理 R の帰着 + 定理 P4 の類別分類。
   3 軌道 = harmonic 不分裂 q²·42 + equianharmonic 分裂 2×q²·14）。

## 慣例的開示

- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費・本項は
  k-chain 測定なし（新規 WIN/LOSS 行なし）・WIN 行裁定は
  chain owner 待ち。
- check.py / build.py は sandbox に repo 全体が無く未実行
  （K1525/K1527/K1528/K1530/K1531/K1535 と同じ慣例的開示）。

## 次候補

- (a) part22 残差分裂の大域不変量と軌道数予想の証明
  （F_2 平面構造か PGL(2,q) の剰余類か、グリッドデータ
  outputs/w64_q{4,5,7}.txt が観測資料）。
  → K1537 で解決（ι 類による完全分類）。
- (b) part1111 の PSL(2,q) 4 点作用への帰着の定式化と
  q≥7 残差分裂の決定。
  → K1538 で解決（定理 R + 定理 P4）。
- (c) H 外点を含む 4 点族（nExt ≥ 1）への拡張（open）。
- (d) 残る residual splits: part4（q=8,9 特別軌道）・part211（q=9）
  の全称決定（open）。
