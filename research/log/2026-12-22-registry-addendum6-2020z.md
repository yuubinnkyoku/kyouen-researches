# Log: 2020z session, 2026-12-22 — n11 registry addendum-6 (long-term lane)

## Scope

- addendum-5 (1720z, 18:43Z) 以降の registry 差分を正準 addendum-6
  として出版する。並走 battery lane の kit には手を触れない
  (29004 は 1750z-b、32892 は 1830z、34138 は 1915z 管理の
  in-flight)。
- 同一 session の前段成果: 32892/34138 stake kit の独立 xcheck
  (両方 all PASS・fresh-host k18cal 再現・commit 04b089fd27)。

## Baseline reconstruction (before building the delta)

- 公刊 8 input (0900z baseline 1,927 + addendum-1450z 66 + addendum2
  57 + addendum3-1650z 8 + addendum3-1720z 2 + addendum4 10 +
  addendum5 18 + 16246 costchild 4) から addendum-5 post-state を
  再構成: **2,082 pair-unique / 2,032 unique kids / 97 WIN / 0
  verdict conflicts** — claim 記載と完全一致 (4/4)。
- 29828 closure CSV (3 rows) を加えると 2,085 / 2,035 / 98。

## Delta (31 rows, all hard-gated in the builder)

1. **29828 closure 3**: WIN 889273 (dual-service 29828+34796, gate
   5755173 / third 6789250) + LOSS 886604 / 889588。published closure
   CSV (blob-SHA d0ca7118… の byte-exact copy) から。
2. **29004 in-flight raws-derived 21**: 20:0xZ snapshot の done
   markers 25 から addendum-5 取り込み済み 4 (562437/840450/858742/
   870734) を除いた 21 keys、すべて LOSS(2) two-impl @15M。
   1450z raws-read convention (gate pp1-pp4 uniform 4/4 node-exact,
   third A/B pair-identical, third==gate, legal ファイル照合,
   key lo/hi gate↔third 照合) を全 key で assert。
   509715 は dual-service key (+15151) だが registry に先行 row なし。
3. **34138 in-flight raws-derived 7**: snapshot の done markers
   (7/61) 全て、すべて LOSS(2) two-impl @15M。同 convention 全 key
   assert。
4. **32892**: snapshot で done marker 0 → row なし (開示)。

- delta 内 0 重複 pair・addendum-5 rows との 0 overlap
  (machine-checked)。
- post-state: **2,113 pair-unique / 2,063 unique kids / 98 WIN /
  105 kit names (102 verdict-CSV kits)**。new kids 31 (delta の全
  kid が registry 新規)。0 verdict conflicts (全 chain 再検証)。

## Input verification

- 84 raw files (29004×63, 34138×21): fetch copy と公刊 git blob SHA
  が 84/84 で一致 (LF byte-exact)。
- 2 CSV (addendum-5 rows, 29828 closure CSV): repo 上は CRLF。
  CRLF 復元で git blob SHA 02f8109c… / d0ca7118… に一致
  (write_file の LF 正規化は既知 lesson・内容は改行のみ差)。
  出版 input は CRLF byte-exact copy とした。

## Builder

- scripts/build_addendum6.py: stage-1 self-contained (stdlib のみ)。
  2-run byte-exact (rows CSV sha256 9a2452806c2c83aebe173e18a5b95754
  60200c8b1b3736c34e196a67a80e89a4 両 run 同一)。全 assertion が
  hard gate (違反で nonzero exit)。
- stage 2 (in-repo full chain) は repo 内で baseline chain と共に
  再実行可能 (checks.txt stage-2 note どおり)。

## In-flight sweep (re-verified 20:2xZ)

- 14 legacy kits: done counts 不変 (35/1/46/47/38/17/10/10/43/26/30/
  17/5/5)、0 stop-first-win。
- 16831 (4), 17180 (0), 29004 (25, 0 stop), 32892 (0), 34138 (7,
  0 stop), 23763/28750/29828 closed (9/5/3, stop markers あり)。
- 22 kits を output/inflight-kit-sweep-addendum6.csv に記録。

## Conclusion

- registry 正準状態は addendum-6 post-state (2,113 / 2,063 / 98
  WIN・全 adoption-pending scratch) に前進。次の addendum-7 の
  baseline は 2,113。
- 11x11 空盤: **UNKNOWN** (不変)。verdicts 不消費。
