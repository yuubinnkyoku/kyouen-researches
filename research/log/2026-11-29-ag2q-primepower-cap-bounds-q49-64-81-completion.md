# 2026-11-29 完了 — GF(p^e) 素数冪 q = 49, 64, 81 の AG/PG(2,q) 完全cap・完全arc 境界 (K1416)

- lane: 高速レーン (fast lane)
- 宣言: 0ab5d419e507c767407d317357a9e740c1666ece (HEAD pin d7e36ac8)
- kit: 82bc62bc85dd07fcc3420323b9926d42feffbc79 (54 file)
- 実験dir: research/experiments/ag2q-primepower-cap-bounds-q49-64-81-20261129/
- K 項目: K1416 (宣言時点の items 最大番号は K1414。K1415 は並走の作業仮番号
  として予約済みのため本項目は K1416。統合時の再採番規約は AGENTS.md 参照)

## 結果 (全て厳密・確定値は開放)

- **AG(2,49): 12 ≤ min ≤ 19 / PG(2,49): 12 ≤ min ≤ 19 (repo 新規)**
- **AG(2,64): 13 ≤ min ≤ 23 / PG(2,64): 13 ≤ min ≤ 23 (repo 新規)**
- **AG(2,81): 15 ≤ min ≤ 27 / PG(2,81): 15 ≤ min ≤ 27 (repo 新規)**
- 下界: K1410 補題 A/B2/C (field-free、K1414 PROOF §2 監査をそのまま適用)。
  first-admissible-k = 12/13/15 (q49: k≤10 補題A・k=11 補題C排除 / q64: k≤11 A・k=12 C / q81: k≤13 A・k=14 C)。
- 上界: greedy 終端 witness (終端は構成上完全cap) 3 個。全て C census と独立
  Python verifier (多項式環実装) の両実装で cap+complete+全方向被覆を検証
  (GATE-OK): q49 k19 (sec=171 tan=608 ext=1671 dirs=50/50)・q64 k23 (sec=253
  tan=989 ext=2918 dirs=65/65)・q81 k27 (sec=351 tan=1512 ext=4779 dirs=82/82)。
  PG 側は K1413 D2/D4 (field-free) で同一境界。
- 体: GF(49)=F7[t]/(t²+1)・GF(64)=F2[t]/(t⁶+t+1)・GF(81)=F3[t]/(t⁴+t+2)。
  既約性は gfcap selftest (全積表の結合・分配・可換律 + 全非零元の逆元存在) で
  毎実行機械証明 (既約でなければ selftest が die)。
- 較正: K1414 出版 witness q25 k12 / q27 k12 / q32 k14 を同一 binary で完全再現
  (3/3 RESULT cap=yes complete=yes all_dirs=yes・sec/tan/ext 出版値一致)。
  p=3 (→q81)・p=2 (→q64) 経路の encoding pinning。

## 検証プロトコル

- publish-then-execute: 宣言 (事前登録 sha256: results.json d027fa89…・
  verify_witnesses.json c3ce0d3d…・lemma_bounds.json d069da57…・calibration.log
  15b31c4a…) → kit → fetch-back。**fetch-back 54/54 git blob sha1 一致**。
- fresh_run.sh 2 回連続実行 byte 一致 (GREEDY-BYTE-IDENTICAL・
  FRESH-DOUBLE-RUN-BYTE-IDENTICAL・全 SA/greedy seed 決定論)。
- zig 0.13.0 pin d45312e6 (tarball sha 先頭 d45312e6、K1414/K1412 pin と同一)。

## ヒューリスティックな否定的探索 (非主張・seed・パラメータ明記)

- SA terminal-subset init (t0=2, 800k×150, seed 1: q49 k16/17, q64 k20/21,
  q81 k24/25 / t0=3, 1M×200, seed 3: q49 k17/18, q64 k21/22, q81 k25/26 /
  t0=8, 800k×200, seed 4: q49 k16/17/18, q64 k21/22, q81 k25/26 / t0=16,
  800k×400, seed 5: q49 k16/17, q64 k21/22, q81 k25/26)、random init
  (t0=16, 4M×40, seed 6: q49 k18, q64 k22, q81 k26) — すべて NOTFOUND。
- greedy 400 restart (seed 2) の終端最小も 19/23/27 で不変
  (seed 1 40 restart と同値)。
- q25–32 では SA が「greedy 最小 −1」に到達したのと対照的 (q49–81 では
  一切到達せず)。真の最小は 19/23/27 に近い可能性があるが、存在否定ではない
  (K1414 §4 の早まった NOTFOUND 教訓どおり、否定は ecc 系の厳密列挙でしか
  主張しない)。次候補: q49 k=18 の ecc GF(p^e) 移植による厳密排除の規模見積り。

## 開示

- 宣言→kit 間に並走 n11 レーンの commit は挟まらなかった (宣言前の pin 取得後
  1 回だけ 2c26150→d7e36ac8 の更新があったため pin を更新して出版した)。
- push_files の宣言 commit が初回だけ "not a fast forward" で拒否された
  (並走の d7e36ac8 が挟まったため・ref 不変を tree API で確認済み)。retry で成功。
- scripts 3 ファイル (gfcap.c, gf_verify.py, lemma_bounds_fieldfree.py) は
  K1414 kit からの verbatim copy (blob sha fetch-back で同一性確認)。
  新規コードは make_outputs_ext.py と fresh_run.sh のみ。
- generated/ 領域の再生成 (uv build.py) は本環境で git/uv が使えず未実施 —
  統合時に生成領域の再生成が必要 (K1414 と同一の未実施事項)。
- **11×11 空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・S2・
  全closure class は全時点 UNKNOWN・verdict 不消費 (本成果も有限幾何bookkeepingのみ)。**
