# 2026-12-28 def2d5-equiv-def4direct (0650z fast lane)

## セッション

- 前セッション (0615z 開始) で DEF2-D5・DEF3-D7 両法則を独立抽出
  ・検証 (census + OOS + far-OOS + TAMPER + Py xcheck) まで完了
  していたが、出版前チェックで並走レーンの K3612 (06:16:44Z)・
  K3615 (06:28:09Z)・K3616 (06:42:07Z) を検出。K3616 が DEF3-D7
  等価検証 + V13/V14 電池 (本レーンの V12'/V13-FULL と同一内容)
  まで出版済みだったため、未出版の 2 成果に絞って出版:
  - K3617: DEF2-D5 二重抽出等価検証 (66,243 族 3 方比較、
    claimDisagree=0・badMine=0・badTheirs=0、TAMPER 28/28、
    Py xcheck 7,308)。
  - K3618: DEF4-D8/D9 (K3613/K3614) 直接交叉検証 (正典 git-blob
    byte-exact 照合の上、D8 66,078 族・D9 66,001 族 bad=0、
    envelope s<=34 を別レーン・別ハーネスで全数再現)。
- V12' (28,490)・V13-FULL (28,434) 電池は K3616 V13/V14 と同一
  構成・同一結果の独立再現として kit に同梱。
- far-OOS は 1500 族/chunk・chunk 毎 fresh node (27 chunk/s) で
  再実行し .out を保存。

## 結果

- DEF2-D5: 2 実装が in-domain 全域で完全一致、両方 engine と一致。
- DEF4-D8/D9: mex を経由しない直接比較で s<=34 全域 bad=0。
- DEF3-D9 縦還元の 4 本目完全 claim-only chain と DEF3-D8 の
  残依存 B子 (DEF3-D6) のみを独立再現。

## 運用の教訓

- 並走レーンが同一タスクを同時進行した場合、出版前チェックは
  法則抽出完了時点で早めに打つべき (今回は 2 法則完了後に
  チェックしたため DEF3-D7 側が K3616 と完全重複になった)。
- 重複検出時のピボット先として「等価検証 + 並走が未実施の
  検証 (直接比較・far-OOS 拡張)」が有効 (K3607/K3610 前例に
  加え、今回は mex 電池しかない法則への直接比較が機能した)。

## 残課題 (次の候補)

- DEF3-D6 (H(s-3,X,s-9), s>=9) 法則化 → V10 C子 closure かつ
  V12' B子 closure → DEF3-D8 が 5 本目の完全 claim-only chain。
- DEF2-D4 (H(s-2,X,s-6), s>=6) 法則化 → V10 B子 closure。
- DEF1-D6 (H(s-1,X,s-8)) 法則化 → DEF1 系の最初の法則。
- far-OOS s=35..37 (DEF2-D5/D6 系)。

## 備考

- 11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending
  scratch・WIN/LOSS adjudication は chain owner 専権・
  check.py/build.py 未実行 (scheduled task, PC 到達不可)。
