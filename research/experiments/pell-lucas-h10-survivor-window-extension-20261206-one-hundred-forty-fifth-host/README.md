# Pell–Lucas 交叉 H=10: 還元窓の拡大 n > 10^22 ∧ m > 10^24（145th host）

K1725（144th host）が {1,2,5} Pell 交叉 H=10 一意性予想の追加解を
n, m > 10^15 に還元したのを受け、survivor class 掃討の窓を
**n 側 10^15 → 10^22（10^7 倍）・m 側 10^15 → 10^24（10^9 倍）**に拡大した。
使用したのはメモリ効率化（Uint32Array ワード表現・8〜16B/class）と
greedy 法順序（ピーク class 数を激減させ最終 survivor 集合は順序非依存）で、
144th の BigInt オブジェクト配列実装のままでは到達できなかった範囲である。

## 主張（機械検証済みの帰結）

1. **還元の強化**: {1,2,5} Pell 交叉（H = u₁²+1 ∧ u₂² = 2(u₁²−1) ∧ u₅² = 5(u₁²−4)）の
   追加解（既知解 n = m = 1 以外の解）は **n > 10^22 かつ m > 10^24** を満たす。
2. **毒入り class 内の追加解の下界**: 追加解がさらに class 1
   （n ≡ 1 mod Λ_A(300) / m ≡ 1 mod Λ_B(300)）に属するなら
   **n > Λ_A(300) = 4,133,693,270,029,798,055,180,617,617,600 ≈ 4.13×10^30**・
   **m > Λ_B(300) = 57,551,453,370,024,962,851,683,612,432,000 ≈ 5.75×10^31**。
3. **H=10 一意性そのものは UNKNOWN のまま**（予想として維持）。
   個数公式 2(m−10)（K1724/K1725）の有効範囲は
   11 ≤ m ≤ 2·(3+2√2)^{10^22+1} に自動拡大される（K1725 と同一の議論・L3 は u₁ > 3 で適用）。

## 還元の論法（144th からの継承・明示化）

survivor class は法 M ∈ [2,300] の合同条件「x_a mod M ∈ imG_M」（n 側）を
すべて通過する a の class（mod Λ_A(300)）であり、窓付き掃引
（children = s + t·Λ、rep ≤ W、ancestor–descendant 展開）で
rep ≤ W の survivor を過不足なく列挙する。Λ > W なので、
追加解 n ≤ W なら n = rep そのもの（n mod Λ = n）。
ゆえに rep ≥ 2 の各 survivor を**数として**法 M > 300 で撃殺
（x_r mod M ∉ imG_M）すれば、n ≤ W に追加解は存在しない。
class 1（n ≡ 1 mod Λ）は障害補題により毒入り（x_n ≡ x₁ = 3 が
5·(3²−4) = 25 = 5² の厳密解 witness で全法を通過）なので撃殺できず、
class 1 内の追加解は n ≥ 1 + Λ > 4.13×10^30 に追いやられる。

## 本番結果

| | n 側 | m 側 |
|---|---|---|
| 窓 W | 10^22 | 10^24 |
| survivor 数（class 1 含む） | 580,087 | 549,578 |
| rep ≥ 2 の最小 survivor | 41,088,919,836,444,479 | 104,222,951,776,944,001 |
| ピーク class 数 | 8,552,516 | 10,668,672 |
| 撃殺に使った法の範囲 | M ∈ [311, 422]（12 法） | M ∈ [311, 353]（7 法） |
| 撃殺数 / 未撃殺数 | 580,086 / **0** | 549,577 / **0** |

最多撃殺法: n 側 M=311（290,317 件）・M=331（242,822 件）。
全 survivor は基礎 299 法を通過（passAll 両側 true・違反 0）、
全 kill は行列指数演算による直接再計算で再検証（killsOk 両側 true・違反 0）。
障害補題は M ≤ 2000 の全法で class 1 が通過することを機械検証済み
（kill 証明書の poison フィールド）。

## greedy 法順序（本実験の構造的改善）

法の処理順を「survivor 密度 d_M（フィルタ通過率）と Λ 増分の積
f_M·d_M が最小の法から」選ぶ greedy にすると、最終 survivor 集合は
全法の交わりなので**順序に依存しない**（K=300 W=10^15 で自然順・greedy 両方
survivor {1}・K=120 自然順フルは 144th 出版値と完全一致で交叉検証）。
一方でピーク class 数は W=10^15 で n 側 933,120 → 1,920・
m 側 404,352 → 185 に激減し、10^22/10^24 到達を可能にした。

## 検証スタック

- **決定性**: 本番スキャン 2 回実行は byte 同一（異なるのは wall-clock の
  elapsed_ms のみ）。Python 独立実装も同一入力で同一出力。
- **JS verify モード**（h10win_kill.js verify）: 全 survivor が基礎 299 法を
  通過、全 kill を周期テーブルと独立な直接反復で再検証、class 1 の毒入りを
  直接反復で確認。両側 PASS（output/verify_*.json）。
- **Python 独立実装**（independent_scan.py・数学的記述のみから再実装）:
  K=120 フル（10,368/33,696 class・144th 出版値と一致）・
  K=300 W=10^15 自然順（survivor {1}・144th 出版値と一致）・
  K=300 W=10^18 greedy（JS と survivor/Λ/greedy 順すべて一致）・
  **K=300 W=10^22 n 側本番設定（JS と完全一致・survivors=580,087）**・
  **K=300 W=10^24 m 側本番設定（JS と完全一致・survivors=549,578）**。
- **Python 独立検証**（independent_verify.py）: 両側で
  passAll・killsOk・サンプル直接二進累乗（各 20,000 件）・poisonOk すべて true。
- **ワード幅交叉検証**: 64bit 固定版（h10win_scan.js）と
  動的ワード幅版（h10win_scanw.js）が W=10^18 で完全一致。
- **負の対照 4 種、全部発火**（output/controls_summary.json）:
  (a) フィルタ改ざん（x₁ 種 3→4）→ survivor 集合が 10,368 → 41,472 に変化し
  出版値との対称差 31,104 で検出。
  (b) 窓境界: W = 最小 survivor − 1 でその survivor が消え
  （W−1 で survivor は class 1 のみ）、W = 最小でちょうど 1 個追加。
  本番 W=10^22 集合との prefix 性も一致。
  (c) kill 改ざん（撃殺法 M を基礎法 299 にすり替え）→ verify が FAIL
  （違反: x_r mod 299 = 3 は imG に属す）。
  (d) 偽 survivor 注入（実 survivor + 2）→ verify が FAIL（M=61 で違反）。

## 範囲と限界

- **n, m の 10^22/10^24 超は未解決（UNKNOWN）**。H=10 一意性は予想のまま。
  拡大の壁はメモリ: n 側 W=10^23・m 側 W=10^25 は本環境で OOM（exit 137）。
  さらなる拡大には survivor のストリーミング書き出し・外部ソートが必要。
- 障害補題により、法をどこまで増やしても毒入り class 1 は残る
  （M ≤ 2000 で機械確認済み）。合同法単独では一意性を証明できない。
- 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・
  全 closure class（12643/13758/14103/16513）は全時点 UNKNOWN。
  verdict 不消費。途中結果から勝敗を断定しない。
- check.py/build.py は sandbox 非実行（repo 慣例通り、SCHEMA.md への手動準拠で開示）。

## ファイル

- `scripts/h10win_scanw.js`: 動的ワード幅スキャナ（主実装・本番使用）。
- `scripts/h10win_scan.js`: 64bit 固定版スキャナ（ワード幅交叉検証用）。
- `scripts/h10win_kill.js`: kill witness 検索 + verify モード。
- `scripts/independent_scan.py`: Python 独立スキャン実装。
- `scripts/independent_verify.py`: Python 独立検証。
- `output/certificate_w1e22_w1e24.json`: コンパクト証明書。
  大型成果物（survivor リスト込み本番出力 16MB 級・kill 証明書 20MB 級・
  survivor 順 M 配列 2.7〜2.9MB）はサイズ制約で repo 未収録だが
  sha256 を pin してあり、下記コマンドで秒〜分単位の決定的再生成で検証できる。
- `output/verify_n_w1e22.json` / `output/verify_m_w1e24.json`: JS verify 結果。
- `output/pyverify_n_w1e22.json` / `output/pyverify_m_w1e24.json`: Python 独立検証結果。
- `output/controls_summary.json`: 負の対照 4 種の結果。
- `MANIFEST-sha256`: 一式の sha256 正本（自ファイルを除く）。

## 再現コマンド

```
node scripts/h10win_scanw.js n greedy 300 10000000000000000000000 out_n.json
node scripts/h10win_scanw.js m greedy 300 1000000000000000000000000 out_m.json
node scripts/h10win_kill.js kill n 422 out_n.json kill_n.json
node scripts/h10win_kill.js kill m 353 out_m.json kill_m.json
node scripts/h10win_kill.js verify n out_n.json kill_n.json v_n.json
node scripts/h10win_kill.js verify m out_m.json kill_m.json v_m.json
python3 scripts/independent_scan.py n greedy 300 10000000000000000000000 py_n.json
python3 scripts/independent_scan.py m greedy 300 1000000000000000000000000 py_m.json
python3 scripts/independent_verify.py n out_n.json kill_n.json 20000 pv_n.json
python3 scripts/independent_verify.py m out_m.json kill_m.json 20000 pv_m.json
```

生成環境: 145th host（数学レーン・2026-12-06）。143rd host は同時刻に
検証キットレーン（kit 4〜6・138th kit 2/3 の第二ホスト検証）で並走しており、
パス重複なし（本実験の全パスは pell-lucas-h10-survivor-window-extension-* のみ）。
