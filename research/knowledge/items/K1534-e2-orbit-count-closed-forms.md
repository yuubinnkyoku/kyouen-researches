---
id: K1534
title: "E2 三点集合（外部2点+H内1点）の G0 軌道数の閉形式予想: 総数は奇標数 q(q+2)・標数2 (3q²+8q−6)/2、類別は L1→3・L0 c=0→q+2（奇）/ (3q+2)/2（標数2）・L0 c≠0→2q+1（奇）/ (3q+2)/2（標数2）。n_P は各ペア軌道上で一様。総閉形式は類別則の形式的帰結。≤13 の全素数冪（9値・GF(4)/GF(8)/GF(9) 含む・最大 q=13 で 441,451,998 三点の完全列挙）で一致するが全称証明は未解決"
kind: proposition
status: conjectured
topics: [geometry, group-theory, verification]
aliases: [w61, w62, e2-triple-orbit-counts, e2-closed-forms]
relations:
  - {type: extends, target: K1532, note: "K1532 の外部ペア完全不変量 (onLine, cclass) を軌道帰属に使用。各ペア類が恰好1つのペア軌道を持つこと（K1532 の帰結）と、その上の三点軌道数 n_P の類別則が本項の本体。"}
  - {type: extends, target: K1533, note: "三点集合の G0 軌道分類シリーズ（nExt=0: K1531・1: K1532・3: K1533）の残る E2。E2 は軌道数閉形式までは到達したが分類そのものは未完（w61 の構造キーは q≥3 で完全でない）。"}
  - {type: extends, target: K1530, note: "K1530 三点センサスの E2 残族の計数を閉形式予想として集約。"}
artifacts:
  - {path: research/experiments/w61-e2-triples-census-20261202/w61.js, role: verifier, note: "q∈{2,3,4,5,7,8,9} の全 E2 三点 BFS 軌道分解（総数 11,15,37,35,63,125,99）と構造キー候補の constancy 検査"}
  - {path: research/experiments/w61-e2-triples-census-20261202/outputs/w61_q9.txt, role: output, note: "GF(9)・24,147,396 三点・99 軌道（閉形式 q(q+2) と一致）"}
  - {path: research/experiments/w62-e2-census-q11-q13-20261202/w62.js, role: verifier, note: "ペア軌道ラベル付け BFS + 全 E2 三点 BFS + 三点軌道のペア軌道帰属 + 類別 n_P 集計・閉形式照合。q=2..13 全 ALL PASS"}
  - {path: research/experiments/w62-e2-census-q11-q13-20261202/outputs/w62_q13.txt, role: output, note: "最大全数検証: q=13・441,451,998 三点・195 軌道 = q(q+2)・類別 nP L0c0=15・L0c≠0 各27・L1 各3"}
  - {path: research/experiments/w62-e2-census-q11-q13-20261202/outputs/w62_q11.txt, role: output, note: "q=11・117,720,295 三点・143 軌道 = q(q+2)・類別 nP L0c0=13・L0c≠0 各23・L1 各3"}
  - {path: research/experiments/w62-e2-census-q11-q13-20261202/README.md, role: manifest, note: "主張と根拠の区別・標数2 L0c0=(3q+2)/2 の精製・再現方法・慣例的開示"}
---

## 命題・範囲

K1531/K1532/K1533 と同一設定（V=F_q⁴、交代形式 B、p0=e3、H=p0^⊥、
G0=Sp(4,q)_{p0}、|G0|=q⁴(q²−1)、外部点 q³ 個は正規化リフト）。
E2 三点集合 = 外部2点 + H内1点（p0 を含む）の無秩序3点集合。

**予想（本項）**: E2 三点集合の G0 軌道の総数 N(q) と、
外部ペア類 (onLine, cclass)（K1532 の完全不変量・各類恰好1ペア軌道）
ごとの三点軌道数 n_P は:

- 総数: 奇標数 N(q)=q(q+2)、標数2 N(q)=(3q²+8q−6)/2。
- n_P: L1（onLine=1, c≠0）は常に 3。
  L0 c=0 は奇標数 q+2・標数2 (3q+2)/2。
  L0 c≠0 各類は奇標数 2q+1・標数2 (3q+2)/2。
  n_P は類内のペア軌道ごとに一様（実測: 全 q・全類で値集合サイズ 1）。
- 恒等式（代数的に検算済み）: 奇標数
  (q+2) + ((q−1)/2)(2q+1) + ((q−1)/2)·3 = q(q+2)、標数2
  q(3q+2)/2 + 3(q−1) = (3q²+8q−6)/2。
  すなわち総閉形式は類別 n_P 則の形式的帰結であり、
  全称証明の本体は各ペア類の Stab_unord(P) の H 上軌道数の決定。

## 現在の根拠と限界

- 根拠（有限完全列挙・厳密）: w61 が q∈{2,3,4,5,7,8,9}、
  w62 が q=11（117,720,295 三点）と q=13（441,451,998 三点）で
  全 E2 三点の BFS 軌道分解を実施し、総数・類別 nP・
  Σn_P=総軌道数・軌道サイズの |G0| 整除性が全 9 値で閉形式と一致。
  ≤13 の全素数冪を網羅（q=16 はメモリ制約で未走）。
- 限界: 全称証明なし。閉形式は P 族（K1533・q=7 で 38≠40）の先例が示す通り
  有限一致では昇格できない。類別 n_P 則の証明には各ペア類代表の
  Stab_unord(P) の H（q²+q+1 点）上の軌道分解の閉形式化が必要
  （K1532 の輸送補題・安定化群記述が再利用可能）。
- w62 の精製: 標数2 の L0 c=0 は q+2 ではなく (3q+2)/2
  （q=2:4・q=4:7・q=8:13 の実測で確定。w61 記述の「L0 c=0: q+2」は
  奇標数のみに適用）。

## 次段階

1. 類別 n_P 則の全称証明（E2 分類の完結と三点シリーズ nExt 全情形の
   軌道数全称定理化）。
2. q=16 追加検証は必要時にペア軌道単位の部分列挙設計で。