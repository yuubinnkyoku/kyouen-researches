successfully downloaded text file (SHA: 8fbc0f517b46d880c8d78f4999f479a10b193573)---
claim_id: claim-2026-12-26-0605z-famscan
session: 2026-12-26 0535z fastlane (compaction continuation)
status: CLOSED
created: 2026-12-26
items: [K3343]
---

# claim: fam1 (t,b) 全列挙と K63-CLOSE-PAIR-GOOD 補題（K3343）

## 目標

K3339 の fam1 形式 M = (t²+9)(b²+9) の逆方向ギャップを詰める:
close pair の goodness がいつ自動かを全称で決定し、fam1 k=3
クラスの (pi,qi) 配置と Dx の関係を有限で完全に決定する。

## 主張

1. **K63-CLOSE-PAIR-GOOD（K3343・手証明・全称・t=b 例外つき）**:
   fam1 M（t,b 偶・3∤tb・INERT-FREE）で **t ≠ b なら close pair
   の両ペアが good**（6 | S₁,S₂・A₁ ≡ A₂ ≡ 3−tb (mod 6) が
   kx ≡ 3−tb クラスの合同条件を満たす）で、同クラスに生
   A-gap 18 の点対が存在し k ≥ 2。**t = b では S=0 側が ±G
   （実数）で bad**・g² 側のみ good。
2. **fam1 k=3 センサス ≤ 10⁹（有限・決定的・独立第3経路）**:
   config ⟺ Dx 完全全単射（adj ⟺ Dx=3: 417/417 両方向・
   far ⟺ Dx=0: 244 全て G=13・w3w3/cc ⟺ Dx=X・nocp/w3mid 0）。
   Dx=3 ⟹ G I 型 417/417・R 型 G 277 クラスはすべて Dx≠3・
   mixed G の k=3 は 0。パターン表: I4|R1 [0,52]・I5|I1 [0,12]
   全て Dx=3・I1|I1|R2 [157,0]・R2|I1 [120,0] 皆無。
3. **t = b 例外の完全特性化**: k=1 23 件・無対 36 件はすべて
   t=b。t=b 118 クラス（両 w0x）で A-gap 18 点対は 0 件。
   t≠b 14,870 件は全件 w0x=1 クラスに点対（k ≥ 2）。

## 検証

- famscan.py はガウスタプル機構を使わない独立 Python 第3経路
  （Cornacchia/Tonelli-Shanks・classPointsRaw 相当）。
- @10⁸ の Dx=3 148 件・G 分布・12 反例は 0541z の家族非依存
  全数センサス（別実装・7,618,315 INERT-FREE M）と完全一致。
- control M=12325 → (27,28,3,0,−4) 両 w0x PASS。
- 決定性: 同一 bound 再実行で byte-identical。

## エピステミック状態

- K3343 補題: 全称・手証明（K3332 の goodness⟺点対応に依存）。
- センサス・t=b 特性化: 有限・決定的（≤ 10⁹）であり全称主張
  ではない。「Dx=3 ⟹ G I 型」の全称証明は次課題。

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施。

## 再採番記録

- 2026-12-26 0610z 保守: 0557z レーンの K3341-k63-kernel-dead（06:01:08Z）と
  107 秒差の後着衝突のため、AGENTS.md の慣例（後着を再採番）に従い
  K3341 → K3343 に再採番した。
