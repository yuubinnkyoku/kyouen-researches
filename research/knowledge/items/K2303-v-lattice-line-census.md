---
id: K2303
title: "V格子直線census（computed）: 出版446チェーン中238チェーンがV(p,k,a,l)パラメータ格子の直線であり全メンバーがV状態——E2b対角線の大規模一般化。238/244 present V状態を被覆・6状態はcensus不可視・9チェーンがVと1状態だけ交差・25チェーンが非Vの4ブロック新文法（最大群は3端点がm係数4）"
kind: observation
status: computed
date: 2026-12-14
topics: [s0-parabola-moment-curve, boundary-families, master-cross-walk, exchange-graph, census-reconciliation, v-lattice-geometry, straight-lines, new-grammar]
aliases: [v-lattice-line-census, 238-chains-unified, full-census-v-scan, part-f, crossing-chains, invisible-v-states]
relations:
  - type: extends
    target: K2302
    note: "K2302のE2b erratumが開いた「対角線構造の一般化」を即座に大規模展開: E2bの5対角線チェーンは氷山の一角だった。**Vテンプレートの一意解法（solve_V: 8端点値が(p,k,a,l,h_d)を強制し残りは整合チェック）を出版446チェーン（oneoff-structure.json・4ブロック272チェーン含む）の全メンバーに適用**すると、**238チェーンが全メンバーV状態**で、各々がV格子(p,k,a,l,h_d)内の**直線**（単一固定方向ベクトル・全ステップで方向不変を検証）: 40固定ライン（h_d-walk）+ l-walk・k-walk・p-walk・反対角線(l+h_d一定)・k対角線(k+l一定)・p-walkとl-walkの複合など多様な方向。機構: 方向ベクトル(dp,dk,da,dl,dh)（da=dk不要・p-walkも可）は8端点すべてをmのaffine形式（チェーン定数係数）に保つので、censusの(係数,定数)フィットは格子内の任意方向の直線を拾う——≥3 present メンバーがあれば。**238チェーンは244 present V状態中238を被覆**。残り6状態はいかなるcensusチェーンにも属さない: (3,2,1,2)@21, (3,2,2,1)@20, (4,2,2,0)@{18,20}, (4,2,3,0)@19, (6,1,2,1)@18（各々、通る固定ラインのcap-20存在域がlen<3）。E4の26 line-iso状態のうち20は他のcensusチェーン（対角線等）に所属、6は無所属。**9チェーンはVとちょうど1状態を共有**（交差点: 例 [11,13,15]のm=11がW(4,1)@11など、V直線と非V文法チェーンの交差）。**25チェーンは4ブロックかつVメンバーゼロ**: sorted signature別に最大群8本が[0,0,0,1/2,1/2,4,4,4]（**3端点がm係数4**の新文法）、次が6本の[0,0,0,1/2,1/2,1/2,1/2,4]。V族の全称証明（K2302 Theorem V）は状態単位なので、この238チェーンの到達可能性・r=inc公式はすべてK2302から即座に従う"
  - type: extends
    target: K2297
    note: "K2297残課題②「ラダー外m²/2級二次族の完全分類」のcensus側会計を大幅更新: 4ブロック272チェーンのうち238（87.5%）がV直線で、非Vは25+9交差チェーンのみ。797状態の会計自体は不変（L72+G40+V244+残441）だが、**チェーン分解の53.4%（238/446）が単一5パラメータ族に帰着**。残課題②の真の残りは25非V 4ブロックチェーン（~81メンバー状態）と174の<4ブロックチェーンの族化"
  - type: related
    target: K2288
    note: "census不可視の6 V状態はK2288のm≥111定理の境界ではm<111なので影響なし。25非V 4ブロックチェーンの新文法（3端点4m係数）はK2288以降のone-off プール会計の次の対象"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-master-walk-0158z-20261214/scripts/master_walk.py
    role: verifier
    note: "Part F（full-census V-scan）: E2bのsolve_Vを全4ブロックチェーンに適用・直線性（方向ベクトル単一性）assert・present 244再生成との被覆照合・6不可視状態の特定とlen<3検証・E4 iso 26状態との交叉検証（20所属+6無所属）・9交差チェーンと25非Vチェーンのsignature会計。全assertが0158z+e版（E2b erratum込み）で2回実行byte-identical・MASTER_WALK_OK"
  - path: research/experiments/parabola-ddim-moment-curve-s0-master-walk-0158z-20261214/output/master-walk-log.json
    role: data
    note: "1018機械チェック行（X:3, S:1003, B:2, E:10——E4行は40ライン外の意味に訂正済み・F1/F2/F3行追加）"
---

# V格子直線census: 238/446チェーンがV(p,k,a,l)の直線（computed）

## 1. 対象と主張

K2302（Theorem V）のE2b erratumは、出版censusのsorted-signature 45チェーンのうち5つがV格子の対角線だと特定した。本項はその一般化を全censusに適用した結果である。

- **主張（computed・[1,111)・cap-20で完備）**: 出版446チェーン（oneoff-structure.json）のうち4ブロックは272チェーンで、その全メンバーをVテンプレートの一意解法（8端点値が(p,k,a,l,h_d)を強制）で判定すると:
  1. **238チェーンが全メンバーV状態**。かつ各チェーンはV格子内の**直線**である（連続メンバー間の方向ベクトル(p,k,a,l,h_d)差が全ステップで単一・機械検証済み）。方向は多様: 40固定ライン（h_d-walk）、l-walk、k-walk、p-walk、反対角線（l+h_d一定）、k対角線（k+l一定）、それらの複合（例: p-walk×l-walkの(dp,dl)=(−1,+1)）。
  2. 238チェーンは**244 present V状態中238を被覆**（E1の全(p,k,a,l)双条件と厳密に整合: チェーンVメンバーでpresentでないものは0）。
  3. **6状態はいかなるcensusチェーンにも属さない**: (3,2,1,2)@21, (3,2,2,1)@20, (4,2,2,0)@{18,20}, (4,2,3,0)@19, (6,1,2,1)@18。各々の固定ラインのcap-20存在域はlen<3（censusはlen≥3のみ報告）。E4の26 line-iso状態のうち20は他の方向のチェーンに所属。
  4. **9チェーンはVとちょうど1状態を共有**（交差点）。例: ms=[11,13,15]のチェーンはm=11のみW(4,1)@11（V(4,1,1,0,0)）で、m=13,15はVでない。V直線と非V文法チェーンの状態共有。
  5. **25チェーンは4ブロックでVメンバーゼロ**: sorted signature別に最大群8本が[0,0,0,1/2,1/2,4,4,4]（**3端点がm係数4**の新文法）、6本が[0,0,0,1/2,1/2,1/2,1/2,4]、他11種が1〜2本ずつ。

- **機構（なぜcensusはV直線をあらゆる方向で拾うか）**: V状態の8端点はmのaffine形式で、方向ベクトルの選択によって各端点のm係数が決まる。任意の格子方向（p,k,a,l,h_dの整数ベクトルでm=2h_d+M0のパリティ整合を保つもの）は8端点すべてをaffineに保つので、censusの(係数,定数)フィットはその方向に≥3のpresent メンバーがあればチェーンを構成する。E2bの「位置パターンが異なればVでない」は固定ラインにのみ有効な引数だった（erratum済み）。

- **帰結**: 238チェーンの到達可能性・r=inc公式・cap存在域はすべてK2302 Theorem Vから即座に従う（状態単位の全称証明なので、方向は問わない）。4ブロックcensusの87.5%が単一5パラメータ族に帰着した。

## 2. 方法

solve_V（E2b erratum版と同一の一意解法）をoneoff-structure.jsonの全4ブロック272チェーンの全メンバーに適用。present 244状態はE1と同一の列挙で再生成し被覆を照合。直線性は連続メンバー間の(p,k,a,l,h_d)差ベクトルの単一性でassert。6不可視状態はpresent−被覆として特定し、各々の固定ライン存在域len<3を検証。E4のiso 26状態との交叉（20所属+6無所属）をassert。9交差・25非Vチェーンを会計。すべてmaster_walk.py Part Fとして組み込み、2回実行byte-identical・MASTER_WALK_OK。

## 3. 未解決・次課題

- **25非V 4ブロックチェーンの族化**（次の最有力標的）: 最大群8本の[0,0,0,1/2,1/2,4,4,4]（3端点4m係数）の文法解明と到達可能性チェーン構成。9交差チェーンの非Vメンバー（18状態）も含めると~81状態。
- **格子方向の代数分類**: 238直線の方向ベクトルの完全リストと、どの方向がcap-20で可視長≥3になるかの一般則（E2b予想「a=1のl対角線はm+1歩みでパリティを跨ぐためcensusに現れない」の検証を含む）。
- 6不可視状態とE4 iso状態の構造的位置づけ（len<3ラインの会計則）。
- 174の<4ブロックチェーン（L/G族等）と25非V 4ブロックの関係。
