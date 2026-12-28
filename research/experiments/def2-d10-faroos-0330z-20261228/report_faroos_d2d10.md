# DEF2-D10 far-OOS s=31..37 + V3'''' 電池 far-OOS s=31..37 (0330z fast lane)

K3599 の NEXT「far-OOS s=31..34 (チャンク分割)」を超えて s=37 まで実施した。
kit: `research/experiments/def2-d10-faroos-0330z-20261228/`、item: K3600。

## 手法

- `gen_chunks.js`: s=31..37 の各分割 (族) を 2,000 族/chunk の JSON チャンクに分割
  (s=31: 4, s=32: 5, s=33: 6, s=34: 7, s=35: 8, s=36: 9, s=37: 11 = 50 chunks)。
- `oos_chunk_worker_d2d10.js`: chunk 単位の独立プロセスで
  engine H(s-2,X,s-12) vs def2d10claim(s,X) を全族比較 (OOM 回避)。
- `v3dprime3_chunk_worker.js`: 同一チャンクで V3'''' 電池
  def1d10 = mex{A: def1d9claim, B: def1d8claim, C: 1^def2d10claim} を
  engine H(s-1,X,s-11) と K3593 def1d10claim の両方と比較。

## 結果 (すべて bad=0)

| 検査 | s 範囲 | 族数 | chunks | bad |
|---|---|---|---|---|
| DEF2-D10 法則 far-OOS | 31..37 | 92,141 | 50/50 | 0 |
| V3'''' 電池 far-OOS (vs engine) | 31..37 | 92,141 | 50/50 | 0 |
| V3'''' 電池 far-OOS (vs K3593 claim) | 31..37 | 92,141 | 50/50 | 0 |

- DEF2-D10 法則のエンベロープ: s<=30 → **s<=37**。
- V3'''' 電池のエンベロープ: s<=30 → **s<=37**。
- 副作用: 電池パスは合成内で def1d10claim (K3593, 単体 envelope s<=34) を
  s<=37 まで、def1d8claim (K3596, 単体 envelope s<=30) を s-1<=36 まで
  engine と整合する形で共同検証する。

## 集計

- `output/faroos_d2d10_31_37_ALL.out`: 50 結果行、tot=92,141、bad=0。
- `output/v3dprime3_faroos_31_37_ALL.out`: 50 結果行、tot=92,141、
  badEngine=0、badClaim=0。
- バッチ別生ログも `output/` に同梱 (集計再現用)。

## 運用ノート

1. **OOM**: s>=36 の一部 chunk で node デフォルトヒープ (~300MB) が
   engine memo で枯渇し OOM (rc=134)。`--max-old-space-size=1024` で解決。
   `output/faroos_d2d10_36b_37a.out` には OOM で結果行のない
   `== chunks/s36/c005.json` / `== chunks/s36/c006.json` ヘッダが残っている
   (成功再実行は `faroos_d2d10_36_c005_rerun.out` と `faroos_d2d10_36c_37b.out`)。
   ALL 集計は 50/50 結果行で和解済み。
2. **環境リセット**: ~03:24Z の env reset (0200z レーン記録の「11th wave」と
   同一時刻) で作業ディレクトリを喪失。出版済み K3599 キットから
   engine.js / claims_def2d10.js / 依存 claims を再取得し sha256 pin
   (865b2f71 / 58e289cc / 14055940 / 1721c08d / eb70982a) 照合のうえ環境を
   再構築。本キットの全 far-OOS 結果はリセット後の再生成 (リセット前の出力
   には依存しない)。

## Status

CLAIM (機械検証済み経験則のエンベロープ拡張), NOT a theorem。
法則・電池とも envelope s<=37。11x11 空盤 UNKNOWN・verdicts 不消費・
全 row adoption-pending scratch・WIN/LOSS adjudication は chain owner 専権・
check.py/build.py 未実行 (scheduled task, PC 到達不可)。

## NEXT

- DEF2-D9 (H(s-2,X,s-11)) / DEF2-D8 (H(s-2,X,s-10)) 点の法則化 →
  DEF2-D10 自身の縦還元 (並走レーンの進出と都度確認)。
- s>=38 は chunk サイズ縮小 + ヒープ拡大で延長可能だが、
  情報価値は逓減 (K3598 と本キットで s<=37 の 3 法則が揃った)。
