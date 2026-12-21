# K1440 宣言: regular secant chart の max_u(t) 閉形式 (T1 還元 + T2 最小 sumset + C1)

- 日時: 2026-11-30 (UTC)
- 宣言時 main HEAD: 0e4b4a41 (2026-11-30T00:5xZ 時点・長期レーン k26/k27 scratch log。
  push 時に最新 main を再取得済み、パス非重複。競合・同時書き込みがあれば本宣言は無効として次回に回す)。
- K番号: K1440 は仮番号 (main 上の番号と衝突した場合は統合時に再採番)。
- 方式: publish-then-execute・branch/PR なし・高速レーン・GitHub API 出版のみ。
- **開示**: 官方出力は宣言前に取得済み (K1437/K1438/K1439 と同じ開示型)。
  全工程決定的・乱数不使用。SEED=73004 は規約継続の名目のみ (未使用)。
  出力 sha は下表に固定しており、kit 出版後に fetch-back で byte 照合する。

## 主張 (事前登録)

1. **T1 [PROVEN・全称]**: regular hyperoval (conic ∪ nucleus) 正規形
   H = {(t²,t,1)} ∪ {(1,0,0),(0,1,0)}、チャート z=0 (secant, hinf=2) で
   S ↔ T ⊆ GF(q) (パラメータ集合) のとき u(S) = q+2 − |T+T|。
2. **T2 [PROVEN・全称]** (Kneser 帰納法、文献新規性は主張しない):
   min{|T+T| : T ⊆ F₂^h, |T|=t} = 2^⌈log₂ t⌉ (1 ≤ t ≤ 2^h)。
3. **C1 [PROVEN・全称]**: regular × secant chart で
   **max_u(t) = q+2 − 2^⌈log₂ t⌉ (1 ≤ t ≤ q)**。
   系 C2: u(S) > hinf=2 が可能 ⟺ t ≤ q/2 (T6 領域では全 S が u=2)。
   系 C3: t₀ = q/2 での max_u = q/2+2 (q=16 で 10 = K1439 witness 値)。

## 事前登録表 (宣言前に測定済みの公式値・kit で byte 再現を検証)

- T1 還元検査 (機械・部分集合毎): q=4: 15/15, q=8: 255/255,
  q=16: 65535/65535 すべて 0 不一致。q=32 は t ≤ 7 の各 t の最大 witness で 0 不一致。
- C1 max_u 表:
  - q=4 secant: 5, 4, 2, 2
  - q=8 secant: 9, 8, 6, 6, 2, 2, 2, 2
  - q=16 secant: 17, 16, 14, 14, 10, 10, 10, 10, 2, 2, 2, 2, 2, 2, 2, 2
  - q=32 secant (t ≤ 7, C(32,7)=3,365,856 全列挙): 33, 32, 30, 30, 26, 26, 26
- T2 min|T+T|: h=2: 1,2,4,4 / h=3: 1,2,4,4,8,8,8,8 /
  h=4: 1,2,4,4,8,8,8,8,16,16,16,16,16,16,16,16 /
  h=5 (t ≤ 8): 1,2,4,4,8,8,8,8 — すべて 2^⌈log₂ t⌉。
  構成 A ∪ (x+B) は F₂^4・F₂^5 の全 t (2..2^h) で閉形式を達成。
- 外部バッテリ max_u 表 [EXHAUSTIVE] (新規データ、主張は有限観測のみ):
  - q=4 regular external: 5, 4, 2, 0, 0, 0
  - q=8 regular external: 9, 8, 6, 6, 2, 0, 0, 0, 0, 0
  - q=16 regular external: 17, 16, 14, 12, 10, 8, 6, 4, 2, 0, 0, …, 0
  - q=16 monomial σ=8 secant/external: regular と全表一致
  - q=16 Lunelli-Sce secant: 17, 16, 14, 14, 10, 10, **6, 6**, 2, 2, …, 2
    (t=7,8 で regular と相違 → 閉形式は hyperoval 依存)
  - q=16 Lunelli-Sce external: 17, 16, 14, **14**, 10, 8, 6, 4, 2, 0, …, 0
    (t=4 で regular と相違)
- 較正: K1439 出版 probe (sha 1a644a7d…) の 8 パート max_u 表を全て再現。
- 独立 Python verifier (桁ごと多項式環 GF・別ジオメトリ実装): **36 checks,
  予想 ALL_OK true / fail 0**。
- 出力 sha256 (2 走 byte 一致確認済み):
  - out/probe_k1440.json: 6a694ca3184a7bdac43f05e6457b1a2b993036543f1f72174c89dc170b5ea738
  - out/verify_k1440.json: b2f5b33025444e0b72b99fadfc2400029ee6f92850cec74b7c5672ea05409c8b

## 実行順序 (開示)

1. 宣言 (本log) を出版。
2. kit (probe_k1440.js + verify_k1440.py + PROOF.md + README.md + MANIFEST.md +
   fresh_run.sh + out/ 公式出力) を出版し fetch-back byte 照合。
3. 完了log + K1440 item + K1439 item (scope・残務の更新) を出版。

## VOID 条項

- 宣言時点の最新 main で K1440 が既に使用済み・または同一主張の item が
  既に存在する場合は再採番・重複確認の上で本宣言の番号部分のみ置き換える。
- 並走 session との push 競合・取得失敗時は無理に押し進めず記録して次回へ。
- 有限表は K1439 出版 probe に依存する較正 (V7) を除き self-contained。

## 11×11 関連

- 標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何の
  bookkeeping のみ)。
