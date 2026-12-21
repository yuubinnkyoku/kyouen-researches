# badscan-dd 0405z — BAD_c/BAD_s DD certified 拡張スキャン j ≤ 2×10⁷（K2758 次課題2・3）

2026-12-21 0405z fast lane セッション。K2758（cmax-exceed 0300z）の次課題2
「BAD_c 発火の j > 2×10⁶ 分布スキャン」と次課題3残件「j > 2×10⁶ の s 側
グレージング監視」を、倍精度限界を超える double-double（~106 bit）certified
スキャンで実行した。

## 主結果

1. **初の BAD_s 反例 j = 2781506 [PROVED級・60桁区間演算]**
   - K_lo′ = K_hi = 12193533（gap 0・奇）・witness (k, r) = (12193534, 6096767)
    ・s = 3315261 = sForm+1（exceed +1）。
   - h_lo margin T_lo−cos(3u/4) = +8.512e-16・h_hi margin cos(w/2)−T_hi = +4.540e-8
     （両側 60 桁厳密）。
   - **s_max(j) = ⌊K_lo′/2⌋−j は j = 2781506 で反例**（s_max ≥ sForm+1）。
     K2758 修正式の BAD_s 項が初めて非自明に。c 側 3件（375/5013/52404）に
     対し s 側形式は 2×10⁶ まで反例なしでしたが、2×10⁷ で初反例。
2. **BAD_c は j ≤ 2×10⁷ で新規発火なし**（ちょうど {375, 5013, 52404}）。
3. **DD certified 全域判定 j ≤ 2×10⁷**: UNDECIDED 0・CROSS-UNDECIDED 0。
   window-cover (1)(a) 全域成立（min margin 2.5947e-9 at j=19997561）。
   birth-cover 全域成立（min margin 1.246e-16 at j=19181152 — 2e5 での 2.7e-12
   から 4 桁タイト化・監視継続）。gap ∈ {0,1}（{0: 6052532, 1: 13947468}）。
   h_hi 側全 j 発火（min margin 6.31e-9）。η/s₁ 全域 max 0.9999999882（j=2781506）。
4. **発火の Diophantine 構造 [COMPUTED + 一次漸近説明]**:
   発火 ⟺ frac(α*j+c₀)·j ∈ (γ−w, γ)（γ ≈ 0.9399 新経験定数・9点収束・
   w_c = 0.658 / w_s = 0.121）。j ≥ 375 でバンド理論は 4/4 完全予測・0 偽陽性。
   倍精度候補ルート（35 候補）が DD スキャンの発火リストを独立に完全再現
   （交叉検証）。対数則定数の正体 = (w_c+w_s)/2 ≈ 0.39（パリティ因子込み・
   積分予測 4.24 vs 観測 4）。

## ファイル

| ファイル | 役割 |
|---|---|
| PROOF.md | 記法・DD 誤差解析・結果・新反例の厳密検証・Diophantine 構造・エピステミック状態・次課題 |
| scan-dd.js | DD スキャナ（selftest 付き・決定的・2回実行の結果行 byte 一致） |
| verify-dd.py | 60 桁区間演算検証器（発火・near-miss・cover 最小点・任意 j・決定的） |
| analysis.py | Diophantine 分析（mode0: 60桁定数・CF・γ測定 / mode1: 候補生成と再判定） |
| outputs/ | 下記参照 |

## outputs/

- `badscan-dd-20m-run1.txt` / `badscan-dd-20m-run2.txt`: J=2×10⁷ スキャン
  2 回実行（結果 12 行 byte 一致・md5 fadcd5ad4b63322a403cd0601aaf0e71・
  wallS 計時行のみ相違 265.6s vs 164.1s）。
- `run1-canonical.txt` / `run2-canonical.txt`: 計時行を除いた正規出力（cmp 一致）。
- `selftest.txt`: DD ライブラリ・π・sin/cos・T_lo/T_hi・既知反例 j=375 の
  セルフテスト（ALL OK・published 値と一致）。
- `verify-dd.txt`: 60 桁厳密検証 11 j（発火 4・near-miss 4・cover 最小 2・
  birth-cover 最小 1）。
- `analysis-mode0.txt`: 60 桁定数・CF(α*)・発火表・γ 測定。
- `analysis-mode1.txt`: 候補 35 件の ε·j 分類と発火再判定（交叉検証）。

## 再現

```
node scan-dd.js selftest
node scan-dd.js 20000000        # ~3-5 min
python3 verify-dd.py 375 5013 52404 2781506 1156027 17216060 12404542 19181152 19997561 4406985 9218503
python3 analysis.py 0           # constants + gamma
python3 analysis.py 20000000    # candidate scan + recheck
```

## エピステミック表

| 主張 | 状態 |
|---|---|
| BAD_s 反例 j=2781506（s_max ≥ sForm+1・witness 込み） | PROVED級（60桁区間） |
| DD 全域判定 j ≤ 2×10⁷（発火・cover・gap・η/s₁） | PROVED級（certified 1e-27 vs 閾値 1e-26・曖昧 0） |
| s_max(2781506) の厳密値 | 未確定（tail 中間帯未検証・次課題1） |
| γ ≈ 0.9399・発火バンド・対数則 0.39 | COMPUTED + 一次漸近説明（4/4・0 偽陽性・全称ではない） |
| birth-cover min margin 減少傾向 | COMPUTED 観察（監視継続） |
| 11×11 空盤 | UNKNOWN 不変・verdicts 不消費 |
