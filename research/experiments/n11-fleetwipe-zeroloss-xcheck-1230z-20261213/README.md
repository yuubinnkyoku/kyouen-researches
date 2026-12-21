# n11 fleet-wipe zero-loss xcheck (1230z third-party, 2026-12-13)

## 優先関係

**1200z の xcheck #3 が先行**。kit
`research/experiments/n11-takeover-resume-xcheck3-1200z-20261213/`
(commit fe59514a, 12:27:29Z) が ~12:05Z fleet-wide wipe の zero-loss を
先に machine-verify している。本kitはそれと独立の第三者 (1230z) 検証であり、
pinned 1000z `resume_xcheck.py`
(kit `n11-takeover-resume-xcheck-1000z-20261213`) を拡張して
4レーン全体 (4137 / 7791 / 20418 / 4725) を同一基準で再検査したものである。
両者の結論は一致する（zero completed-pass loss, BAD=0）。

## 何を検査したか

2026-12-13 ~12:05Z（および ~12:07-12:11Z）の fleet-wide container wipe で、
1100z reclaim #3 relaunch (claim 60158faf, lanes 4137/7791/20418) と
1200z 4725 takeover relaunch (claim 6a4d3cc6) が失った completed pass が
ゼロであること、すなわち wipe 前後に各レーンの raw 証拠が
byte-identical に保存され、再 launch 後も決定論的に再現していることを
read-only で機械検証した。

checker `fleetwipe_xcheck.py` は pinned 1000z `resume_xcheck.py` を
拡張し、次を追加した:

- 4725 lane (1200z takeover 分)
- `rN third INDET at C` 行の検査 (third.A raw + `.third.done` indef marker)
- gate-indef 行 (`... INDET (gate-indef-30m)`: `.done` indef marker +
  escalation cap での 4 capped passes)
- escalation 行 (`rN CM 4/4 INDET -> 30M escalation`: 下位capでの
  4 capped passes, result=0 nodes=cap)
- START 行の key/legal vs `input/rN.input.csv` 照合
- 最終 restart での SKIP scan (SKIPped row はすべて `.done` + `.third.done` を持つ)

方法: 完了済み gate battery 行・third-pair 行・INDET/gate-indef/escalation 行の
それぞれについて、lane log 行から raw ファイル
(`replay,0,5,legal,0,budget,result,nodes,wall,key_lo,key_hi` /
`third,id,stones,legal,legal,result,nodes,inner,wall,key_lo,key_hi,status`)
を再導出し、実ファイルと byte-exact で照合する。
`.done` (`result nodes budget` / `0 cap cap indef`) と
`.third.done` (`result nodes cap pair-identical|indef`) も検査する。
checker は lane へ一切書き込まない。

## 結果

claim-time run (2026-12-13T12:30:50Z, takeover claim 4d8155f6 に引用):

```
lane 4137: MATCH=136 BAD=0 | 7791: 194 | 20418: 156 | 4725: 29
-> TOTAL MATCH=515 BAD=0
```

publication-time run (2026-12-13T12:55:49Z, 2回連続で同一):

```
lane 4137: MATCH=164 BAD=0 restarts=7  skip/done=(21, 23)
lane 7791: MATCH=259 BAD=0 restarts=4  skip/done=(40, 48)
lane 20418: MATCH=202 BAD=0 restarts=4 skip/done=(32, 36)
lane 4725: MATCH=36 BAD=0 restarts=2  skip/done=(4, 9)
TOTAL MATCH=661 BAD=0
```

MATCH 数の増加は wipe 後の再開による新規完了行の追い込みであり、
BAD=0 は全時点で不変。中間の 12:45Z run (TOTAL 631) も output に保存済み。
全4ドライバは検査時点で生存・進行中
(4137 r2299, 7791 r2548, 20418 r8231, 4725 r2341)。

## エピステミックな位置づけ

- **11x11 空盤の勝敗は UNKNOWN のまま**。本kitは運用上の zero-loss 検証であり、
  勝敗に関する新たな主張は一切含まない。
- verdicts (WIN/LOSS) は消費しない。nodes は lane ledger counts であり、
  証明の距離や勝敗ではない。
- 4137 lane の residue (r2288 / r2289 / r2292) は本検査では解決していない。
  r2281 は 0900z kit (side-60M) で解決済み。

## ファイル

- `scripts/fleetwipe_xcheck.py` — pinned checker (上記拡張すべて込み)
- `output/xcheck-report.txt` — claim-time + 12:45Z + publication-time 計5 run の記録
- `MANIFEST-sha256` — 上記2ファイルの sha256
