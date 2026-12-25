---
id: K3259-fullcyc-class
kind: theorem-package
status: proved
topics: oddq, code, product-code, automorphism-group, permutation-group, conjugacy-class, full-cycle, centralizer, cyclic-code, grid-group
aliases: [full N-cycle conjugacy lemma, FULL-CYC-CLASS, centralizer of N-cycle equals cyclic group, #full-cycles >= |G|/N, equality iff single conjugacy class, K3258 |Aut|/N observation explained, C_6 counterexample phi(6)=2, grid full-cycles form single class, Aut(E_3xE_4) 192 full cycles single class, Aut(E_5xE_4) single class directly certified]
relations:
  - type: resolves-open
    target: K3258
    note: "K3258 open「full-cycle 計数 = |Aut|/N 観測の一般則化（grid 群の閉形式）」を解決。正体は群論の単一共役類性: 推移的群 G が full N-cycle c を含めば C_G(c)=⟨c⟩ で c の類はちょうど |G|/N 個の full cycle を含み、#full=|G|/N ⟺ 単一類。grid 群では (m−1)!(n−1)! = |G|/(mn)（K3253 GRID-CYC の計数と同一視）。leak 例外 (3,4) 192・(5,4) 36864 も単一類（(3,4) は機械直接・(5,4) も 2026-12-25 1300z leak54 kit で機械直接認証に昇格）。"
  - type: related
    target: K3253
    note: "GRID-CYC の「full-cycle 個数 = (m−1)!(n−1)!」が |S_m×S_n|/(mn) と等しいことは補題の単一類と同値。本項目はこれを任意の推移的群へ一般化した枠に載せ、非 grid の Aut（leak 例外）にも適用できることを示した。"
  - type: related
    target: K3223
    note: "「Aut が full N-cycle を含む ⟹ #full ≥ |Aut|/N」は cyclic 判定・位数解析に使える一般下界。積コード系の cyclic ケースでは等号が観測されており、単一類構造が Aut 群の正則性の指標になる。"
artifacts:
  - research/experiments/fullcyc-class-1045z-20261225/README.md
  - research/experiments/fullcyc-class-1045z-20261225/scripts/fullcyc_class_verify.py
  - research/experiments/fullcyc-class-1045z-20261225/outputs/fullcyc_class_verify.json
  - research/experiments/fullcyc-class-1045z-20261225/outputs/fullcyc_class_verify.log
  - research/experiments/leak54-singleclass-1300z-20261225/README.md
  - research/experiments/leak54-singleclass-1300z-20261225/scripts/leak54_singleclass_verify.py
  - research/experiments/leak54-singleclass-1300z-20261225/outputs/leak54_singleclass_verify.json
  - research/experiments/leak54-singleclass-1300z-20261225/outputs/leak54_singleclass_verify.log
open_questions: "単一共役類性の群論的特徴づけ（等号 #full=|G|/N を満たす推移的群のクラス: 冪零・ジョルダン型条件か。D_6 は成立・C_6 は不成立・二重可移群ではどうか）。積コード Aut のうち等号が破れるケースの探索（leak 家族 Aut(E_m×E_4) m≥7 や Aut(E_4×E_6) で #full と |Aut|/N の比が 1 を超えるか）。c の冪のうち full cycle になる個数 φ(N) と |G|/N の関係の一般論（⟨c⟩ ⊆ G では常に φ(N) 個が候補）。[2026-12-25 1300z 更新: 特徴づけと φ(N) 冪の一般論は K3260 REG-CYC-CLASS が解決（等号 ⟺ (i) R 上推移 + (ii) μ 全射・冪は φ(N)/|im μ| 類を寄与）。(5,4) の単一類は leak54-singleclass kit で機械直接認証済み。残るは m≥7 leak 家族・Aut(E_4×E_6) の比の探索。]"
date: 2026-12-25
session: 2026-12-25 1045z fastlane (1300z update)
---

# full N-cycle の共役類構造 FULL-CYC-CLASS（K3258 観測の解決）

## 主張（proved・全称・初等群論）

G を N 点上の置換群・c ∈ G を full N-cycle とすると:

1. **C_G(c) = ⟨c⟩**（位数 N）。N-cycle の Sym_N 中心化群は ⟨c⟩
   （g c g⁻¹ = c^k の軌道追跡で g = c^j）で、
   ⟨c⟩ ⊆ C_G(c) ⊆ ⟨c⟩。
2. **c の G-共役類はちょうど |G|/N 個の相異なる full N-cycle**
   （#conjugates = |G|/|C_G(c)|）。よって **#full(G) ≥ |G|/N**
   （一般下界・等号不要）。
3. **#full(G) = |G|/N ⟺ full N-cycle は単一共役類**。

## 系（computed + 導出）

- K3258 の観測「cyclic 積コードで #full = |Aut|/N」は
  単一共役類性の現れ。等号は一般には成り立たない:
  **C_6 正則: φ(6)=2 > 1**・C_8: 4 > 1（等号不成立・複数類）・
  D_6: 2 = 2（成立・単一類）・A_4 は full cycle なし（前提不成立）。
- grid 群 S_m×S_n: #full = (m−1)!(n−1)!（gcd=1）= |G|/(mn)
  ⟹ 単一類（機械: (3,5),(3,7),(5,6) 共役閉包一致）。
- leak 例外 (3,4): 192 個の full 12-cycle は Aut = 穿孔 RM stab
  内で単一共役類（機械: 共役閉包 = 192 全体・中心化群 = ⟨c⟩）。
- leak 例外 (5,4): **単一類（2026-12-25 1300z に直接認証へ昇格）**。
  当初は DFS 等号 36864 = 737280/20 + 補題 (3) から導出していたが、
  leak54-singleclass kit が完了法 DFS に要素収集を加えて Aut 全
  737280 元を取得し、c の共役閉包 = 36864 full 全体を機械直接確認。
  EQUAL-CHAR（K3260）ルート（(i) R 4608 単一軌道 + (ii) im μ = U(20)
  全射）でも同一結論（2 ルート一致）。

## 検証（computed・有限完全・決定的）

単一ファイル検証器（stdlib のみ・約 10-13 秒・byte-identical
再実行 2 回・meta.elapsed_sec 以外）が 8 checks ALL PASS:
stab 健全性 (2304・全要素 Aut 内)・中心化群 = ⟨c⟩（位数 12・集合一致）・
(3,4) 単一類（192 集合一致）・grid 計数公式 5 対
((3,4),(3,5),(3,7),(3,8),(5,6))・grid 単一類 3 対・反例 4 群
（C_6・C_8・D_6・A_4）・下界 #full ≥ |G|/N の全検査群成立・
K3258 DFS 値回帰 3 ケース。

2026-12-25 1300z 追試（leak54-singleclass kit・5 checks ALL PASS・
約 31 秒・決定的）: (5,4) の直接認証（Aut 全 737280 元収集・
共役閉包 = 36864 全体・EQUAL-CHAR (i)+(ii) 一致）・(3,4) は
DFS 収集集合 = stab 構成と集合一致で二重確認。

## エピステミック状態

(1)(2)(3) は全称証明（初等群論・紙）。機械は有限アンカー
（(3,4)・(5,4)・grid 群・反例群）。11×11 空盤の勝敗 UNKNOWN は不変・
verdicts は不消費。
