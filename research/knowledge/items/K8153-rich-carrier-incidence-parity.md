---
id: K8153
title: 交差する豊富な一般化円coverの全終局飽和と偶数多重度交点の勝敗則
kind: proposition
status: proved
topics: [geometry, residual-games, grundy, strategy-length, verification]
aliases: []
relations:
- type: depends_on
  target: K8152
  note: 偶数多重度点が一個だけliveの際の勝敗判定。
- type: related
  target: K0069
  note: 既知の標準二行盤解決とm=2の閾値9が整合。
- type: related
  target: K0587
  note: 容量制約だけでなくcover外の全幾何four禁止を許す。
artifacts:
- path: research/experiments/one-pivot-terminal-parity-20261230/README.md
  role: proof
  note: private点のblocking数上界、incidence偶奇、反転構成。
- path: research/experiments/one-pivot-terminal-parity-20261230/verify.js
  role: verifier
  note: BigInt座標行列式とpreimage、raw mex、三carrier標本照合。
- path: research/experiments/one-pivot-terminal-parity-20261230/audit.json
  role: data
  note: 19点二接円全状態と三carrier標本。
- path: research/experiments/one-pivot-terminal-parity-20261230/independent.py
  role: verifier
  note: 独立preimage組合せ式と全合法状態SG。
- path: research/experiments/one-pivot-terminal-parity-20261230/independent-audit.json
  role: data
  note: 全終局石数と全初手勝敗の一致。
scope: 相異なるm個の供給済み一般化円（直線含む）で全盤点が覆われ、各円に十分多いprivate点がある有限幾何盤。他の円・直線に由来する禁止quadもすべて保持。cover発見費用・閾値最適性（m≥3）・任意の長方形格子・実時間速度は未証明。
evidence: blocking triple計数と二重計数の全称証明、二接円反転19点盤の全13142合法状態、524禁止quad中104 mixed-private quad、別実装再照合。三carrierの60 greedy終局はサンプルのみ。
---

盤面をm個の相異なる一般化円C_iで覆い、各点xの多重度d_x、private点はd_x=1とする。各C_iに少なくとも L(m)=3+2 binom(3(m−1),2)+2(binom(3(m−1),3)−(m−1)) 個のprivate点があれば、全極大合法終端Tについて|T∩C_i|=3。

証明：|S∩C_i|≤2と仮定。C_i外の選択済み点を所属する他のcarrierの一つへ割り当てる。各binは高々3点、合計b≤3(m−1)。既置三点のうちC_i上二点以上なら他円の交点枠を使い尽くすため新しいprivate点を禁止しない。一点がC_i上なら高々1個のprivate点を禁止し、その三点組は≤2 binom(b,2)。全部外で同一bin内の三点組は他carrier上なのでprivate点を禁止せず、残りは各々高々2点。各binを3枠へpaddingして数えると後者は≤binom(3(m−1),3)−(m−1)。既選択private≤2も足せば占有・禁止private≤L−1、従ってまだ合法手がある。矛盾。

終端のincidence二重計数で |T|=3m−Σ_{x∈T}(d_x−1)。奇数多重度点は偶奇を変えず、偶数多重度点だけが変える。偶数多重度点が存在しないなら全局面のSG=(3m−|S|) mod 2；一個だけliveで他が死点又は選択済みならK8152のpivot判定。

平行二行の反転で二接円とし反転中心を加える（共通分母倍で整数点化）。n≥9 private/円なら全初手N→Pを証明できる。n=9の19点盤はmixed-private禁止104/524を含み、13142合法状態の独立mexで終端サイズ5,6、全19初手勝ちを確認。二行の離れたx範囲から各3点を取ればΩ(n^6)個の合法集合（列挙下界のみ）。三平行行の反転はL(3)=69 private/円と奇数多重度共通点で、終端サイズ7,9でも全SG偶奇が固定。空盤のSG1を定理が与える。

[証明と再現実験](../../experiments/one-pivot-terminal-parity-20261230/README.md)
