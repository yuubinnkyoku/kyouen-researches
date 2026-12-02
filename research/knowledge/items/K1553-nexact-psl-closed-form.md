---
id: K1553
title: "PSL(2,q) の S3-regular 6 点軌道数 N_exact^PSL の全称閉形式（全素数幂・全標数）。位数 3 元は全て PSL に入り（L1）、対合の所属は flavor×q mod 4 で決まり（L2）、regular S3 の 3 対合は χ・flavor 同時一致（L3）。split-6 の D12 自由 S3 は常に PSL 入り・nonsplit-6 は一度も入らない（flavor ビット 12|q+1 と q mod 4 のロック）。S4 は 8|q−1、S5 は m 偶のときのみ寄与"
kind: proposition
status: proved
topics: [group-theory, combinatorics, verification]
aliases: [w80, nexact-psl, psl-split]
relations:
  - {type: extends, target: K1552, note: "「N_exact^PSL（K1542 の G_split との接続）」の未解決行を解決。PGL 側の吸収目録（S4/D12/S5）と類別会計を PSL 分裂に拡張。"}
  - {type: extends, target: K1549, note: "類別 free points 閉形式（Thm B）と per-class Thm D 会計 nExact_c = ff_c/12 − Σ_abs 6 s_c/|K| を PSL 側で使用。L1（位数 3 元の PSL 所属）は char ごとの初等証明。"}
  - {type: related, target: K1542, note: "G_split(6,q) の S3-regular 部分: N^PSL − N_exact が全称閉形式になり、non-regular 部分が分離可能になった。"}
  - {type: related, target: K1547, note: "S3-regular 軌道数系列の PSL 側。"}
artifacts:
  - {path: research/experiments/w80-nexact-psl-20261202/proof.md, role: proof, note: "L1（位数 3 元は常に PSL: split ω 平方〔6|q−1〕・nonsplit は F_{q²} 平方性〔(q+1)/3 偶〕・char 3 det 1）・L2（対合: canonical [[0,B],[C,0]] で χ(det)=χ(−1)χ(u)、split ⟺ u 平方）・L3（h′h⁻¹∈⟨c⟩ と χ(c)=+1 から 3 対合の χ・flavor 同時一致）・L4（類条件）・D12/S4/S5 の降下解析・定理 Z 組立。"}
  - {path: research/experiments/w80-nexact-psl-20261202/w80.js, role: verifier, note: "LEVEL B 23 体フル PGL センサス + orbit 毎 PSL-BFS 分裂検証 + 奇 q≤31 の独立直接 PSL センサス（PSL 生成元 x↦x+1, x↦a²x, x↦−1/x の軌道 BFS と s⁺ 再計数）。LEVEL A 9700 体積分性・非負性。"}
  - {path: research/experiments/w80-nexact-psl-20261202/README.md, role: output, note: "定理 Z の要約・構造補題・23 体の数値表（q=27 の N^PSL=0、q=5 の S5 非正則化を含む）・検証結果。"}
  - {path: research/experiments/w80-nexact-psl-20261202/outputs/, role: output, note: "w80_levelB.json（23 体・類別 stab-6 個数・吸収軌道の類別 s と s⁺）・w80_levelA.json（9700 体積分性スキャン + LEVEL B 相互照合 21/21→23/23）。"}
---

## 命題

q を任意の素数幂、Γ = PSL(2,q) とする。P¹(F_q) の 6 点部分集合の Γ-軌道のうち
Γ-安定化群が S 上自由推移的な S3 を含むもの（S3-regular PSL 軌道）の個数
N_exact^PSL(q) は次で与えられる（char 2 では PGL=PSL なので w79 定理 Y と同一）:

    N_exact^PSL = 2·Σ_c [cond_c]·nExact_c
                + [6|q−1] + [12|q−1]                    (D12 軌道, 奇 char ∉ {3,5})
                + 2·[8|q−1]·[4|q−1]·[char ≠ 5]          (S4 軌道)
                + 2·[8|q−1]·[char 5]                    (S5 軌道)

- 類 c = (位数 3 元の fp, 対合の fp)、cond_c = (対合 split ∧ q≡1 mod 4) ∨
  (対合 nonsplit ∧ q≡3 mod 4)（L4）。
- nExact_c（|K|=6 の類別 regular 軌道数）: char≠3 は ff_c/12 − (1/2)[c=c_D] −
  [4|q−1][c=c_S] − (1/2)[char5][c=c_S5]、char 3 は単類 (1,2) で (q−3)/6 − [4|q−1]。
- ff: (2,2): q−7, (2,0): q−1（3|q−1）; (0,2): q−5, (0,0): q+1（3|q+1）; (1,2): q−3。
- c_D = (c3f, 12|q∓1 で split)、c_S = (c3f, 8|q−1 で split)、
  c_S5 = (c3f, m 偶で split)。

## 数値（q ≤ 49 全 23 体、census 確定）

N^PSL: 2:0, 3:0, 4:0, 5:0, 7:1, 8:1, 9:2, 11:2, 13:2, 16:2, 17:2, 19:3, 23:4,
25:4, 27:0, 29:4, 31:5, 32:5, 37:6, 41:6, 43:7, 47:8, 49:8。

## 意義

- K1542 G_split(6,q) の S3-regular 部分が全称閉形式に（non-regular 部分の分離）。
- 構造的発見: split-6 と nonsplit-6 の D12 軌道で自由 S3 の PSL 降下が完全非対称
  （flavor ビットと q mod 4 の mod-12 ロック）。q=27 では regular 軌道が PSL に
  一つも降りない（N^PSL=0）。char 5 の m 奇では S5 軌道の PSL-安定化群 A5 が
  3+3 作用のみで S3-regular でなくなる（N^PSL(5)=0）。
- L1「位数 3 元は全て PSL」は以後の PSL 側解析の基本補題。

## 検証

- LEVEL B 23 体（q=2..49 全素数幂）: フル PGL センサス（GF 公理・|G|・閉包主張・
  stabilizer 再走査）+ orbit 毎の PSL-BFS 分裂検証 + 奇 q ≤ 31 の独立直接
  PSL センサス（s⁺ を一から再計数）。全照合 PASS、類別 |K|=6 個数も nExact_c 表と一致。
- LEVEL A: q ≤ 100000 の全素数幂 9700 体で積分性・非負性、LEVEL B と相互照合。

## 限界・備考

- nonsplit-6 D12 の自由 S3 の奇偶ステップは w78 の index model 由来で
  census 裏付け（q=11,17,23,29,41）・χ 代数は証明済み。
- 標準 11×11 空盤・closure class は全時点 UNKNOWN・verdict 不消費。
