# 2026-12-31 0950z fast lane: scan_4@1e11 宣言 (engine 素数表拡張、publish-then-execute)

前レーン (0930z, K8285) で完了した scan_4@1e10 の 10 倍拡張。
publish-then-execute 慣行に従い、実行前にスコープを宣言する。

## スコープ

**scan_4@1e11**: span s ≤ 10^11, maxf >= 4, mult <= 200 (D-cap 401) の完全列挙。
pbound = (10^22+8)^(1/4) = 316,227 > 従来の TRIAL_BOUND = 10^5 のため、
出版済み engine `ladder_scan.js` に**唯一の改変**として
`TRIAL_BOUND = 100000 → 316300` (素数表・limb 表の自動拡張) を施した
`ladder_scan_1e11.js` を使用する。改変は宣言後に kit として出版する。

## 改変の検証 (実行済み)

- selftest (search11 dump 205 行): PASS (不改変と同一)。
- **等価性**: 改変 engine で scan_4@1e10 を再実行し、出版済み hits
  (28,592 行, blob sha 8b9d4ebd...) と byte-identical。
  (試行割り切り範囲拡張は因数分解の正確性に影響せず、
  fac 列の順序も「割り切る素数の昇順」で不変であることを全数で確認。)

## 対象

K_min=4 (K8284) で 10^10 以下に不在 (K8285) の 19 mult:
{25, 37, 45, 50, 60, 62, 67, 75, 90, 100, 112, 120, 125, 135, 150, 160,
180, 187, 200}。
不在なら境界 1e10 → 1e11、ヒットなら正確な初出 (両側)。
mult=112 は FO ∈ (1e10, 1e13] (K8285) の下端に相当し、1e11 以内に
見つかれば初出確定。新 mult class (1e10 帯で 80 が見つかったのと同様)
も対象。S=1 側: Pell k ≤ 14 (s_14 = 7.4e10 ≤ 1e11) まで全て maxf ≤ 2、
19 mult は pell60 (k ≤ 60) の mult 集合に不含 (K8285 と同じ)。

## ゲート計画 (1e10 と同一 + 追加)

- selftest / pell60 (出版表と MATCH-60/60) / engine finish G1–G4。
- 外部ゲート (gates_4.js を Smax=1e11 用に拡張):
  - G5 census 交叉 (29 first-occurrence, in-hits ⟺ maxf >= 4)。
  - G5b: K_min=4 census mult {5,7,10,15,20,30} の s ≤ 1e9 計数が
    census multCounts と完全一致。
  - G3neg: hits の maxf ≤ 9 (出版 hits_10@1e17 の s ≤ 1e11 行が 0 行である
    ことを本セッションで firsthand 再確認してから)、Pell k ≤ 14 と s=1 の
    不出現、sorted。
  - **G7 (新規, 単調性)**: 出版済み hits_4@1e10 (28,592 行) が
    hits_4@1e11 に全行 byte-level で含まれる。
- 再現性: 完了後の再実行で byte-identical。

## 他レーンとの排他性

- 0830z fast lane (816ec577): F ≥ 22 系 (scan_22@1e30 等)。disjoint。
- 0750z fast lane (K8283): F=6 系 11 mults。disjoint。
- 0930z lane (本レーンの前段, K8285): scan_4@1e10 完了済み・出版済み。
  本宣言はその直接拡張で、1e10 側の再実施はしない。

## 仮番号

結果は K8286 (仮) として出版予定。統合時に衝突すれば再採番する。

## 実行コマンド

```
node ladder_scan_1e11.js selftest
node ladder_scan_1e11.js cands 4 100000000000
node ladder_scan_1e11.js run 4 100000000000 240   # checkpoint 再開可能
node ladder_scan_1e11.js finish 4 100000000000
```

候補数見積り ~247万 (p=17 leg が 2.39M)。実行時間見積り 5-15 分
(1e10 が 15.2s、候補 10 倍・試行割り込み 2.8 倍)。
