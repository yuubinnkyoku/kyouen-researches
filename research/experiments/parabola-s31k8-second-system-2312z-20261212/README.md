# parabola-s31k8-second-system-2312z-20261212 — s(31)=9 の k=8 不在脚の第二系統交叉確認

放物線 y=x²、整数窓 [−n,n]（m=2n+1 点）、零和4部分集合ゲーム。
高速レーン（2026-12-12 2312z セッション）。

## 主結果

- **n=31 k=8 完全不在の第二系統確認**: fast_satcheck_v3.mjs
  （independent_satcheck.mjs BigInt 逆順序 DFS の Number 3語高速移植・
  2207z セッション出版の n=32 k=9 交叉確認と同一実装）で
  n=31 k=8 を探索:
  **found=false・exhausted=true・nodes=1,048,567,599・wall 1,169,702 ms**。
- 出版値（1830z キット `parabola-s-extension-1830z-20261212`・
  satsearch.mjs = 出版 Go ソルバーの JS 移植系統・単回実行 1,048,567,599n・
  wall 1886s）と**ノード数まで完全一致**。
- これにより 1830z キット README のエピステミック区分が明示的に先送りした
  「n=31 k=8 の独立実装による二重確認（次回候補・ノード数一致での交叉確認を想定）」
  が完了した。**s(31)=9 の決定的脚（k=8 完全不在）は2系統
  （Go 移植系統・BigInt 独立系統の高速移植）でノード数一致確認済み**となった。
- s(31)=9 のもう一方の脚（k=9 証人 t={−31,−27,−1,1,2,3,5,9,18}・1550z 出版）は
  2207z セッションが go_search2 由来証人として安全+飽和を検証済み。

## 系統の独立性

| | 1830z 出版ラン | 本キット |
|---|---|---|
| 実装 | satsearch.mjs（出版 Go satsearch.go の JS 移植・lo/hi 2語マスク・Go と同一DFS順序） | fast_satcheck_v3.mjs（independent_satcheck.mjs BigInt 独立実装の Number 3語移植・逆順序DFS・blocked multiset 増分更新・区間算術 excludedCut） |
| 系統 | Go ポート系統 | BigInt 独立系統（1350z キット） |
| m=63 (n=31) 健全性 | 健全（m≤63・K2219 の m≥65 障害の範囲外） | 健全（m≤96・3語マスク） |

両系統は DFS 順序・剪定・ノード計数意味論で異なる実装だが、
n=25 k=8 をはじめ複数インスタンスで node-exact 一致が確立済み
（1350z・2121z・2207z セッションの較正履歴）。

## 較正（本キット出版前・同一コンテナ・同一バイナリ）

出版ノード数との完全一致（`output/cal_*.jsonl`）:

| インスタンス | ノード数 | 出版値の出典 |
|---|---|---|
| n=25 k=9 | 13,953,590 | 1550z キット（k=9 証人発見点） |
| n=23 k=8 | 18,317,241 | 1350z キット（k=8 証人発見点） |
| n=24 k=8 | 23,268,070 | 1350z キット |
| n=25 k=8 | 155,782,435 | 1350z キット（完全不在・独立実装二重確認済み） |

加えて instance 生成器 `gen_instance.py` は出版 `instance_n32.json`
（2207z セッション輸送・blob 検証済み）を **byte-exact 再生成**
（n=31 の instance は同一生成器から生成）。

## 再現

```sh
node scripts/fast_satcheck_v3.mjs scripts/instance_n31.json 8 3000000000 ckpt.json 30
# -> {"k":8,"found":false,"exhausted":true,"nodes":"1048567599",...}
```

チェックポイント機構付き（30秒毎・kill→resume でノード数・状態が完全再現）。
本ランは無再開（resumed=false・checkpoints_saved=35）で完走。

## エピステミックな区分

- 本キットは s(31)=9 の**既確定値の第二系統確認**であり、新規の s(n) 値を
  主張しない。11×11 空盤の勝敗には影響しない（放物線盤の局所結果）。
- 存在主張（k=9 証人）は構成的証人で独立検証済み（1550z・2207z）。
  不在主張（k=8）は2系統の完全探索（exhausted=true・limit 未到達）による。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
