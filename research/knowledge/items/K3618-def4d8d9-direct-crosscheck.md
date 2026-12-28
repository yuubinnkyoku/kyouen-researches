---
id: K3618
title: "DEF4-D8 (K3613)・DEF4-D9 (K3614) 法則の直接交叉検証: 0650z lane が、0620z lane の抽出した両法則の正典実装 (repo git-blob e08109d08b / 3fb8e3071a と byte-exact) を、mex 電池を経由せず claim と pinned engine の直接比較で検証し、DEF4-D8 は s=12..34 の 66,078 族・DEF4-D9 は s=13..34 の 66,001 族で bad=0 (K3613/K3614 の自家検証と同一 envelope s<=34 を他レーン実装・別ハーネスで全数再現)。K3616 の V13/V14 電池 (mex 経由の間接検証) に対し、mex で隠れうる子値不一致を直接捕捉する補強"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF4-D8/D9 DIRECT CROSS-CHECK (2026-12-28 0650z fast lane): K3613 (DEF4-D8: H(s-4,X,s-12), s>=12)・K3614 (DEF4-D9: H(s-4,X,s-13), s>=13) は 0620z lane が census s=12..24/13..24 + OOS s=25..30 + far-OOS s=31..34 (各 37,644, 27 chunk) + TAMPER 28/28・30/30 + Py xcheck で自家検証済み (envelope s<=34)。本レーンは (a) 正典 claims を repo の git-blob と byte-exact 照合、(b) 新規ハーネス direct_check_def4.js / direct_check_def4_chunk.js で s=12..30 直接 (D8 28,434 / D9 28,357) + far-OOS s=31..34 (両法則 37,644, 27 chunk, chunk 毎 fresh node) を pinned engine (git-blob 563e361faf, sha256 865b2f7168e31179) と直接比較、D8 計 66,078 族・D9 計 66,001 族 bad=0。K3616 の V13/V14 電池は両法則を mex の C子として間接検証しているのみで、mex は子値の不一致を吸収しうるため、直接比較は独立の補強となる。併せて本レーンの V12' 電池 (def3d8 = mex{A子 def3d7claim, B子 engine DEF3-D6, C子 1^def4d8claim}, s=11..30, 28,490, badEngine=0 badCanon=0) と V13-FULL 電池 (def3d9 = mex{A子 def3d8claim K3608, B子 def3d7claim, C子 1^def4d9claim}, s=12..30, 28,434, badEngine=0 badCanon=0) が K3616 V13/V14 と同一構成・同一結果であることを独立再現 (DEF3-D9 縦還元の 4 本目完全 claim-only chain・DEF3-D8 の残 engine 依存は B子 DEF3-D6 のみ)。STATUS: 全称定理ではなく機械検証済み予想の交叉検証 (envelope s<=34)。NEXT: DEF3-D6 (H(s-3,X,s-9), s>=9) 法則化 → V12' B子 closure で DEF3-D8 が 5 本目の完全 claim-only chain、DEF2-D4 法則化 → V10 B子 closure。"
---

# DEF4-D8/D9 法則の直接交叉検証

0620z lane が出版した K3613 (DEF4-D8)・K3614 (DEF4-D9) を、
本レーン (0650z) が別ハーネスで直接検証した。kit:
`research/experiments/def2d5-equiv-def4direct-0650z-20261228/`。

## 1. 位置づけ

K3613/K3614 は抽出レーンによる自家検証 (census + OOS + far-OOS
s<=34 + TAMPER + Python xcheck) 済み。K3616 は両法則を mex 電池
の C子として使用し間接的に検証したが、mex は子値の不一致を
吸収しうる。本検証は claim と pinned engine の直接比較であり、
mex を経由しない独立の補強である。

## 2. 直接比較

- 正典 claims は repo の git-blob と byte-exact 照合
  (def4d8 e08109d08b, def4d9 3fb8e3071a)。
- DEF4-D8: s=12..30 直接 28,434 族 + far-OOS s=31..34
  37,644 族 (27 chunk, 1500 族/chunk, chunk 毎 fresh node)
  = 66,078 族 bad=0。
- DEF4-D9: s=13..30 直接 28,357 族 + far-OOS s=31..34
  37,644 族 = 66,001 族 bad=0。

## 3. 電池の独立再現

本レーンの V12' (s=11..30, 28,490, badEngine=0 badCanon=0) と
V13-FULL (s=12..30, 28,434, badEngine=0 badCanon=0) は K3616 の
V13/V14 と同一構成・同一結論 (DEF3-D9 縦還元が 4 本目の完全
claim-only chain、DEF3-D8 の残 engine 依存は B子 DEF3-D6 のみ)
を独立に再現した。

## 4. 結論 (観察)

DEF4-D8/D9 法則は抽出レーンとは別レーンの直接比較で envelope
s<=34 全域が再現され、K3613/K3614 の信頼性が強化された。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。CLAIM (empirical law) の交叉検証であり
全称定理ではない。envelope s<=34。
