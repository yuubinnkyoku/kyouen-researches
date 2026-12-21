# K1439 宣言: hyperoval 切断の統一閾値 u(S)=|H∩ℓ∞| (T6) と構成的シャープネス (T7) — 事前登録表つき

- 日時: 2026-11-29 (UTC)
- 宣言時 HEAD pin: `9d7b9b1a430f43f074d66eca3c12d34da827ae9b` (push 直前に再取得・下記「競合条項」参照)
- 実験 dir (kit 予定): `research/experiments/ag2q-hinf-unified-threshold-sharpness-20261129/`
- K番号: K1439 は仮番号 (統合時 main の番号と衝突したら再採番)
- 決定性: probe は乱数・seed 不使用の完全決定的実装。SEED=73003 は規約継続の
  名目のみで実験に使われない。**実行順序の開示: 公式出力は宣言 push に先行して
  取得済み** (K1437/K1438 と同じ開示形式。出力は決定的で seed 非依存)。

## 主張 (事前登録)

1. **T6 [PROVEN・全称・初等]**: PG(2,q), q 偶数、hyperoval H、チャート ℓ∞、
   hinf=|H∩ℓ∞|∈{0,2}、S ⊆ H∖ℓ∞, |S|=t に対し、t ≥ (q+2−hinf)/2 + 1 なら
   u(S) = hinf。特に **hinf=2 では t ≥ q/2+1 で十分 (K1437 T2 の仮定
   t ≥ q/2+2 を hinf=2 で 1 だけ改善)**、hinf=0 では t ≥ q/2+2 (T2 を回収)。
   証明: d∉H 方向のアフィン secant は H∖ℓ∞ の q+2−hinf 点を 2 点ずつ
   丁度分割 ((q+2−hinf)/2 本)。d 未決定 ⟹ 各 secant の S 点 ≤1 ⟹
   t ≤ (q+2−hinf)/2。対偶で T6。
2. **T7 [PROVEN・構成・全称]**: t₀=(q+2−hinf)/2, d*∈ℓ∞∖H。d* 方向の
   各 secant から 1 点ずつ選ぶ S は cap で u(S) ≥ hinf+1。閾値は改善不能。
   K1438 T5 を hinf=0 側で回収し、**K1438 残務「hinf=2 の場合の対応する
   最適性」を閉鎖** (hinf=2 では t ≥ q/2+1 が丁度)。
3. 有限検証 [EXHAUSTIVE]: q=8 (regular) / q=16 (regular, monomial σ=8,
   Lunelli-Sce) × (secant hinf=2, external hinf=0) の 8 パートで
   H∖ℓ∞ の全部分集合を完全列挙し T6 違反ゼロ・t=t₀ での T7 違反存在を確認。

## 事前登録表 (公式出力・宣言前取得済み・決定的)

| part | hinf | threshold | t≥threshold の u==hinf | viol@t₀ | witness u | max u (t=t₀) |
|---|---|---|---|---|---|---|
| q8-regular-secant | 2 | 5 | 93/93 | 70 | 6 | 6 |
| q8-regular-external | 0 | 6 | 386/386 | 198 | 1 | 2 |
| q16-regular-secant | 2 | 9 | 26333/26333 | 2790 | 10 | 10 |
| q16-regular-external | 0 | 10 | 106762/106762 | 8432 | 1 | 2 |
| q16-monomial8-secant | 2 | 9 | 26333/26333 | 2790 | 10 | 10 |
| q16-monomial8-external | 0 | 10 | 106762/106762 | 8432 | 1 | 2 |
| q16-lunellisce-secant | 2 | 9 | 26333/26333 | 3462 | 4 | 6 |
| q16-lunellisce-external | 0 | 10 | 106762/106762 | 8264 | 1 | 2 |

- 総 subset 数 1,312,234 (255 + 1023 + 6×(65535 or 262143))。
- regular と monomial8 の統計一致は Frobenius³∘座標交換による projective
  同値性と整合 (PROOF.md に解説)。
- **Lunelli-Sce は非正則 (円錐最大交点 8 < 17・機械証明) で、統計も regular
  と異なる (3462 vs 2790, 8264 vs 8432)。T6/T7 が非正則 hyperoval でも
  成立する完全列挙確認。**
- hinf=0 chart の t=9 (q/2+1) 違反 8,432/48,620 = 17.3% (regular) は
  K1438 の標本観測 (t=9 で違反あり・t=10 以上 0) と整合する精確値。
- 検証: 独立 Python verifier (別アルゴリズム: 方向別 secant バケット二重点
  検査・別 GF 実装・円錐テスト独立実装) 89/89 ALL_OK・2 走 byte 一致。
  probe 3 走 byte 一致。fresh_run.sh 約 55 秒で全再現。
- 開示済み開発バグ 2 件 (monomial 形の誤実装 → 12 候補機械検査で修正、
  T7 witness の非正規化 line key → 不可能値 u=q+1 で発覚し修正。
  PROOF.md §開示)。LS の D(f) 慣習は 12 候補機械解決。

## VOID 条項

- push 時の最新 main HEAD が本宣言の取得時 HEAD と異なっても、path
  (本実験 dir・本 log・K1439 item) が非重複なら宣言は有効。
- kit push 後の fetch-back が byte 一致しない場合は即時訂正 commit。
- 公式出力の再実行で byte 一致しない場合 (決定性の破れ) は宣言無効。

## 標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・全 closure class は全時点 UNKNOWN・verdict 不消費
