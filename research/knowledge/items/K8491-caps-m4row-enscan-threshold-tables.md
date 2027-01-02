---
id: K8491
title: "E_N 走査閾値表の k=31..34 完全計算: 出版 m4 行キット 4 点 (T31..T34-EXACT) の famP/famS から再構成した Newton 係数表は ncP が全成分で非負かつ行 i はちょうど (k+1)−i 個の非零 ncP を持ち (4/4 キット)、閾値 exit-N モデルが出版 en_scan 失敗表を全 N・全行・全個数で 0 不一致で再現 (4/4 キット EXACT)、stall は exit 欠損 N と厳密対応 (k=31: 4/4, k=32: 7/7, k=33: 5/5, k=34: 10/10)、出版「degenerate pair」(k=32 N=77/76・k=34 N=84/83) と階段異常 (k=31 N=69 {26:4}・k=33 N=56 {15:7}) はすべて閾値束構造で機構的に説明済み"
kind: computation
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-mechanism]
aliases: [en-scan exit tables k31-k34]
relations:
  - type: depends_on
    target: K8490
    note: "単一スカラー依存補題 (r(N) = k^(N−1)/(k−1)^N) の k=31..34 完全計算"
  - type: depends_on
    target: K8488
    note: "主対象の famP/famS 構築式 (apts/spts・P33_s_coeffs/R32p_s_coeffs) は出版 T33 キットの g4 構築式の再利用"
  - type: verifies
    target: K8486
    note: "k=31 出版 en_scan_base103 失敗表 (N=55..74) を閾値モデルから独立導出し全フィールドで厳密一致"
  - type: verifies
    target: K8487
    note: "k=32 出版 en_scan_base108 失敗表 (N=55..78) を同様に厳密一致・degenerate pair (76,77) は最終 stall"
  - type: verifies
    target: K8488
    note: "k=33 出版 en_scan_base112 失敗表 (N=55..81) を同様に厳密一致"
  - type: verifies
    target: K8489
    note: "k=34 出版 en_scan_base117 失敗表 (N=55..85) を同様に厳密一致・degenerate pair (83,84) は最終 stall"
artifacts:
  - path: research/experiments/caps-m4row-t31exact-20270102/scripts/verify_t31exact.py
    role: source
    note: "k=31 famP/famS 構築 (apts=range(42,74), P31_s_coeffs(a,30,30), R30p_s_coeffs)・走査基底103・N=55..74"
    commit: aa5206cafd5e757221f6f95d0be00fad45847bfa
  - path: research/experiments/caps-m4row-t32exact-20270102/scripts/verify_t32exact.py
    role: source
    note: "k=32 famP/famS 構築 (apts=range(44,77), P32_s_coeffs(a,31,31), R31p_s_coeffs)・走査基底108・N=55..78"
    commit: 91cf02b030bf79b9224ba223723962fb0347f5c0
  - path: research/experiments/caps-m4row-t33exact-20270102/scripts/verify_t33exact.py
    role: source
    note: "k=33 famP/famS 構築 (apts=range(45,79), P33_s_coeffs(a,32,32), R32p_s_coeffs)・走査基底112・N=55..81"
    commit: 857ec134b92ea9abc7ccaa35a2758db6bae379cf
  - path: research/experiments/caps-m4row-t34exact-20270102/scripts/verify_t34exact.py
    role: source
    note: "k=34 famP/famS 構築 (apts=range(46,81), P34_s_coeffs(a,33,33), R33p_s_coeffs)・走査基底117・N=55..85"
    commit: cee0a0092d85cc3422ceff8c859a791501b9a1c6
  - path: research/experiments/caps-m4row-t33exact-xcheck-20270102/output/t33_en_scan_published.json
    role: data
    note: "再現対象の k=33 出版失敗表 (en_scan_base112 の機械スプライス・hash 固定・X6 stall 発見の入力)"
    commit: a897218c6fd7dfbc14ef9a60cdd3f552d8501937
  - path: research/experiments/caps-m4row-t33exact-xcheck-20270102/README.md
    role: certificate
    note: "X6 stall 構造の発見記録 (k=31: 4 stalls, k=32: 7, k=33: 5)・本計算の出発点"
    commit: a897218c6fd7dfbc14ef9a60cdd3f552d8501937
---

## 対象と手順 (出版キットから完全再現可能)

各出版キット verify_t{k}exact.py を module として読み込み、g4 と同一の式で famP/famS を再構成する
(k=33 の例。他の k は artifacts の注記のとおり点列・関数名・基底を読み替える):

```python
apts, spts = range(45, 79), range(45, 78)
famP = [newton_from_values([P33_s_coeffs(a, 32, 32)[i] for a in apts]) for i in range(33)]
famS = [newton_from_values([R32p_s_coeffs(a)[i] for a in spts]) for i in range(33)]
BASE = a0(k) - 2
ncP_i = newton_from_values([newton_eval(famP[i], apts[0], a) for a in range(BASE, BASE+k+1)])
ncS_i = newton_from_values([newton_eval(famS[i], spts[0], a) for a in range(BASE, BASE+k+1)])
```

閾値 t_{i,j} = ncS_{i,j}/ncP_{i,j} (Fraction・厳密有理数)、r(N) = k^(N−1)/(k−1)^N、
exit-N(t) = max{N ∈ 走査範囲 : r(N) < t}。失敗個数はキット規則どおり
nc(E_i^N) = k^N·ncP_i − k·(k−1)^N·ncS_i の負成分数 + (定数項 ≤ 0 なら +1)。

## 計算結果 (4 キットすべて機械厳密・有限完全)

| k | 基底 | N 範囲 | 全表再現 | ncP ≥ 0 | 非零則 (k+1)−i | j=0=行最大閾値 | stall 予報 = 実測 |
|---|---|---|---|---|---|---|---|
| 31 | 103 | 55..74 | EXACT | ✓ | ✓ | **✗ (行26のみ)** | 4/4 |
| 32 | 108 | 55..78 | EXACT | ✓ | ✓ | ✓ | 7/7 |
| 33 | 112 | 55..81 | EXACT | ✓ | ✓ | ✓ | 5/5 |
| 34 | 117 | 55..85 | EXACT | ✓ | ✓ | ✓ | 10/10 |

1. **ncP は全キット・全成分で非負** (逆方向閾値なし・sign-quadrant は純正)。行 i の非零 ncP 成分は
   ちょうど (k+1)−i 個 (4/4 キットで確認)。
2. **全表再現**: 閾値モデルから導いた bad_rows(N) が 4 キットの出版 en_scan 表
   (全 N・全行・全個数) と 0 不一致で一致。別経路による出版有限観測の独立検証を兼ねる。
3. **stall = exit 欠損**: bad(N) = bad(N+1) ⟺ N に exit する閾値が存在しない。
   予報した stall 位置が 4 キット合計 26/26 で実測と厳密一致。
   出版 prose の「degenerate pair」(k=32 N=77/76・k=34 N=84/83) はいずれも
   最終行の exit 直前の通常 stall であり、特別な退化ではない。
4. **j=0 (定数項) はほぼ常に行最大閾値**: k=32/33/34 の全失敗行で成立し、
   行が失敗している間は定数項も負なので出版個数 = 負成分数 + 1 が一様に成立
   (階段 count(i) = (k+2)−i = ((k+1)−i 個の閾値) + 1 の合成)。
   **例外は k=31 行26** (束 {68:2, 69:4} で j=0 は 68 側): N=69 では j=0 が
   既に正に転じているため +1 が消え、出版表の階段異常 {26:4} (= 4 個の 69-exit
   閾値のみ) がこの例外の正体。k=33 N=56 {15:7} は束分割 {55:13, 56:6} で
   こちらは j=0 が 56 側 (行最大) のままなので +1 は残る。
5. **exit 束構造**: ほとんどの行の閾値は単一 N に束になる (k=31: 行26 のみ分割、
   k=32/34: 全行単一束、k=33: 行15/16/17 のみ分割)。束の exit-N は行番号とともに
   単調増加し、その間隔の欠損が stall を作る。失敗行の範囲は
   (48−k)..(k−1) (k=31..34 で 14/16/18/20 行)。
6. **初回 pass**: 全閾値の max exit は行 k−1 の j=0 (k=31 行26 の例外を除く) で
   NEXP−1、よって N = a₀(k)−k が初の全行 all-nonneg (最小性パターン
   N = a₀(k)−k の機構的説明: 全閾値が r(NEXP) 未満で r(NEXP−1) を越えるものが存在)。

## 限界

- 本計算は k=31..34 に限定。T35 以降でも同様に検証できる (手順は上記・各キットの
  構築式に従う)。「ncP ≥ 0・非零則・j=0=行最大」の一般性 (全 k) は未証明であり、
  k=31 行26 の例外が示すように例外もあり得る。
- 本計算のスクリプトは本文の手順 (出版 module 依存・20行程度) で完全に再現可能だが、
  単独の実験ファイルとしては未収録。次回キット (T35) では本機構を走査設計に組み込み、
  予報・走査・突合せをキット内ゲートとして収録するのが自然な帰結。
- 11×11 空盤の status には影響しない (caps m4 行の t=0 列構造の話題)。

## 次への接続 (T35+ キット設計指針)

- E_N スキャンは「閾値表を先に計算 → exit 束と stall 位置を予報 → 走査 → 全表突合せ」
  の設計にする。予報項目: ncP 非負・非零則 (k+1)−i・失敗行 (48−k)..(k−1)・
  j=0=行最大 (例外があれば新構造として記録)・階段 count(i) = (k+2)−i・
  stall = exit 欠損・初回 pass NEXP = a₀(k)−k。
