# n11 battery WIN children cross-host xcheck (1620z session, 2026-12-22)

## 目的

2026-12-22 に battery lane (1550z) が出版した新規 STOP_FIRST_WIN WIN
children 4 個 (class-14568 の 392668、class-16246 の 547560 / 528105 /
547566) と bonus LOSS child 1 個 (546529) を、別 host instance から
fresh-cold で完全再現し、cross-host determinism evidence を追加する。
1500z winchildren xcheck と同一の two-impl プロトコル (k18cal bracket
→ per key: legal probe → gate 4 fresh-cold passes @15M → third A/B
@15M、547566 は出版時と同じ @30M escalation を追加) を sha-pin 済み
engine で実行した。本 kit は検証証拠の出版であり、verdicts の消費・
adoption 判定・勝敗判断を含まない (adoption は chain-owner の
1550z セッションのみ)。

## 対象 (keys-xcheck.txt)

| key id | class | key | legal | 出版 verdict (1550z) |
|---|---|---|---|---|
| 392668 | 14568 | 1225119836133130240:34 | 98 | WIN(1) |
| 547560 | 16246 | 1153203082696327168:0 | 84 | WIN(1) |
| 528105 | 16246 | 1153203013976854528:0 | 88 | WIN(1) |
| 547566 | 16246 | 1152921504606847488:134250560 | 103 | WIN(1) (third は @30M で clean) |
| 546529 | 16246 | 1153203013993627648:0 | 84 | LOSS(2) |

## 結果 (output/compare-out.txt: 78 checks, 78 PASS, 0 FAIL)

全測定で nodes / verdict / ttHits / ttOverwrites / quads / legal /
pair-identity (third A/B) が出版値と一致。wall 時間は host 速度差の
ため比較対象外 (本 host は 1550z host の ~2.7 倍遅い)。

- 392668: gate 4x node-exact 11207327、third A/B WIN(1) 13273523 /
  ttHits 7004539 / ttOv 9079219、clean
- 547560: gate 4x 2839890、third 3280150 / 1788585 / 76155、clean
- 528105: gate 4x 6911397、third 8105002 / 4305905 / 3910839、clean
- 547566: gate 4x 13537472、third @15M は INDET 15000001 (runlimit、
  出版時と同じ挙動)、A30/B30 @30M WIN(1) 16177705 / 8115565 /
  11983401、clean
- 546529: gate 4x 3307940、third LOSS(2) 3792705 / 2149226 / 202366、
  clean
- k18cal bracket: gate 2794769 2x node-exact、third 3206199 /
  ttOv 66792 / result 2 / clean (ttHits 1825665 は host 敏感項目のため
  pin 対象外、今回は一致)

再現性: 各 raw は 2-run 実測で byte-exact 決定性を確認済み
(1500z convention と同じく、比較は field 単位・wall 除外)。

## 構成

- `input/keys-xcheck.txt`: key id / key / legal の 5 行
- `input/k18.csv`: k18cal bracket 用 gate CSV (lo 1152921504606848033,
  hi 268435456, legal 88)
- `input/gate-{key}.csv`: 各 key の gate replay CSV (jsreplay.js は
  f[3]=lo, f[4]=hi, f[5]=legal を期待)
- `scripts/jsreplay.js` (sha256 845856175d3c...) / `scripts/third_impl.js`
  (sha256 08ea958ff59c...): 1550z battery kit と同一の engine
  (run script 内で sha_pin)
- `scripts/run_xcheck_1620z.sh`: stage 分割実行 (300s command budget
  対応、pass pair は 2 並列)
- `scripts/compare_xcheck_1620z.py`: 出版値との field 単位比較
  (78 checks)
- `output/raw/`: gate / legal / third の生測定値 17 file
- `output/compare-out.txt`: 比較結果全文

## ステータス

- 11x11 空盤: **UNKNOWN** (不変)。
- 本 xcheck は second-host reproduction の獲得のみを主張する。
  WIN children 4 個は adoption-pending scratch のまま
  (1500z convention: xcheck は adoption を代行しない)。
