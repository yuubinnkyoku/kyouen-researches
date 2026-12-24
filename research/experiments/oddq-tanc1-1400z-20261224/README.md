# oddq-tanc1-1400z (2026-12-24): TAN-C1 — C=0 行の第2接線類 c₁ における UNIF-HALFBIT 組み立て

## 目的

UNIF-HALFBIT (K3181) の tangent C=0 ケースを完全に閉じる。
K3185 TAN-C0 は c₀ = cls(Nu) 側（接線点 u0、厳密等式 y₀ = A/γ_{c₀}）
のみを証明したが、K3171 P5b により C=0 行の接線類は2個あり、
第2接線類 c₁ = cls(λ²Nu−4Nv) = cls(Y₂)（接線点 x₁ = −(λ/2)u0+v2）
は K3185 にも 1100z §1 VIETA 鎖（C≠0 錨使用）にも含まれていなかった。
本キットは:

1. c₁ の厳密等式 **y₁ = −A/α**（α = kdet(Nu,g_{c₁})）を P3 退化極限
   不要の直接証明（双線形性のみ）で確定（K3171 P6 の退化公式と値一致）、
2. 錨への変換 δ_{a,c₁} = χ(−1)·χ(kdet(Y₁,g_{c₁}))（生存錨 Y₁、
   消滅錨 Y₂ — kdet(Y₂,g_{c₁}) = 0 は判別式0から従い cls(Y₂) = c₁ の
   別証明にもなる）、
3. c₁ でのモデル橋（保存代表 = GF(q) 倍、z_stored = a²y₁）を
   K3185 の c₀ 橋と同型に proved 化、
4. K3182 正規形 z̃ = y₁/t̂² = −A/C_{c₁}（κ = C_{c₁}）の値レベル交叉、
5. K3185 の定理記述「接線類は c₀」の訂正（接線類は2個）

を行い、UNIF-HALFBIT を全類で（記録上も）完全 proved にする。

## 内容

- `notes/notes-1400z.md` — 証明ノート（§0 背景・§1 定理・§2 証明・
  §3 K3185 訂正・§4 検証表・§5 接続）
- `scripts/verify_tan_c1.py` — U0〜U9 検証器（依存モジュールは
  MANIFEST-dependencies.txt 参照、キットには同梱しない）
- `outputs/verify_tan_c1.json` — q ∈ {5,7,11,13,17,19,23,29} の全結果

## 結果

q=5..29、C=0 行 13 本（K3185 と同じ行セット）、U0〜U9 ALL PASS、
厳密等式 U4 は 13/13（値レベル）。

## 依存

依存モジュール（oddq_norm_model.py・oddq_norm_model_fast.py・
oddq_census_q19.py）は同梱せず MANIFEST-dependencies.txt の指示に
従って取得（byte-exact）。検証は独立実装による照合であり証明の
一部ではない。
