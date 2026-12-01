# 単項 hyperoval 指数センサス q=8192 / q=16384（2026-12-01）

K1488（q=2048/4096）の直接延長。K1482 slope-injectivity 補題ベースの
全指数センサスを h=13・h=14 に適用し、帰属を既知構成（translation・Segre・
Glynn）の六変換閉包と両方向で照合した。

- 結果: **q=8192 は 51 指数（beyond-classical なし・h=11 に続く）**、
  **q=16384 は 15 指数（conjecture E (K1486) の h=14 検証成立・translation のみ）**
- 手法・検証: PROOF.md 参照。実装は K1488 kit の census_a.js/census_b.js を
  多項式引数のみ変更（canary 回帰 5 件すべて出版表と一致・両実装 2 走 byte 同一・
  第3チャンネル bad=0）
- 帰属: attribution_h13.js / attribution_h14.js（q−1 上の純整数論）

再現: `sh run_all.sh`（node 必要・全体で 1 分強）。

## h=15 (q=32768) 追記（同日）

q=32768 は **39 指数** = translation 21 (N(15)) + Segre 6 + Glynn 12。
beyond-classical なし・両方向精確一致。h=5..15 全偶奇で known-only が
計算機検証済み。実行は census 1 回ずつ分割で（300 秒上限）。

## h=16 (q=65536) 追記（同日・チャンク分割）

q=65536 は **21 指数 = translation のみ** で **K1486 予想E の h=16 検証成立**
(N(16)=21・両方向精確)。300 秒上限のため d レンジ 8 チャンク分割で実行
（`census_a_r.js`/`census_b_r.js`・全 16 チャンク 2 走 byte 同一・A/B 一致・
stage 総和 65,535 = q−1）。h=5..16 全偶奇で census = 既知構成六変換閉包。

## translation 軌道の精度監査追記（同日・K1493）

帰属で使う六変換閉包の算術精度を監査し、**double `a*b % n` は
n ≥ 2^26.5 (h ≥ 27) から丸め誤差**（実測: double 版 h=28 で偽サイズ 5/8 を
報告）を特定。`bigint_translation_check.js`（BigInt 正確算術）で
**h=5..40 全偶奇の軌道構造・N(h) 公式を ALL_OK 検証**（K1486 の h=28→33・
h=30→21 出版値も正確に再確認）。K1493 参照。**n > 2^26 の整数論計算は
今後 BigInt 必須**（本 kit の帰属計算は n ≤ 65535 で影響なし）。

## 軌道構造定理の全称証明収録（同日・K1494）

`proof_translation_orbit_theorem.md` が K1486/K1493 の軌道構造・N(h) 公式を
**全 h ≥ 3・偶奇無関係で初等的に全称証明**（補題 A: −1 ∉ ⟨2⟩・補題 B/C:
2 べきの和・六変換値の完全分類 → 固定点解析）。`proof_check.js` が補題と
定理帰結を h=3..40 で BigInt 機械確認 ALL_OK（`out/proof_check.txt`）。

## 古典族の合流パターンとセンサスサイズ公式（同日・K1495）

`glynn_merge_scan.js` が奇数 h=5..31 で Segre(6)・Glynn(σ+γ)・Glynn(3σ+4)
の閉包の合流を BigInt 完全分類（`out/glynn_merge_scan.txt`）。h≥11 は
3 族ともサイズ 6・完全分離 (union 18)、h=5/7 は −1 の立方根 (位数3元固定点)
によるサイズ 2、h=9 は Glynn 2 式の合流。**|census| = N(h) + U(h)**
(U(5)=2, U(7)=8, U(9)=12, 偶数 h=0, 奇数 h≥11 は 18) が既知センサス
h=5..16 と全件精確一致。closure(6) サイズ<6 ⟺ h=5、σ+γ の位数3元固定 ⟺ h=7
は初等的に全称証明済み (K1495 PROOF 節)。
