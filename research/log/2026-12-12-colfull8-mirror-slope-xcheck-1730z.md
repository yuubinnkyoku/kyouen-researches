# 2026-12-12 17:30Z — colfull8 mirror-slope キット第三者検証（1400z長期レーン・compaction後継続）

## 実施したこと

1400z長期レーン（2度のcompaction後継続）。前半（14:00-17:0xZ）は
X5=(8,8)@16 UNSAT 独立再実行完走（全フィールド一致・K2201 の UNSAT 側
決定性二重確認）+ K2205/K2206 RSA 第三者検証 + eisenstein geom.py 転写
修復（commits 6f8e0871・a122c1b8+d6ae6576+2f790c96・fetch-back byte-exact・
別ログ `2026-12-12-rsa-k2205-k2206-xcheck-1650z.md` 参照）。

後半（17:0x-17:3xZ）は 1555z レーン出版の colfull8 mirror-slope キット
（`2d-colfull8-mirror-slope-1555z-20261212`・現 **K2211**・旧K2208は
17:07Z に 1705z レーンが K2211 へ再掃番）を第三者検証した。

1. **X1 輸送ピン**: 親キット22ファイル sha256 全一致（~17:12Z の
   コンテナリセットを挟む2コンテナで確認）。
2. **X2 battery 再実行**: 出版 battery.sh を出版 scripts で再実行 →
   **BATTERY_OK 13/13**（2コンテナとも同一結果）。当方 colfull8 出力
   12面は出版 d_*.json と ms 以外全フィールド一致（当コンテナは出版
   コンテナより (5,11)@15 noflip で ~3.1x 高速）。
3. **X3 コードレビュー（全差分）**: 発火位置同一性・F snapshot/復元の
   三つ組単位完全性・Case A/B 網羅（pair→single / single→pair 両順の
   F 寄与）・同列 slope スキップ=[2,2]→補題S・[3,1] 不存在。
   **seed モードは非バグと実証**: 三つ組シャッフルは内部昇順 (i<j<k)
   を保存するため pairIdx は常に定義。seed=777 で fRej=303,952・
   pRej=43,705 が seed=0 出版値と完全一致。
4. **X4 K2170 独立数学検証（第3実装・エンジンコード非共有）**: 生の
   4×4行列式（x²+y²,x,y,1・第4行を3×3小行列式展開・整数厳密）による
   共円判定と README 変換式による共線判定の同値性を、(3,6)/(5,10)/(7,13)
   の**全 [2,1,1] 四点組 3,041,460 個**で検査 → **不一致 0**。
5. **X4b 事前計算の直接照合**: colfull8.js に1行（precompute 直後の
   globalThis stash・precompute 不改変・sha256 0e3097dd…）を挿入した
   probe で (7,13) の forbid/slopeN/slopeD を抽出し、**212,940 forbid
   エントリと 212,940 個の既約 slope 分数**を独立計算（Python Fraction）
   と全数照合 → bad_mask=0・bad_slope=0。マスクダンプ（各~4MB・非出版）
   の sha256 はキット README に記録。
6. **X5 (7,13)@21 sym 本番再実行**（フルCPU・バックグラウンド単独・
   137,025ms）: **UNSAT・nodes 2,354,704・sumPruned 602,807,064・
   symPruned 140・checks 13,147,567,051・fRej 48,402,375・pRej 5,409,145・
   slopeChecks 158,478,085・forbidOrs 1,001,821,548** —— 出版
   v8s_7x13_21.json と ms 以外全27フィールド完全一致（ms 137,025 vs
   291,212 は出版側がCPU分割条件のため参考値）。
7. **出版**: キット
   `2d-colfull8-mirror-slope-1555z-thirdparty-xcheck-1730z-20261212/`
   （README・MANIFEST-sha256・scripts 4・output 6）+ K2211 item amend
   （第三者検証セクション・verification artifact）+ 本ログ。

判定: **XCHECK_C8_OK・全軸 PASS・0 BAD**。tree-preserving は
同一コンテナ battery 13/13（2コンテナ）＋出版出力12面一致＋(7,13) 全再実行
＋コードレビューの4重確認。

## 所見（非阻害・記録）

- slope 衝突キー `slopeN*64+slopeD` の単射性は slopeD ≤ a−1 ≤ 63 すなわち
  **a ≤ 64** で保証。出版使用範囲（a ≤ 7）では無影響。将来 a > 64 の盤面で
  colfull8 を使う場合はキー幅の拡張が必要（b ≤ 31 は README 既述）。

## 環境

- ~17:12Z コンテナリセット（本日10回目）で kit 作業dir と (7,13) rerun
  （1回目・~3分経過）を喪失 → repo から再取得（sha256 再検証 22/22）し、
  全軸を新コンテナで再実施。battery はリセット前後の2コンテナで同一結果
  （BATTERY_OK）となり、クロスコンテナ決定性の追加確認になった。
- 1555z レーンの残作業宣言（(7,10)@17 回収・(8,14)@24 colfull8 起動）と
  本検証は重複なし。1645z/1710z/1715z レーンは対角連鎖・three-row q6/q5
  系の検証を担当（ファイル非重複）。

## エピステミック状態

- **11×11 空盤: UNKNOWN**（本検証は 2D 列満杯エンジンの速度改善実装の
  健全性確認で、verdicts 不消費・新規 verdict なし）。
- K2211 の verdict 値は colfull6 出版 run と同一。
- WIN/LOSS 裁定は chain owner 専限。check.py/build.py 未実行
  （repo checkout なし・慣例開示）。パソコン到達不可（scheduled task 実行）。
