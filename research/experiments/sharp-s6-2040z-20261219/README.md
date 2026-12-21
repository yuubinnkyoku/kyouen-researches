# sharp-s6 kit (fast lane s11, 2040z session, 2026-12-19)

K2680 (SHARP-core, s 偶数 >= 18) の前提を s 偶数 >= 6 に緩和した証明の kit。
証明本文は `proof.md`。claim: `research/claims/2026-12-19-2040z-sharp-s6-claim.md`。
knowledge item: K2681。

## 内容

- `proof.md` — 手証明 (s >= 8 群と s = 6 の差分ケース解析) + 機械検証まとめ。
  s >= 18 の使用箇所の全数監査表つき。
- `scripts/model.js` — 1930z kit から verbatim (sha256 0819e248a382b756b9be44134e58a3d2ad1a6c9892adb048cffe6c64fa0edd72)。
  rung_coords / model_points / WD_core (extreme-pair box) / mags / box5。
- `scripts/sharp_s6.js` — 検証器 (Node.js、標準ライブラリのみ、依存なし)。
  全 spot 計算は BigInt 厳密、trig 端点チェックは有理数厳密
  (pi ∈ [333/106, 22/7]、交代級数の剰余評価)。
- `outputs/` — 各モードの実行結果 (下表)。
- `inputs/` — 1930z kit 出力との交差検証ダイジェスト (FNV-1a 検証済み)。
- `MANIFEST-sha256.txt` — 全ファイルの sha256。

## モードと使い方

```
node sharp_s6.js trig                              # 40 端点チェック (s=6 群 T1/T3、s>=8 群 T2)
node sharp_s6.js family 120                        # 整数 t=4..120、s 偶数 >= 6 の 60 spot
node sharp_s6.js rational 6 60 6 1000              # B<=6, A<=60 (1930z と同一ドメイン、94 spot)
node sharp_s6.js rational 30 130 6 16              # 新ドメイン 526 spot (s=6..16)
node sharp_s6.js s24probe 24                       # s ∈ {2,4} 探査 190 spot
node sharp_s6.js c0orbits                          # s=6 C0 候補 15 部分集合の float グリッド検証
node sharp_s6.js xcheck <pub.json> <mine.json> <kind>   # 1930z 出力との照合
```

## 出力と結果

| ファイル | モード | 結果 |
|---|---|---|
| trig-s6.json | trig | 40 check allOK (T1a-T1i, T3a-T3l, T2a-T2s, T2f-T2p) |
| family-t120.json | family 120 | 60/60 で D = D(T)、等号 4 集合、minV > D、LAW |
| rational-B6-A60.json | rational 6 60 6 1000 | 94/94 で D = D(T) (1930z 同一ドメイン) |
| rational-newdomain-B30-A130-digest.json | rational 30 130 6 16 | 526/526 で D = D(T) (s=6:180, 8:131, 10:84, 12:59, 14:41, 16:31)。行ダイジェスト + 完全出力の sha256/FNV (決定的再生成可) |
| s24-probe-digest.json | s24probe 24 | s=2: 0/67、s=4: 60/123 のみ D = D(T) (130 反例)。行ダイジェスト + 完全出力の sha256/FNV |
| c0orbits-s6.json | c0orbits | 15 部分集合すべて box > Δ (min margin/Δ = 0.2347)、恒等式誤差 <= 1e-15 |

決定性: 全モード 2 回実行でバイト一致。2 つの digest は完全出力
(295KB / 101KB) の sha256 と FNV-1a を記録しており、公開コマンドの
再実行で byte 単位検証できる (kit サイズ制約のため完全出力本体は
digest で代替)。

## 前提知識との関係

- K2680 (sharp-core-1930z-20261219): 本 kit はその証明の s >= 6 拡張。
  model.js は同 kit から verbatim。family/rational の 1930z 出力との
  交差検証済み (整数欄全一致、margin は本 kit が k >= 79 の double
  オーバーフロー行を BigInt スケール除算で補完)。
- K2679 (FAM/LAW/TOP3)、K2678 (V-EXCL)、K2649 (phi/pi 無理性):
  いずれも s 偶数 >= 6 で既に有効 (K2679 FAM は s >= 6 で記述済み)。

## 制約 (慣例開示)

- repo checkout なし (check.py / build.py 未実施)。
- 手証明の形式検証 (Lean 等) 未実施。
- float は s・e・φ の定義値計算・スペクトル照合・c0orbits グリッドのみに
  使用し、D・box・等号判定・trig check は厳密 BigInt/有理数。
