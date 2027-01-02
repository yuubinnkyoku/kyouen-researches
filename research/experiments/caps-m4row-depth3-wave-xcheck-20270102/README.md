# caps-m4row-depth3-wave-xcheck-20270102 (depth-3 wave census third-party xcheck)

0200z高速レーンのdepth-3波センサス
(`research/log/2027-01-02-0200z-fast-lane-caps-m4-depth3-wave.md`、
commit 9a006ad3) の独立検証による third-party xcheck。
長期レーン 2027-01-02（0130zセッション・第5成果物）。
センサスは**有限観測**（全称主張なし）であり、本xcheckも
観測の再現確認であり法則の証明ではない。

## 検証内容（エンジンは出版済み t2829 xcheck kit から消費・
第三系統の独立エンジン系譜: 出版センサスエンジン → T30-EXACT
xcheck rebuild (182d6077) → 本エンジン (43d3a117経由)）

- **Layer A**: 記録された史上初のdepth-3厳密値10点（onset行
  k=31,48,64,81）がbyte-exactに再現され、すべて負。
- **Layer B**: depth3(k) 行数（k=5..30で0・[31,47]で1・[48,63]で2・
  [64,80]で3・[81,90]で4）と**count law depth3(k)=max(0,⌊(2k−29)/33⌋)
  が86/86で的中**。onset境界符号（第m行がk=31,48,64,81でちょうど
  負に転じる: d_{k−1}(k−1+m,3) ≥ 0 かつ d_k(k+m,3) < 0）。
- **Layer C**: 階段構造（k=5..90の全band行・a∈[k+1,k+26]・
  v∈1..5）: prefix property・単調階段・プロファイル
  [3×depth3][2×(depth2−depth3)][1×(w−depth2)]→清浄・depth-3行は
  常に先頭行。
- **Layer D**: **v=4/v=5の負は k=5..90 に存在しない**（a≤k+26・
  k=51..60は広窓 a≤k+60 でも）。
- **Layer E**: 法則の有効範囲。bandwidth law ⌊3(k−1)/13⌋+[k∈{9,18}]
  はk=6..90で成立・k=5で失敗 (実際1 vs 法則0)。wave law
  ⌊(7k−25)/47⌋ はk=14..90で成立。depth3 lawはk=5..90全域で成立。
- **Layer F**: ダブルonset（k=31: depth2 3→4 + 最初のdepth-3行・
  k=64: 最初の9行depth-2ブロック + 最初の3行depth-3ブロック・
  波則算術 ceil((47·9+25)/7)=64）。
- **Layer G**: k=1..4 のdegenerate領域（T-kit定義域外・as-is記録）。

**ALL PASS 8,479チェック ~1.3s**（output/depth3_xcheck.json）。
再実行byte-identical。tamper 3/3 fail-closed（厳密値改変・
onset期待改変・count law定数改変）。

## xcheckが見つけた2つの精度エラータム（観測本体はすべて確認済み）

1. **wave lawの失敗範囲**: センサスlogは「wave lawはk=5..13で
   失敗 (実際1 vs 法則0)」と記載しているが、**k=11,12,13では
   法則は実際に成立している**（depth2=1=⌊(7k−25)/47⌋）。
   失敗範囲は **k=5..10 のみ**。logの範囲記述が不正確なだけで、
   depth2観測値そのものは正確に再現された。
2. **k=1..4 degenerate領域の記述**: センサスlogは「負集合は
   v=5に達し、prefix propertyが壊れる」と記載。実際は
   (a) 負は深い行で**少なくともv=24（走査上限）まで達する**
   （v=5どころではない）、(b) prefix propertyの破壊は
   **k=1..3でのみ観測され、k=4では壊れない**（単一band行
   a=5は完全prefix {1..24+}・a≤k+60走査で非prefix行なし）。

## 意義

- depth-3 count law（T31+キットのG5ピン設計を規定する構造主張）
  が第三系統のエンジンで86/86再現された。
- 10点の史上初depth-3厳密値がbyte-exactに独立再現された。
- センサスの実質観測はすべて確認され、2つの範囲記述の
  精度エラータムが確定した（次回のセンサス拡張・follow-up log
  は修正済みの範囲で引用すべき）。

## 再現手順

```sh
python3 scripts/xcheck_depth3.py <t2829xkit>/scripts/xcheck_t2829.py out.json
# -> ALL PASS 8479 checks（tamper検証行の「FAIL: tamper」は
#    fail-closed実演であり本体の失敗ではない）
```

## 備考

- 11×11空盤は **UNKNOWN** のまま、verdicts不消費、WIN/LOSS
  adjudication は chain owner 専権。
- 本成果はcaps m4行（証明基盤）の有限観測の第三者検証であり、
  11×11勝敗の進展ではない。
- check.py / build.py は本環境で未実行（PC到達不可・定期タスク）。
