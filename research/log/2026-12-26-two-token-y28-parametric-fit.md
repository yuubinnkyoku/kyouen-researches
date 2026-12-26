# 2026-12-26 高速レーン: y=28 パラメトリック閉形式fit (K3493) — 予言テスト#2

## 背景

K3490 (一般y予想)・K3491 (y=27 fit・予言テスト#1)・K3492 (統一pin規則補題) 出版後に
予言テスト#2として y=28 (偶数y系ボディ Y=28・B子=cand27) を実行した。

## 実行 (lightweight・TSサンドボックス)

1. box1 (z=0..14, x=28..40, R≤x+z+50): engine vs cand28 17,940点・identity 17,940点・
   tail 4,290点、すべて bad 0。
2. box2 (z=15..30, x=28..46, R≤x+z+40): 30,552点 bad 0。
3. box3 (z=53..64, x=28..35, R≤x+z+30): z=53..58 (5,664点・merge 351) と
   z=59..64 (5,952点・merge 4,077) に分割実行、bad 0。merge single_token は a≤63 → AS=64。
4. far LCG (seed 20261238, 2,000引数): 1,938点 bad 0 (skip 62・tail 625点 bad 0)。

合計: engine vs cand28 62,046点・恒等式 17,940点・merge 4,428点・tail 4,915点、すべて bad 0。
**予言テスト#2的中** (y=28 固有の探索なし)。

## 出版

- K3493 (observed, proposition)。K3491 を雛形。relations: depends_on K0832 /
  extends K3490 (予言) / extends K3491 (B子・fit鎖レベル5) / related K3492。
- 実験dir: research/experiments/vertical-fiber-two-token-y28-parametric-fit-20261226/
  (cand28.js・report.md・output/audit.json)。

## 本日の高速レーン全体まとめ

- K3487 (y=24 fit) [前段]、K3488 (y=25)、K3489 (y=26)、K3490 (一般y予想・定式化)、
  K3491 (y=27 fit・予言#1)、K3492 (統一pin規則補題・手証明)、K3493 (y=28 fit・予言#2)。
- fit鎖 y=23..28 の6連続、すべて engine 照合 bad 0。予言テスト2連続的中。
- 一般y予想の証拠目録は y=21..28 (21,22 全称・23 preflight・24..28 fit)。

## 次回候補

1. y=29 fit (予言テスト#3) または恒等式の記号的場合分析の開始 (K3490 証明戦略)。
2. ネイティブ環境復旧時: y=23 全称ネイティブ14チェック電池 (単一オーナー宣言済み) が最優先。
