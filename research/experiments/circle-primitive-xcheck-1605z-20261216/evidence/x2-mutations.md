# X2 — 外部変異 5 種（kit 内蔵 CHK-MUT 6 種とは別loci）

各変異は kit script に対する 1 行 sed。全変異で rc=1・allPass=false（kill）。
baseline（無変異）は rc=0・allPass=true。

| 変異 | 改変内容 | rc | 最初に落ちた check（意味的に対応する箇所） |
|---|---|---|---|
| MUT-A | CHK-CONST-PI の比較定数 π 上界 355/113 → 354/113 | 1 | CHK-CONST-PI（piUp ≤ 354/113 が偽） |
| MUT-B | 閾値ピン n0Pm1 === 116 → 115 | 1 | CHK-THRESH-P-NM1-PIN（n0Pm1=116 ≠ 115） |
| MUT-C | 原始条件改変（gcd=2 も原始扱い: `if (g === 2n) g = 1n;`） | 1 | CHK-VEC-PRIMCOUNT（m=4: enum=4 vs formula=0）→ CHK-THRESH-P-PIN（150≠118）・CHK-THRESH-P-NM1-PIN（148≠116）も連鎖 |
| MUT-D | K2482 旧複合表 12: 164 → 165 | 1 | CHK-SN-K2482-OLDCOMPOSITE（k=12: got=164 want=165） |
| MUT-E | 予算 b 計算の分子 355 → 356（bCalc） | 1 | CHK-CONST-B（b=154059/29945 ≠ 122901/23956） |

各変異の diff が意図した 1 行のみであることを確認済み
（MUT-A: L504・MUT-B: L586・MUT-C: L117・MUT-D: L773・MUT-E: L508）。
MUT-C の連鎖は原始性の改変が列挙・公式両方に波及することの健全性表示。
kill 判定根拠は script が書き出す log.json の checks[]（失敗 check 名と detail）。
