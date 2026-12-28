---
id: K3600
title: "DEF2-D10 法則 (K3599) の far-OOS 拡張 s=31..37 (92,141 族, 50/50 chunks, engine bad=0 → envelope s<=37) + V3'''' 電池 (DEF1-D10 = mex{def1d9claim A, def1d8claim B (K3596), 1^def2d10claim C (K3599)}) の far-OOS 拡張 s=31..37 (92,141 族, badEngine=0 badClaim=0 → battery envelope s<=37; 合成内で def1d10claim (K3593, 単体 envelope s<=34) を s<=37 まで、def1d8claim (K3596, 単体 envelope s<=30) を s-1<=36 まで共同検証)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF2-D10 + V3'''' far-OOS extension (2026-12-28 0330z fast lane): K3599 の DEF2-D10 法則 (deficit-2 D10 点 H(s-2,X,s-12), s>=12, kappa=1) を chunk 分割 (2,000 族/chunk, chunk 毎に独立 node プロセス, s>=36 は --max-old-space-size=1024) で s=31..37 まで検証: 92,141 族 50/50 chunks bad=0 → 法則 envelope s<=30 から s<=37 へ拡張。同時に V3'''' 電池 (DEF1-D10 縦還元の完全 claim-only 再構成) を s=31..37 で検証: def1d10 = mex{A: def1d9claim(s-1,A(X)), B: def1d8claim(s-1,X∖1), C: 1^def2d10claim(s,X)} が engine H(s-1,X,s-11) とも K3593 def1d10claim とも 92,141 族全てで一致 (badEngine=0 badClaim=0) → 電池 envelope s<=37。運用ノート: ~03:24Z env reset で作業ディレクトリ喪失 → 出版済み K3599 キットから sha256 pin 照合 (engine 865b2f71, claims_def2d10 58e289cc, claims_def1d9 14055940, claims_def1d8 1721c08d, claims_def1 eb70982a) のうえ再構築、全結果はリセット後の再生成。CLAIM, not a theorem; envelope s<=37。kit: research/experiments/def2-d10-faroos-0330z-20261228/。NEXT: DEF2-D9/DEF2-D8 点の法則化 (DEF2-D10 自身の縦還元)。"
---

# DEF2-D10 far-OOS s=31..37 + V3'''' 電池 far-OOS s=31..37

K3599 の NEXT を超えて実施 (0330z fast lane)。
kit: `research/experiments/def2-d10-faroos-0330z-20261228/`。

## 結果

- DEF2-D10 法則 far-OOS s=31..37: 92,141 族 (50/50 chunks) engine bad=0
  → envelope s<=37 (K3599 では s<=30)。
- V3'''' 電池 far-OOS s=31..37: 92,141 族 badEngine=0 badClaim=0
  → 電池 envelope s<=37。合成内で K3593 def1d10claim (単体 s<=34) を
  s<=37 まで、K3596 def1d8claim (単体 s<=30) を s-1<=36 まで共同検証。

## 手法

2,000 族/chunk の JSON チャンク分割 (gen_chunks.js)、chunk 毎の独立
node プロセス (oos_chunk_worker_d2d10.js / v3dprime3_chunk_worker.js)。
s>=36 の一部 chunk はデフォルトヒープ (~300MB) で OOM →
--max-old-space-size=1024 で解決 (詳細はキットの report)。

## 運用ノート

~03:24Z の env reset で作業ディレクトリ喪失。出版済み K3599 キットから
依存ファイルを再取得し sha256 pin 照合のうえ再構築した。
本キットの全 far-OOS 結果はリセット後の再生成。

## Status / NEXT

CLAIM (機械検証済み経験則のエンベロープ拡張), NOT a theorem。envelope s<=37。
NEXT: DEF2-D9 (H(s-2,X,s-11)) / DEF2-D8 (H(s-2,X,s-10)) の法則化 →
DEF2-D10 自身の縦還元 (並走レーンの進出に都度確認)。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
