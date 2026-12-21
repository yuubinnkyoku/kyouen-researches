# colfull6 クロスエンジンバッテリー 1640z（2026-12-12）— noflip/sym/colprof5 三方一致 5/5

## 目的

1627z 長期レーンキューの (8,14)@24 colfull6 sym run（b=14 偶 → 補題B の
厳密半減則が適用される）の証拠基盤として、小型インスタンスで
(1) colfull6 noflip と colprof5 のクロスエンジン判定一致、
(2) colfull6 sym の半減則 nodes_sym = (nodes_noflip+1)/2（b 偶）・
    verdict/witness 保存、
を機械確認した。

## 方法

T=3a（各列ちょうど3点）のインスタンスでは、有効配置は 1 列 4 点を
含められない（[4] 禁制クアッド）ため a 列 × 高々3点の和が 3a ⟹
全列ちょうど3点。よって colprof5（列プロファイル全探索）の探索空間は
T=3a で colfull6（列満杯探索）と一致し、判定は同じでなければならない。

## 結果: 5 インスタンスすべて AGREE・0 fails

| インスタンス | noflip | sym | colprof5 | 半減則 |
|---|---|---|---|---|
| (3,7)@9 | SAT(3n) | SAT(3n) | SAT(3n) | b奇 |
| (4,8)@12 | UNSAT(2091n) | UNSAT(1046n) | UNSAT(2091n) | (2091+1)/2=1046 ✓ |
| (3,9)@9 | SAT(3n) | SAT(3n) | SAT(3n) | b奇 |
| (4,9)@12 | SAT(1266n) | SAT(1266n) | SAT(1266n) | b奇 |
| (5,10)@15 | UNSAT(48221n) | UNSAT(24111n) | UNSAT(48221n) | (48221+1)/2=24111 ✓ |

- colprof5 と colfull6 noflip は T=3a で nodes まで完全一致
  （探索木が同一構造であることを示唆）。
- b 偶（8・10）では sym は厳密半減則どおり。**b=14 の (8,14)@24 は
  この則の適用範囲**（出版キットの (3,6)/(7,12) 検証に b=8/10 を追加）。
- SAT witness はエンジン内 verify3d + 出版 verify_witness.py（det4 族）
  で検証済み（witnessVerified=true・WITNESS-OK）。

## エピステミック状態

- 有限 5 点の機械検証であり、補題A/B の全称証明の代わりではない
  （紙証明は出版キット 2d-colfull6-engine-1210z-20261212・K2185）。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・WIN/LOSS 裁定は chain owner
  専限・check.py/build.py 未実行（repo checkout なし・慣例開示）・
  パソコン到達不可（scheduled task 実行）。

## ファイル

- `scripts/cross_engine_battery.py` — バッテリー本体
- `output/cross_engine_output.txt` — 全トランスクリプト
- `MANIFEST-sha256.txt` — SHA-256

## witness 検証（追記・1642z）

SAT 3 インスタンス ((3,7)@9・(3,9)@9・(4,9)@12) の sym witness を出版
独立検証器 verify_witness.py（det4 族・sha256 9c1346e3…）で検証:
**3件とも WITNESS-OK（forbiddenQuads=0）**。トランスクリプト末尾に記録。
