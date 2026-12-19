# c5-proof-0415z-20261219

**定理 C5（k=5 failure 判定）の全称機械証明** — K2651 の予想 C5 を
定理へ昇格。高速レーン 0415z セッション（2026-12-19）。

- 主張: すべての実数 t > 1 で failure (D = W) ⟺ t ∈ [a₁,b₁] ∪ [a₂,b₂]
  （閉区間・tie は 6 境界 {a₁, σ₁, b₁, a₂, σ₂, b₂} のみ）。
  有理 t では (a₁,b₁) ∪ (a₂,b₂)（開・厳密）。領域個数は k=4 と同じ 2 の
  まま・区間 1 は t = 1 に接しない（k=3 型への回帰）。
- 方法: k4verify 方式（K2650）の k=5 移植。22 点モデル（T5a・K2651）で
  52 ピース・51 境界の完全 W/D 地図をウォーク（k5run.py）で発見し、
  拡張フルパス + gap 根排除 + 境界 gcd 認証（k5verify.py）で全称証明。
  すべて整数/Fraction 演算・決定的。
- 検証: calibration 8/8・Farey 1074 厳密点 27 failure 0 不一致（三重）・
  OVERLAPS 空・決定性 fresh 2 回 byte 一致（walk state・verify report）。
- 詳細は proof.md。機械可読: outputs/k5walk-state.json（ピース地図）・
  outputs/k5verify-report.json（検証報告）。
- 追補（同セッション）: **C5 整数符号判定式**（K5INTCRIT OK）。有理
  t = A/B の failure は斉次化整数形式 F_a1/F_b1/F_a2/F_b2
  （deg 9/9/10/10）の符号ベクトルが 3 値 {(+,+,−,−), (+,+,+,−),
  (+,−,−,−)} のいずれかと一致することと同値（8 区間の符号ベクトル
  pairwise distinctness で全称証明・掃引 B ≤ 2000 で 0 不一致・
  直接 brute 交差検査済み）。proof.md 付録 3・
  outputs/k5intcrit-criterion.json。
- 追補 2（同セッション）: **O8 因数分解と双子境界**（K5FACTOR OK）。
  O8 = q₊·q₋（既約四次式の積・w = t−1/t で q±/t² = w²±4w−4）・
  σ₁ = (√2−1)+√(4−2√2) と τ = (1+√2)+√(4+2√2) の閉形式（厳密）・
  O8 の 2 根は k=4/k=5 両地図の境界（k=4: b7〔z=−2·O8〕/b27・
  k=5: b13/b43〔z43 = q₋×五次〕）・構造センサスを gcd 認証に昇格
  （51×8 ペア完全性つき）。proof.md 付録 4・
  outputs/k5factor-report.json。

## エピステミック状態

C5 は定理（機械証明）。T5a（モデル）と R0（gap ≥ 0）は前提として
K2651/K2643 から引用。整数判定式は付録 3 で導出済み（K2652 の系）。
k=4 型の因数分解形ではないが、4 斉次化形式の符号条件として最簡。
11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）・Lean 未実施。

## ファイル構成

```
README.md          このファイル
proof.md           定理・方法・地図・検証・開示
MANIFEST-sha256.txt 全ファイルの sha256
scripts/           k5core2.py k5run.py k5verify.py k5table.py
                   k5intcrit.py (追補: 整数判定式)
                   k5factor.py (追補2: O8分解・閉形式・センサス認証)
                   c4walk-state.json (c4 kit verbatim・k5factor入力)
                   k5prelim_core.py (K2651 kit verbatim) poly.py (verbatim)
outputs/           k5walk-state.json k5walk-log.txt
                   k5verify-report.json k5verify-report.txt k5verify-ck.json
                   k5table.json k5calibrate-log.txt
                   k5intcrit-criterion.json k5intcrit-log.txt (追補)
                   k5factor-report.json k5factor-log.txt (追補2)
                   k5bounds-zones.json k5roots-zones.json (K2651 kit verbatim)
```

## 再現手順

```sh
cd scripts && cp ../outputs/k5*-zones.json . 2>/dev/null
python3 k5core2.py     # CALIBRATE OK (8/8)
python3 k5run.py       # walk: 52 pieces / 51 zones / rats 0 (~11 min, checkpointed)
python3 k5verify.py    # K5VERIFY OK (~3 min)
python3 k5table.py     # named 52-piece table -> k5table.json
python3 k5intcrit.py 2000  # integer sign criterion: K5INTCRIT OK
python3 k5factor.py        # O8 factorization + closed forms: K5FACTOR OK
```
