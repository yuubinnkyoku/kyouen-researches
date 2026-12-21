---
id: K1533
title: "分裂族のうち「3点すべて外部」（E3）の三点集合の G0 軌道の完全分類（全称・全標数・全素数冪 q）。K1532 の輸送補題 T・残余安定化群 S≅SL(2,q) を継承し、輸送後フレームの完全不変量を b値 (c2,c3,b3)=B値＋SL(2,q) で割った w差分 として確定（c値は p0 係数の差ではなく B値 — 輸送は線形写像で並進でない）。S 軌道は shape L3/M2/M3/C/P/V＋M 族の out-of-form P(a=1) で完全分類され（M2/M3 の位置区別は必須）、無秩序三点の類 = 6ラベル写像の in-form 辞書式最小。σ_V=b1−b2+b3=det(w2,w3) の恒等式で P/V の幾何定義と一致。軌道サイズは |G0|/(m_F·s)、族別軌道数は L3: (q−1)(q−2)/6（char3: q(q−1)/6）、M: q(q−1)/2、C: (q(q−2)+3+2n₃)/6（char3: (q²+3)/6、char2: (q(q−2)+2n₃)/6）、P: (q−1)(q(q−2)+3)/6（char2: q(q−1)(q−2)/6）、V: (q−1)(q²+2)/6（char3: q²(q−1)/6、char2: (q−1)(q+1)(q+2)/6）。旧 P 閉形式の +4δ₃ 項は誤り（(123)/(132) の不動点が制約 c3≠ac2 で消える。q=7 で 38≠40 が決定的反例）"
kind: theorem
status: proved
topics: [geometry, group-theory, verification]
aliases: [w60, e3-triple-classification, external-triple-families]
relations:
  - {type: extends, target: K1532, note: "K1532 が open として残した E3（外部3点）を完全に決定。輸送補題 T・S≅SL(2,q) の機構をそのまま使用し、フレームデータを b値＋w差分に拡張。三点集合の G0 軌道分類は nExt=0（K1531）・1（K1532）・3（本項）で確定し、残るは E2（nExt=2）のみ。"}
  - {type: extends, target: K1530, note: "K1530 次候補 (b)「E3 の完全分類」を閉じた。K1532 census で実験的に観察していた E3 の単一軌道性の大半を理論的に裏付け。"}
  - {type: extends, target: K1511, note: "G0=P0 の構造（K=Heisenberg・外部アフィン空間上単純推移）の上に、ラベル付き三点の S 軌道論（b値フレーム・6ラベル写像・Burnside）を構成。"}
artifacts:
  - {path: research/experiments/w60-e3-external-triples-20261202/w60-PROOF.md, role: proof, note: "全称証明: b値フレームデータの完全不変量性、shape 分類（M2/M3 位置区別）、6ラベル写像、Burnside 計数（標数別の不動点計算）、軌道サイズ公式、σ_V=det 恒等式"}
  - {path: research/experiments/w60-e3-external-triples-20261202/w60.js, role: verifier, note: "パラメタ空間 Burnside＋ラベル独立性スポットチェック＋C(q³,3) 全数 BFS 軌道分解（軌道↔類全単射・サイズ公式・族別三点数・総和の全照合）"}
  - {path: research/experiments/w60-e3-external-triples-20261202/README.md, role: manifest, note: "主張と根拠の区別・再現方法・本項で修正した4つの誤り・慣例的開示"}
  - {path: research/experiments/w60-e3-external-triples-20261202/outputs/w60_q9.txt, role: output, note: "最大全数検証: GF(9)・64,304,604 三点・258 軌道（L3 12・M 36・C 14・P 88・V 108）全照合・約80秒"}
  - {path: research/experiments/w60-e3-external-triples-20261202/outputs/w60_q8.txt, role: output, note: "GF(8)・22,238,720 三点・204 軌道（V の s=6 類 7 個・s=2 類 49 個を含む）・約4秒"}
  - {path: research/experiments/w60-e3-external-triples-20261202/outputs/w60_q7.txt, role: output, note: "P 閉形式修正の決定的反例 q: 38 軌道（旧形式は 40 を予測）・6,666,891 三点"}
  - {path: research/experiments/w60-e3-external-triples-20261202/outputs/w60_q5.txt, role: output, note: "奇素数・q≡2 mod 3: n₃=0 の全閉形式照合・317,750 三点・45 軌道"}
  - {path: research/experiments/w60-e3-external-triples-20261202/outputs/w60_q4.txt, role: output, note: "GF(4)・char2: V の s=6（全等 b）・s=2 類・C の s=3（a²+a+1 根）を再現"}
  - {path: research/experiments/w60-e3-external-triples-20261202/outputs/w60_q3.txt, role: output, note: "char3 最小例: L3 s=3・C s=6（(0,−1) 型）・P s=2・V 全自由軌道"}
  - {path: research/experiments/w60-e3-external-triples-20261202/outputs/w60_q2.txt, role: output, note: "最小例: 56 三点・3 軌道（M 1・V 2）"}
---

## 命題・範囲

K1530/K1531/K1532 と同一設定（V=F_q⁴、交代形式 B、p0=e3、H=p0^⊥、
G0={g∈Sp(4,q): gp0=p0}、|G0|=q⁴(q²−1)）。外部点 q³ 個、
正規化リフト x̃: B(p0,x̃)=−1 が一意。全標数・全素数冪 q。

**補題T/S（K1532 継承）**: G0 は外部点上推移的（明示 transvection 語）、
Stab_G0(e1)=S≅SL(2,q)（⟨p0,e1⟩ 上自明・W′=span(e0,e2) 上 M）。

**本項の補題F（フレームデータ）**: ラベル付き外部三点を x̃1↦e1 で輸送した
S 軌道の完全不変量は b値 (c2,c3,b3)=(B(x̃1,x̃2),B(x̃1,x̃3),B(x̃2,x̃3))
（ラベル差し替えで符号付き置換）＋ w差分 (W′部(x̃2−x̃1), W′部(x̃3−x̃1))
（SL(2,q) 差を除く）。**輸送後の c値は B値であり p0 係数の差ではない**
（輸送は線形写像で並進でない）。S 軌道は 7 shape
（L3/M2/M3/C/P/V＋M 族 out-of-form の P(a=1)）で完全分類される。
**M2/M3 の位置区別は必須**（(c_on,c_off) のみでは完全不変量でない）。

**定理E3**: 3点すべて外部の三点集合の G0 軌道 ⟷ 族 L3/M/C/P/V
（nL=3/1/0・dim2/0・dim3・p0∈span/0）× (shape,param) 類
（6ラベル写像の in-form 辞書式最小）。
軌道サイズ = |G0|/(m_F·s)。m_F: L3 は q(q²−1)、M/C/P は q、V は 1。
s は特殊類のみ >1（L3 char3 の (t,−t) 型 s=3、C の a²−a+1 根 s=3
（char3 の (0,−1) 型は s=6）、P の a=−1・c2=c3 型 s=2、
V の対称型 s∈{2,3,6}、M は常に s=1）。族別軌道数・族別三点数の
閉形式は w60-PROOF.md §4–§5 の表（総和 C(q³,3) と一致）。

## 現在の根拠と限界

- 証明: w60-PROOF.md（全称・全標数。b値フレームの完全不変量性、
  6写像の誘導、標数別 Burnside 不動点計算、σ_V=det 恒等式）。
- 機械検証: w60.js が q∈{2,3,4,5,7,8,9}（GF(4)/GF(8)/GF(9) 含む・
  奇偶両方・q mod 3 全部）で (1) パラメタ空間 Burnside、
  (2) ラベル独立性、(3) C(q³,3) 全数 BFS 軌道分解
  （軌道↔類全単射・サイズ・族別三点数・総和）を全照合、**全 ALL PASS**。
  q=9 で 64,304,604 三点・258 軌道を約80秒。
- 有限確認の範囲は q≤9。全称主張の根拠は証明側にある。
- **本項で修正した先行導出の誤り**: (i) 輸送後 c値を差分とした実装・
  (ii) M 族の位置情報の欠落、(iii) P 族閉形式の +4δ₃ 項
  （q=7 の 38≠40 が反例）、(iv) 0/1 座標 transvection は拡大体で
  素体部分群（GF(8) 内 48=|G0(F₂)|）しか生成しない。

## 限界・開示

- **E2（外部2点+H内1点）は open**。K1532 census の E2:0,0,0 残余分裂
  （q=7 で 39 軌道）は未解決。本項の b値フレーム機構がそのまま
  使えるはずで次候補。
- check.py/build.py は sandbox に repo 全体が無く未実行（K1530–K1532 と
  同じ慣例的開示）。
- 標準11×11空盤・19 roots・二石root・第三手・全closure class は全時点
  UNKNOWN・verdict 不消費・本項は k-chain 測定なし（新規 WIN/LOSS 行なし）。

## 次候補

- (a) E2 の完全分類: 輸送後、外部2点の b値 c=B(x̃,x̃′) と H 内点 y の
  S 軌道（K1532 の E1 機構と本項の b値フレームの合流点）。
  E2:0,0,0（y⊥両外部点・p0 非通過・y≠p0）の残余分裂が本命。
- (b) E1s⊥0 の調和比 ρ・E1d⊥0 の Δ と本項 V の b値・P/C の a の
  統一的視点（アンハーモニック類・F_q*/{±1} の構造）。
