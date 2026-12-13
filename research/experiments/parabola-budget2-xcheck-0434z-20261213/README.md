# b2 掃引（K2234）第三者検証 — 0434z レーン（2026-12-13）

検証対象: `research/experiments/parabola-budget2-moment-0410z-20261213/`（K2234）の
**b2 掃引 k=5..1000（249盤）: 60 kill / 189 survive** と kill 規則
（一般 budget-b モーメント補題の b=2 必要条件）。

## 1. 検証手法（出版2系統に対する第3系統）

| 系統 | 合同式の解法 | 範囲 |
|---|---|---|
| 出版 b2scan.py | 因数分解ソルバ（Tonelli-Shanks/Hensel/CRT） | k=5..1000 |
| 出版 b2brute.py | (S,w) 直接列挙 | k=5..101 |
| **本キット Phase 1**（b2xcheck.py） | **mod 2D 完全剩余系の全根走査**（因数分解不使用） | k=5..101 |
| **本キット Phase 2**（b2xfast.py） | **独立実装の因数分解+Tonelli-Shanks+Hensel+2進リフティング+CRT**（出版 cong_solver.py は不参照） | k=105..1000 |

kill 規則（出版 README §2 の陈述どおり）: S ∈ [0, Smax]（鏡映対称）・
w=u₁−u₂ について |w| ≤ 6n−6−|e1|・w ≡ S (mod 2)・折り畳み合同式
w² ≡ Ξ(S)+S·D (mod 2D)（j=Q≡S mod 2 を畳み込み）・j ∈ [Qmin,Qmax]
（和 S の k 個の相異なる整数の2乗和の厳密範囲）・j = (w²−Ξ)/D。
どの (S,w) も通過しなければ KILL（無条件・紙証明補題+整数算術）。

## 2. 検証結果

1. **Phase 1（25盤）**: k=5..101 の verdict が出版 b2brute_k5_101.out と
   **25/25 完全一致**（kill {9,13,29,45,53,77,97}・survive 18）。
   さらに k=5 と k=101 では最初の witness (S,w,j) も出版 b2run と一致
   （(0,2,46)・(4,2206,79632050546)）。
2. **Phase 2（224盤）**: ソルバは 600 試行（乱数400+的を絞った200）の
   brute 全走査との交叉で**不一致 0**。k=105..1000 を走査し
   Phase 1 と併合した kill 集合が**出版60 kill と要素単位で完全一致**、
   survive 集合も **189 盤で完全一致**（`b2x_fullcheck.out` の
   KILL SETS EQUAL: True / SURVIVE SETS EQUAL: True）。
3. **出版 witness 全数検証**: b2run_k5_1000.log の SURVIVE 行 189 個の
   witness (S,w,j,u₁,u₂) すべてが本キットの独立条件チェッカ
   `pass_check` を通過（**189/189・失敗 0**・u₁,u₂ の整合も確認）。
4. **Qmin/Qmax 独立実装**: 連続ブロック+上位 r 個繰り上げ（min）・
   両極値+自由点1個（max）を独自に実装し、brute との 300 試行で
   **不一致 0**（k=3..6・n≤12 の全 combination 照合）。
5. **正の対照**: board(6) の飽和安全5点集合を独立 brute で**全世界列挙**
   → ちょうど2集合 {−6,−2,2,3,4} と鏡映 {−4,−3,−2,2,6}（出版どおり）。
   実在集合から (S=1, w=13, j=Q=69) が全条件を通過することを確認
   （手計算でも恒等式 Q·D=552=N−6+194 を確認済み）。
6. **n の整合**: 出版 SURVIVE 行 189 個の n がすべて n₀(k)−1 と一致。

`b2run_k5_1000.ref.log` は出版ファイルの verbatim 取得
（17,383 bytes・git blob sha1 `05a98fc859ea0682db1bf71f7aaaae6873d75d24`）。

## 3. エピステミクス

- 本検証は K2234 の**計算部分の第三者再現**であり、紙証明補題そのものは
  出版の紙証明に依拠（kill の無条件性は補題が正しければ有効）。
- b2 生存189盤は必要条件の通過のみで存在主張ではない（出版と同一の解釈）。
- **11×11 空盤は UNKNOWN のまま**。本キットは閾値 s(n₀(k)−1) ≥ k+1 系の
  sub-boundary 結果に影響しない。
- check.py / build.py は未実行（repo checkout なし・慣例開示）。

## 4. ファイル

```
README.md                     本書
scripts/b2xcheck.py           Phase 1: mod 2D 全根走査チェッカ（pass_check・Qmin/Qmax つき）
scripts/b2xfast.py            Phase 2: 独立因数分解ソルバ（TS/Hensel/2進リフト/CRT）
scripts/b2x_passcheck.py      出版25 witness の条件検証 + board(6) 飽和集合全列挙
scripts/b2x_fullcheck.py      全249盤の kill/survive 集合比較 + 189 witness 全数検証
output/b2x_phase1_k5_101.out  Phase 1 出力（25盤・qmin/qmax 300試行一致つき）
output/b2x_fast_k105_1000.log Phase 2 出力（224盤・kill 53/survive 171）
output/b2x_fast_crossval_k5_101.out  Phase 2 による k=5..101 再走査（Phase 1 と一致）
output/b2x_passcheck.out     witness 25個 PASS・正の対照 PASS・board(6) 全列挙
output/b2x_fullcheck.out     kill/survive 集合完全一致・189 witness 全数 PASS
output/b2run_k5_1000.ref.log  出版ログの verbatim 参照コピー
MANIFEST-sha256               sha256 一覧（自己を除外）
```

再実行例: `python3 scripts/b2xcheck.py 5 101` /
`python3 scripts/b2xfast.py 105 1000` /
`python3 scripts/b2x_fullcheck.py`（ref.log が必要）。
