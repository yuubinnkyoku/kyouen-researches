---
id: K8120
title: 重複する私有補充点付き容量制約のGF(2)合成によるSG確定
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, strategy-length, verification]
aliases: []
relations:
- type: generalizes
  target: K8116
  note: 互いに素な分割を要求せず、極大合法集合の偶奇を線形合成。
- type: related
  target: K8035
  note: 終端偶奇を極大集合列挙なしに証明。
- type: related
  target: K8117
  note: 残余gateの実探索経路上の有効性と計時の差を検査。
artifacts:
- path: research/experiments/overlap-capacity-20261230/README.md
  role: proof
  note: 重複容量の終端等式とGF(2)帰納、増分合法候補更新。
- path: research/experiments/overlap-capacity-20261230/audit.js
  role: verifier
  note: 全実局面・抽象族の独立raw mex照合。
- path: research/experiments/overlap-capacity-20261230/audit.json
  role: data
  note: 実局面・抽象族ごとの認証数。
- path: research/experiments/overlap-capacity-20261230/gate.js
  role: verifier
  note: 実際の短絡Boolean探索におけるgate比較。
- path: research/experiments/overlap-capacity-20261230/gate.json
  role: data
  note: 新規探索数・候補検査数・粗い計時。
- path: research/experiments/overlap-capacity-20261230/incremental.js
  role: verifier
  note: 全到達経路の増分合法集合照合とrank1 gate比較。
- path: research/experiments/overlap-capacity-20261230/incremental.json
  role: data
  note: 増分版の経路別集計。
- path: research/experiments/overlap-capacity-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 明示的な最小禁止集合による有限単点追加通常プレイ。終端偶奇を局所容量等式から認証できる場合。実験は凍結late11実終盤27盤。
evidence: 私有点補充による各終端容量等式、GF(2)行消去、mex帰納。全6367実局面で認証SGを独立照合。実探索量と粗い計時は有限観測。
---

K8116の容量ブロック(B,r)は極大合法集合Tについて |T∩B|=r を保証する。証明は各ブロック内で完結し、ブロック間が重複しても同時成立する。全合法候補Uの指示ベクトル1_UをGF(2)で Σλ_j 1_Bj と表せれば全Tで |T| mod2=Σλ_j r_j mod2。よって任意の合法子孫SのSGは (Σλ_j r_j−|S|) mod2。重複ゲームのXOR分解ではなく終端偶奇の線形帰結。認証済み候補ブロックの列挙とGF(2)消去は明示禁手サイズの多項式。行空間条件が失敗したら未知。

共通点1個と各r私有点から成るkブロックの全体を禁手とする抽象族では、奇数k≥3で終端サイズrkと(r−1)k+1が異なるにもかかわらず同じ偶奇。少なくとも2^(rk)合法部分集合を多項式証明で分類でき、互いに素な容量分割は存在しない。偶数kではこの証明は失敗する。実平面での一般実現は主張しない。

実終盤6367局面で認証4216→4289、追加73（活性候補6以上24）、根1/27のまま。全認証値を独立raw mex照合。実際の昇順短絡探索では根の新規要求局面2413→1561、根と全子4313→3008（none→GF2）。rank1だけでも1588/3110。合法候補を親から増分更新する別版では全6367局面の全到達経路でraw合法性と一致。増分rank1+GF2は1566/3043。粗いJS計時では無gate版より遅く、C++強配列や全盤速度向上は未実証。採用・11×11勝敗なし。

[証明・再現コード・実探索監査](../../experiments/overlap-capacity-20261230/README.md)
