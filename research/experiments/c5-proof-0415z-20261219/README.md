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
                   k5prelim_core.py (K2651 kit verbatim) poly.py (verbatim)
outputs/           k5walk-state.json k5walk-log.txt
                   k5verify-report.json k5verify-report.txt k5verify-ck.json
                   k5table.json k5calibrate-log.txt
                   k5intcrit-criterion.json k5intcrit-log.txt (追補)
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
```
