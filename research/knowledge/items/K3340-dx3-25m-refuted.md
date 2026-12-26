---
id: K3340
title: "Dx=3 ⟹ 25|M（q0=6・INERT-FREE・k=3）は全称としては偽。M ≤ 2×10⁶ センサスでは Dx=3 クラス19件すべて 25|M だったが、M ≤ 10⁸ に12反例: 最小は M=3946645 = 5·53²·281（v₅=1）、5 を全く含まない最小例は M=10803109 = 17²·29·1289（v₅=0）。観察は t=22 型（G=493=17·29）の最初の Dx=3 クラスが 2×10⁶ を超えて現れることによるセンサス境界のアーティファクト。真の構造は K3339 K63-DX3-FAMILY（M=(t²+9)(b²+9)）"
kind: proposition
status: refuted
topics:
- rational-center
- class-invariant
- number-theory
- sum-of-two-squares
- kernel-shape
aliases:
- DX3-25M-REFUTED (refuted universal, finite counterexamples): the k63itype kit README recorded the census observation "Dx=3 = 19 classes, all with 25|M" for I-type M <= 2*10^6 and left "prove Dx=3 => 25|M" open. The universal reading is FALSE: the structured family scan (K3339 fam1 form) plus a full independent census of ALL INERT-FREE M <= 10^8 (7,618,315 M, 54,265 with k=3) find exactly 148 Dx=3 classes, of which 12 have v_5 < 2. Smallest counterexample M = 3946645 = 5*53^2*281 (v5=1, close pair t=16: G=265=5*53, m=14893=53*281, z=15, Dy=0); smallest with v5=0: M = 10803109 = 17^2*29*1289 (t=22: G=493=17*29, m=21913=17*1289, z=220). Full list of 12: 3946645, 10803109, 11394709, 16334569, 24171445, 30816937, 35413669, 42136405, 53043349, 67496137, 90314149, 96318889. Verified by two independent code paths (JS family scan + Python direct A^2+S^2=M enumeration) with identical k=3/Dx=3 verdicts, and by the family-free census (set equality). The 2*10^6 census missed them because the t=22 (G=17*29, no factor 5) Dx=3 classes first appear at M=10803109 > 2*10^6, and the t=16 (G=5*53) classes break 25|M with v5=1 at M=3946645.
relations:
- type: related
  target: K3339
  note: 真の構造は K63-DX3-FAMILY（Dx=3 ⟹ M=(t²+9)(b²+9)）。25|M は t=4 型（G=25）が小 M で支配的なことによる副次現象であり、定理の一部ではない
- type: related
  target: K3337
  note: 観察の一次記録は k63itype キット README「センサスの主要観察（K3338）」（M ≤ 2×10⁶・19クラス）。旧番号 K3338 は先着の K3338-k63-itype-census（0521z・05:23Z 出版）と衝突したため、AGENTS.md 後着改番規約により K3340 に再採番（0535z fastlane・k3338collision ログ参照）
- type: related
  target: K3338
  note: 先着の K3338（k63-itype-census・観察の一次データを含むセンサス項目）。本項目の観察の有限版（M ≤ 2×10⁶ で Dx=3 ⟹ 25|M）は同項目のセンサスに由来し、有限版は正しいまま
- type: related
  target: K3335
  note: R型側の Dx=3 全滅と合わせ、Dx=3 クラスの全体像は I型・fam1 形式に純化
artifacts:
- path: research/experiments/dx3fam-0541z-20261226/README.md
  role: experiment-report
  note: 反例12件の全データ（v₅・z・Dy・gaps・構造タプル）と反例機構の説明
- path: research/experiments/dx3fam-0541z-20261226/outputs/dx3fam-scan-100000000.json
  role: data
  note: M ≤ 10⁸ 家族探索・148 Dx=3 クラス（12反例は v5<2 で同定）
- path: research/experiments/dx3fam-0541z-20261226/outputs/dx3census-100000000.json
  role: data
  note: 全 INERT-FREE M ≤ 10⁸ の独立センサス・148件集合一致（反例の取りこぼしなし）
- path: research/experiments/dx3fam-0541z-20261226/outputs/dx3indep-hits-100000000.json
  role: data
  note: Python 独立経路（A²+S²=M 直接走査）148/148 PASS
---

# Dx=3 ⟹ 25|M の反証（K3340・旧 K3338）

## 命題（反証対象）

INERT-FREE M（奇・3∤M・素因数 ≡ 1 mod 4）の q0=6 k=3 クラスが
D_x = 3 を取れば 25 | M である、という全称命題。

## 現在の根拠（反例・決定的有限計算）

- **M ≤ 2×10⁶ では観察として成立**: Dx=3 クラス19件、すべて 25|M
  （k63itype センサス・K3337 アーティファクト）。
- **M ≤ 10⁸ で12反例**（家族探索 + 全数独立センサス + Python 独立経路
  の3経路で同一判定）:
  - v₅=1: 3946645 = 5·53²·281・24171445 = 5·53²·1721・
    42136405 = 5·137²·449
  - v₅=0: 10803109 = 17²·29·1289・11394709 = 17·29²·797・
    16334569 = 17²·29·1949・30816937 = 17²·29·3677・
    35413669 = 17·29²·2477・53043349 = 17²·29·6329・
    67496137 = 17·29²·4721・90314149 = 17·29²·6317・
    96318889 = 17·29²·6737
- **機構**: K3339 により Dx=3 ⟹ M = (t²+9)(b²+9)。close pair の
  G = t²+9 は ≤ 10⁸ で {25, 205, 265, 493, 685} に限られる。
  t=4（G=25=5²）型が小 M で支配的（101/148）なため 25|M が濃く現れ、
  t=22（G=493=17·29・5を含まない）型の最初のクラスは
  M=10803109 > 2×10⁶ で 2×10⁶ センサスの外だった。

## 限界

- 反例列挙は M ≤ 10⁸ の有限計算。全称の偽は12反例で確定済み
  （1個で十分）なので、これ以上の範囲拡大は不要。
- 「Dx=3 ⟹ 5|M」の弱い形も既に偽（0535z 訂正）: 旧版の「148/148 で
  まだ破れていない」は本項目自身の反例リストの v₅=0 9件
  （最小 10803109 = 17²·29·1289・5∤M）と矛盾していた。
- 148 件で生き残る最弱の観察形は「5|M ∨ 17|M」: close pair の
  G = t²+9 は 139/148 で 5 を含み（G ∈ {25, 205, 265, 685}）、
  残り 9/148 は G = 493 = 17·29（K3339 の G 分布 {25:101, 205:1,
  265:35, 493:9, 685:2}・148/148・観察であり全称ではない）。

11×11 空盤は UNKNOWN 不変・verdicts 不消費（慣例開示）。
