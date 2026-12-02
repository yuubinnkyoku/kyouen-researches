---
id: K1532
title: "分裂族のうち「外部点をちょうど1つ含む三点集合」（E1・7族）と「外部点ペア」の G0 軌道の完全分類（全称・全標数・全素数冪 q）。輸送補題（G0 は正規化リフト B(p0,·)=−1 上推移的・明示 transvection 語）と残余安定化群 Stab_G0(e1)≅SL(2,q)（V=⟨p0,e1⟩⊥W′、H 上の作用 (d̂,h)↦(Md̂,h/c)）へ帰着。E1 は ⊥計数×{p0所属, 同方向, 異方向} の7族で軌道数・サイズ・|Stab| がすべて閉形式化（E1s⊥0 は調和比 ρ∈F_q*∖{1} の {ρ,1/ρ} 類・ρ=−1 類のみ半サイズ、E1d⊥0 は Δ=B(x̃,y)B(x̃,z)/B(y,z)∈F_q*/{±1}・奇標数で |Stab|=1、E1d⊥1 は |Stab|=1 の自由軌道）、外部ペアは (p0通過直線か否か, c=B(x̃,x̃′) の±類) で完全決定"
kind: theorem
status: proved
topics: [geometry, group-theory, verification]
aliases: [w59, split-families, e1-triple-classification, external-pair-classification]
relations:
  - {type: extends, target: K1531, note: "K1531 が open として残した「H に留まらない分裂族」のうち、外部点をちょうど1つ含む三点族（E1）を完全に決定。K1531 の H 内 6 族（F1..F6）と合わせ、三点集合の G0 軌道分類は nExt=0（K1531）と nExt=1（本項）で確定。nExt∈{2,3} は未解決（本項 census で実験的観察を記録）。"}
  - {type: extends, target: K1530, note: "K1530 次候補 (a) のうち外部点 1 個のケースを閉じた。輸送補題・Stab(e1)≅SL(2,q)・(d,h) 座標の機構は K1530/K1511 の基本式を全面利用。"}
  - {type: extends, target: K1511, note: "G0=P0 の構造（K=Heisenberg が外部アフィン空間 {B(p0,·)=−1} を単純推移的に作用）を明示 transvection 語 τ^{(c−1)}_{p0}∘τ_{p0+w} で構成的に実現。"}
artifacts:
  - {path: research/experiments/w59-split-families-20261202/w59-PROOF.md, role: proof, note: "全称証明: 輸送補題T（正規化リフト上の推移性）、残余安定化群S≅SL(2,q) と H 上作用 (d̂,h)↦(Md̂,h/c)、SL(2,q) の非零ベクトル推移性 (F1)/方向対の det 強制 (F2)、7族の軌道計数と ρ/Δ 不変量の well-defined 性、外部ペアの (tp,c類) 分類と partner 計数"}
  - {path: research/experiments/w59-split-families-20261202/w59.js, role: verifier, note: "3モード: e1（E1 全三点の族分割→G0 全数軌道分解→閉形式予想照合+ρ/Δ類⟺軌道全単射）、pairs（外部ペアの (tp,c類) 分割→照合）、census（nExt別全三点センサス・実験的）"}
  - {path: research/experiments/w59-split-families-20261202/README.md, role: manifest, note: "主張と根拠の区別・再現方法・慣例的開示"}
  - {path: research/experiments/w59-split-families-20261202/outputs/w59_e1_q11.txt, role: output, note: "最大 E1 検証: q=11・11,683,518 E1 三点・全7族照合・s⊥0 5クラス（1個のみ半サイズ 79,860=stab 2q=22）・d⊥0 5軌道すべて stab 1・約58秒"}
  - {path: research/experiments/w59-split-families-20261202/outputs/w59_e1_q9.txt, role: output, note: "拡大体 GF(9)・奇標数の E1 検証（ρ=−1 類の半サイズ軌道も再現）"}
  - {path: research/experiments/w59-split-families-20261202/outputs/w59_pairs_q9.txt, role: output, note: "拡大体外部ペア検証: tp0 c=0 stab 2q=18・c≠0 偶表現で q−1=8 クラス"}
  - {path: research/experiments/w59-split-families-20261202/outputs/w59_census_q7.txt, role: output, note: "全 10,586,800 三点の nExt 別センサス（実験的）: E2/E3 の c類細化キーで大半が単一軌道になるが E2:0,0,0 に残余分裂（39軌道）が残ることを記録"}
---

## 命題・範囲

K1530/K1531 と同一設定（V=F_q⁴、交代形式 B、p0=e3、H=p0^⊥、
G0={g∈Sp(4,q): gp0=p0}、|G0|=q⁴(q²−1)）。**外部点** = B(p0,x)≠0 の射影点
（個数 q³、正規化リフト x̃: B(p0,x̃)=−1 が一意）。全標数・全素数冪 q。

**定理T（輸送）**: g=τ^{(c−1)}_{p0}∘τ_{p0+w} ∈G0 は e1↦x̃=e1+w+cp0。
ゆえに G0 は外部点上推移的。**定理S**: Stab_G0(e1)≅SL(2,q)
（V=⟨p0,e1⟩⊥W′、W′=span(e0,e2)、S は ⟨p0,e1⟩ 上自明・W′ 上 M）。
S の H 上の作用: (d̂,h)↦(Md̂, h/c)（Md̂=c d̂′）。

**定理E1（三点・外部点1個）**: 外部点をちょうど1つ含む三点集合の G0 軌道は
G0 不変な辞書 {p0 所属}×{同方向/異方向}×⊥計数（⊥は B(x̃,y)=0、
G0 不変・射影的 well-defined）でちょうど7族に分かれ、各族の軌道分解は:

| 族 | サイズ | 軌道数 | 軌道サイズ | \|Stab\| |
|----|--------|--------|-----------|---------|
| E1p0⊥1 | q³(q+1) | 1 | =族 | q(q−1) |
| E1p0⊥0 | q³(q²−1) | 1 | =族 | q |
| E1s⊥1 | q³(q²−1) | 1 | =族 | q |
| E1s⊥0 | q³(q+1)(q−1)(q−2)/2 | (q−1)/2 奇 / (q−2)/2 偶 | ρ=−1類（奇）のみ q³(q+1)(q−1)/2、他は q³(q+1)(q−1) | 2q（ρ=−1）/ q |
| E1d⊥2 | q³q(q+1)/2 | 1 | =族 | 2(q−1) |
| E1d⊥1 | q⁴(q²−1) | 1 | =族 | 1 |
| E1d⊥0 | q³C(q+1,2)(q−1)² | (q−1)/2 奇 / q−1 偶 | 奇: q⁴(q²−1) / 偶: q⁴(q²−1)/2 | 1 奇 / 2 偶 |

- E1s⊥0 の軌道 ⟺ 調和比 ρ=B(x̃,y)/B(x̃,z)∈F_q*∖{1} の {ρ,1/ρ} 類
  （無秩序化による不動点 ρ=−1 のみ奇標数で現れ、その軌道のみ半サイズ）。
- E1d⊥0 の軌道 ⟺ Δ=B(x̃,y)B(x̃,z)/B(y,z)∈F_q*/{±1}（偶標数では −Δ=Δ）。
- 総計 q³·C(q²+q+1,2)。

**定理P（外部ペア）**: 無秩序外部ペアの G0 軌道 ⟷ (tp, c の {±} 類)。
tp=1（結ぶ直線が p0 を通る）: c∈F_q*、奇 q では類 {±c} ごとサイズ q³
（|Stab|=q(q²−1)）、偶 q では各 c にサイズ q³/2（|Stab|=2q(q²−1)）。
tp=0: c=0 が 1 軌道（q³(q²−1)/2、|Stab|=2q）、c≠0 は奇 q で類 {±c} ごと
q³(q²−1)（|Stab|=q）、偶 q で各 c に q³(q²−1)/2（|Stab|=2q）。

## 現在の根拠と限界

- 証明: w59-PROOF.md（全称・全標数・成分計算と (F1)/(F2) の SL(2,q) 事実）。
- 機械検証: w59.js が e1 で q∈{2,3,4,5,7,8,9,11}（GF(4)/GF(8)/GF(9) 含む・
  奇偶両方・q mod 4 両方）、pairs で q∈{2,...,9} で全数軌道分解し
  閉形式（族サイズ・軌道数・サイズ・|Stab|）および ρ類/Δ類⟺軌道全単射を
  照合、**全 ALL PASS**。
- 有限確認の範囲は q≤11（e1）/ q≤9（pairs）。全称主張の根拠は証明側にある。

## 限界・開示

- **nExt=2, 3 の三点族は open**。census モード（w59.js・実験的）で
  q≤7 の全三点を nExt 別に c類細化キーで分解したところ、E2/E3 の大半の
  キーが単一軌道になるが E2:0,0,0（y⊥両外部点・p0 非通過・y≠p0）に
  残余分裂（q=7 で 39 軌道）が残る。y 位置の追加不変量が必要で次候補。
- check.py/build.py は sandbox に repo 全体が無く未実行（K1530/K1531 と同じ
  慣例的開示）。
- 標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class
  は全時点 UNKNOWN・verdict 不消費・本項は k-chain 測定なし（新規 WIN/LOSS
  行なし）・WIN 行裁定は chain owner 待ち。

## 次候補

- (a) E2（外部2点+H内1点）の完全分類: 輸送後は S と Stab_S(外部点の位置) の
  H 内作用の解析。census の残余分裂（E2:0,0,0）は y の W′ 内位置の不変量
  （B(x̃,y)=B(x̃′,y)=0 の制約下での y の残る自由度）で解けると予想される。
- (b) E3（外部3点）の完全分類: ペア不変量 c_ij の組と p0∈span 判定。
- (c) K1531 の F5/F6 と本項 E1s⊥0/E1d⊥0 の不変量（ρ・Δ）の統一的視点
  （アンハーモニック類・平方剰余文字との対応）。
