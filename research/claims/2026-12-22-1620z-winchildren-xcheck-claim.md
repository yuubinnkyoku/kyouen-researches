# claim (1620z): battery-era WIN children 4 + LOSS 1 の cross-host fresh-cold 再現 (78/78 PASS)

- status: CLOSED (2026-12-22, 1620z セッション。検証 kit として出版、
  以降の再実行は不要)
- 対象: 2026-12-22 出版の新規 STOP_FIRST_WIN WIN children 4 個
  (392668 / 547560 / 528105 / 547566) と bonus LOSS child 1 個
  (546529)。全て battery lane (1550z) 出版値。
- 手法: 別 host instance からの独立 fresh-cold 再現。two-impl
  (jsreplay.js gate 4 pass + third_impl.js A/B) プロトコル、engine は
  sha256 pin (845856175d3c... / 08ea958ff59c...)、各測定は独立
  fresh process (fresh 2^22 TT)。547566 は出版時と同じ @30M
  escalation を実施。
- 結果: compare_xcheck_1620z.py による 78 checks 78 PASS 0 FAIL。
  nodes / verdict / ttHits / ttOverwrites / quads / legal / A-B pair
  identity 全て出版値と一致。547566 の third @15M INDET (runlimit)
  → @30M WIN(1) clean も出版時の挙動と同一。k18cal bracket も
  node-exact / clean。
- 主張明: 本 claim が追加するのは cross-host determinism evidence の
  み。WIN children は adoption-pending scratch のまま、verdicts 不消費、
  adoption 判定は chain-owner (1550z) のみ。11x11 空盤は UNKNOWN。
- kit: research/experiments/n11-battery-winchildren-xcheck-1620z-20261222/
  (MANIFEST-sha256 30 file pin)
