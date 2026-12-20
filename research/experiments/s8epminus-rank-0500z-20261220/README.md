# s=8 ep<0 q0 rank 全称決定 (fast lane s11, 0500z, 2026-12-20)

定理 R16-18-UNIV: s=8, ep<0 (φ ∈ (π/17, π/16)) の model_points(5,A,B) 22 点盤面で、
box_q0 未満の達成 box 値は 17 形式 (15 常時 + candA/crossF 条件付き) に完全決定され、
rank(box_q0) ∈ {16,17,18} は φ と 2 交差 (t₁ ≈ 5.174450, t₃ ≈ 5.235481) の比較で決まる。
全区間 BigInt 認証 fail 0。詳細は proof.md。

## ファイル

- `model.js` — 盤面生成 (0330z R89-UNIV と同一)。
- `s8core.js` — 区間演算コア (2^256 scaled BigInt, Maclaurin 剰余, F4 体演算, exprMagAtPoint)。
- `s8cert.js` — 全検証器 (selftest / polyid / enum / sweep / certify モード)。
- `xcheck.js` — 独立 float 検証器 (X1-X6)。s8cert.js に依存しない別経路。
- `tstar8.js` — addendum (T1/T3-IRR, T6-COINCIDENCE, P2-FACT): 交差 7 本の整数多項式化、
  有理根除外、厳密二分、gcd による t6 同一根証明。
- `addendum-tstar8.md` — addendum 証明メモ。
- `outputs/s8-enum.json`, `outputs/s8-sweep.json`, `outputs/s8-certify.json`, `outputs/s8-xcheck.json`,
  `outputs/s8-tstar8.json` — 実行結果。
- `proof.md` — 証明メモ。
- `MANIFEST-sha256.txt` — 全ファイル sha256。

## 再現手順 (Node.js 20+, 依存なし)

```bash
node s8cert.js selftest   # コア区間演算のセルフテスト
node s8cert.js polyid     # 58 恒等式 (spot (26,5) 整数形)
node s8cert.js enum 40    # B=40 166 spot 完全列挙 (rank 16/17/18, below-set 3 種)
node s8cert.js sweep 60   # B=60 360 spot 族達成検査
node s8cert.js certify    # 全区間認証 (~18 s, fail 0 期待)
node xcheck.js            # 独立 float 検証 X1-X6 (ALL PASS 期待)
node tstar8.js            # addendum: 交差多項式・有理根除外・厳密二分・t6 同一根 (allOK 期待)
```

実行時間の目安: selftest/polyid 秒単位、enum 40 ~1 分、sweep 60 ~2 分、certify ~18 s、
xcheck ~10 s。certify は決定的 (2 回実行で elapsedMs 以外 byte 一致)。

## 主な数値

- 交差 (t = cot φ, float 参考値): t₁ ≈ 5.174450 (candA×boxq0), t₃ ≈ 5.235481 (crossF×boxq0),
  t₂ ≈ 5.230445 (far×apex2), t₄ ≈ 5.242821 (Gg6×candA), t₅ ≈ 5.331235 (Gg6×crossF),
  t₆ ≈ 5.340987 (sr1×candA / sr2×Ef8, 同一根候補)。
- rank 相位: 16 (t₁ < t < 16/... 系: φ₁ < φ < π/16), 17 (φ₃ < φ < φ₁), 18 (π/17 < φ < φ₃)。
- 達成値総数: 全 φ で 45 (不変)。
- certify: 58 条件 × 6,526 型 + 396 ACH + 75 不等式, 428,114 ノード, fail 0。
