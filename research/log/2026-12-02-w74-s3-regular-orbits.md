# 2026-12-02 w74: S₃-regular 軌道の直接計数・2定理（高速レーン）

着手時 main 直近は w73 (K1546, edd042b4) + 長期レーン n11 ログ
(8ae5e62f)。前回 w73 の fetch-back 検証を最初に完了: 出版 12 ファイルを
raw.githubusercontent.com で取得し git blob SHA と照合、11 ファイル byte
一致、w73_census.json は末尾改行のみの差（JSON 内容完全一致）。

## やったこと

1. **独立計数器**: K1546 が閉形式なしで残した S₃-regular per-q 軌道数を、
   部分集合列挙と一切コードを共有しない方法（固定 H に対する
   size-6 H-orbit → exact stab 濾過 → N_G(H) 軌道）で再計算。
   q = 11..41 で K1546 センサスと 9/9 一致。
2. **定理A（全称証明）**: Möbius 反転で nH 閉形式を導出。
   nonsplit: nH = (q+1−f₃)/6、split: nH = (q−5−f₃)/6。
   11 体で okT 全成立。キーは f₆ = 0（τ が Fix(σ) を点別固定すれば
   σ と可換になる）と対合不動点の非共有。
3. **定理B（全称証明）**: n(O) = O なら ⟨H,n⟩ ≤ Stab で位数 ≥12 > 6。
   nOrb = nExact/2。okFree 11/11。
4. **予測**: q=43 → 6、q=47 → 7（センサス範囲外、再実行で検証可能）。
5. **残課題の特定**: nExact = nH − absorbed。吸収は D₁₂（6|q−1）・
   A₄（q²≡1 mod 16）・S₄（q≡1 mod 8）オーバーグループで、observed
   absorbed は不規則（nonsplit 29:3 など）。D₁₂ 内部 S₃ のフレーバー
   非対称（片方は hexagon 正則=吸収、片方は 3+3 分割）が K1546 定理4
   と整合することを確認。吸収の閉形式が次ターゲット。

## 出版

- research/experiments/w74-s3-regular-orbit-formula-20261202/
  （README.md, proof.md, w74.js, outputs/{theory_check.txt, s3_verify.txt}）
- research/knowledge/items/K1547-s3-regular-orbits.md
- research/log/2026-12-02-w74-s3-regular-orbits.md（本ファイル）

## 開示

- check.py / build.py は sandbox に repo 全体が無く未実行（慣例開示）。
- 11×11・closure class は全時点 UNKNOWN・verdict 不消費（長期レーンと独立）。

