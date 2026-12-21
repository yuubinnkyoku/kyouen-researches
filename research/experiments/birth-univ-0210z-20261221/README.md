# birth-univ kit (K2757) — 2026-12-21 0210z

K2756 次課題2「k_birth = K_hi の生側の全称化」の完全解決。
BIRTH の生側 T_lo(j,K_hi) > 1 を全称証明し（STEP-GAP 恒等式 + 有理定数
チェーン）、出生メンバーの存在条件を **偶奇パリティ則** で完全決定した。
K2756 の census 60/60 が「奇数 K_hi は無条件 PROVED・偶数 K_hi は cover 条件」
に分解されて説明される。

## 主要結果

1. **STEP-GAP 恒等式** [PROVED・初等]: T_lo(j,k) − T_hi(j,k−1) = C − B′ − A′
   （C・B′・A′ は積和差公式による厳密分解・PROOF.md §1）。
2. **STEP-GAP 領域不等式** [PROVED・全称]: k ≥ 4j+5, (j,k) ≠ (0,5) で
   T_lo(j,k) > T_hi(j,k−1)。有理定数のみ（π < 22/7, π > 333/106）の
   チェーンで、k 単調・j 単調（margin′ ≥ 1.455 > 0）の評価により
   2 点チェック (0,6), (1,9) に帰着（PROOF.md §2-3・mode 3 BigInt 厳密）。
3. **PRE-BIRTH** [PROVED・全称 j ≥ 1]: T_hi(j,4j+4) ≥ 1.03116 > 1
   （有理下界・mode 4）⟹ K_hi(j) ≥ 4j+5（K2756 単調性と併せ）。
4. **BIRTH-UNIV** [PROVED・全称]: T_lo(j,K_hi(j)) > 1（j = 0 は直接認証
   T_lo(0,5) ≥ 1.07923 > 1・j ≥ 1 は PRE-BIRTH × STEP-GAP × K_hi 最小性）。
   出生は常に HOLE-EMPTY 型。系: K_lo′ ≥ K_hi [PROVED]。
5. **BIRTH-MEMBER パリティ則** [PROVED・全称]:
   - K_hi 奇数 ⟹ 中心整数 r = (K_hi−1)/2 が常にメンバー ⟹
     **k_birth = K_hi 無条件**。
   - K_hi 偶数 ⟹ **k_birth = K_hi ⟺ T_hi(K_hi) < cos(w/2)**（同値・両方向）。
   - カバー条件の全称成立は非主張（frac near-miss で破れうる）。
6. **COMPUTED**: birthscan j ≤ 10⁶: (a) T_lo(K_hi) ≤ 1 違反 0
   （min margin 5.2e-8 at j=998824）・(b) 偶数 K_hi カバー違反 0/500000
   （min margin 7.96e-13 at j=973784・float horizon k ~ 2.4e7 は十分先）。
   census 再現 61/61（mode 0・K2756 mode 3 B 列と一致）。

## ファイル

- `birth.js` — 検証器（mode 0: census 再現 / 1: 恒等式 grid / 2: 領域 float /
  3: 有理チェーン BigInt / 4: PRE-BIRTH / 5: birthscan j≤10⁶ / 6: j=0 直接認証 /
  7: 決定性 2 回 byte 比較）
- `outputs/birth-results.txt` — 全出力（決定性: 2 回実行 byte-identical・
  md5 f65504fa126fd0255e05905b73b89e78）
- `PROOF.md` — 証明（恒等式・因子評価・単調性還元・PRE-BIRTH・BIRTH-UNIV・
  パリティ則・エピステミック状態）
- `MANIFEST-sha256.txt` — sha256

## 再現

```sh
node birth.js 7        # 全モード + 決定性検証 (~7 min, mode 5 が支配的)
node birth.js 0        # census 再現のみ (瞬時)
node birth.js 3        # 有理チェーン BigInt のみ (瞬時)
node birth.js 5 100000 # birthscan のみ (JMAX 指定可)
```

## エピステミック状態

- STEP-GAP 恒等式・領域不等式・PRE-BIRTH・BIRTH-UNIV・パリティ則: PROVED
  （手証明 + BigInt 厳密検証・PROOF.md）
- 偶数 cover の全称性: 非主張（COMPUTED j ≤ 10⁶ 違反 0）
- K_lo′ ≥ K_hi: PROVED（BIRTH-UNIV の系）。gap ≤ 1 側は COMPUTED（K2756 から不変）
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。
