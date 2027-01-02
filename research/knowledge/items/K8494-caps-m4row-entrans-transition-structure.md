---
id: K8494
title: "E_N 走査失敗表の行側転換点解剖 (k=28..35 全 8 表): サフィックス則・N 非依存 count 則 count(i)=k+2−i・出口列 gaps∈{1,2}・最終出口=NEXP=a0(k)−k が全表で成立、全 9 個数異常は「出口−1 での dip」(最後の失敗 N での部分回復) に厳密集中 (k=28:2・k=31:1・k=33:3・k=35:3・他 0)、stall⟺出口欠損の全単射で identical/deviant 分割は 0/2/4/4/7/5/10/9 対 1/0/0/1/0/3/0/3 (identical 側 k=28..34 は K8492 出版系列と 0 不一致・k=35 の 9 が新規)、k=35 で 2 法則破れ (バンド開始則 48−k が f55=14≠13 で初めて不成立・開始ギャップが {1,2} を離れ 3 で史上初の隣接 stall ペア (55,56) identical+(56,57) deviant を生成)、全リテラル機械抽出 + 出版キット module 由来の第三の独立再計算で 0 不一致"
kind: computation
status: computed
topics: [caps, caps-m4-row, en-scan, transition-structure]
aliases: [en-scan row-wise transition anatomy k28-k35]
relations:
  - type: extends
    target: K8492
    note: "K8492 の N 側閾値モデルに対する行側の帰結解剖。identical stall 系列 (k=28..34: 0,2,4,4,7,5,10) を独立データから 0 不一致で再現し、k=35 に 9 を追加。j=0 則・束分割機構と本解剖は非矛盾 (同じ表の別側面)"
  - type: extends
    target: K8493
    note: "T35-EXACT の en_scan_base121 表を解剖対象に追加 (k=35: identical 9 + deviant 3、異常 3 件は全て出口−1)。K8493 README の solo/pair 交互は k=35 出口列の tail に対応"
  - type: verifies
    target: K8483
    note: "k=28 出版 en_scan_base90 失敗表をキット自身の g4 構成 (module import・blob SHA 固定) から再計算し全フィールド一致"
  - type: verifies
    target: K8484
    note: "k=29 出版 en_scan_base94 失敗表を同様に再計算し全フィールド一致"
  - type: verifies
    target: K8485
    note: "k=30 出版 en_scan_base99 失敗表を同様に再計算し全フィールド一致"
  - type: verifies
    target: K8486
    note: "k=31 出版 en_scan_base103 失敗表を同様に再計算し全フィールド一致"
  - type: verifies
    target: K8487
    note: "k=32 出版 en_scan_base108 失敗表を同様に再計算し全フィールド一致"
  - type: verifies
    target: K8488
    note: "k=33 出版 en_scan_base112 失敗表を同様に再計算し全フィールド一致"
  - type: verifies
    target: K8489
    note: "k=34 出版 en_scan_base117 失敗表を同様に再計算し全フィールド一致"
  - type: verifies
    target: K8493
    note: "k=35 出版 en_scan_base121 失敗表を同様に再計算し全フィールド一致"
artifacts:
  - path: research/experiments/caps-m4row-entrans-20270102/scripts/verify_entrans.py
    role: solver
    note: "自己完結 fail-closed 検証器 (G1-G4 構造ゲート・G5 出版キット module 由来再計算 + blob SHA 固定 + 出版 json 由来機械抽出照合・G6 tamper 10/10・約 4.5 秒・再実行バイト同一)"
  - path: research/experiments/caps-m4row-entrans-20270102/output/entrans_verification.json
    role: data
    note: "記録された実行 (status ALL PASS・2087 構造チェック・1614 bad entries・119 行・全 k の出口列/gaps/stalls/異常の完全ダンプ)"
  - path: research/experiments/caps-m4row-entrans-20270102/README.md
    role: certificate
    note: "解剖 6 法則・k=35 の 2 法則破れ・K8492 系列再現・ゲート仕様"
---

## 命題 (有限観測、k=28..35 の 8 出版表上の機械検証)

T28..T35-EXACT の 8 つの出版 E_N 失敗表 (窓 N=55..NEXP、k=29 のみ 68 まで) は
以下の行側転換点構造をすべて満たす:

1. **サフィックス則**: 各 N の失敗行は連続サフィックス {f(N)..k−1}。
   空集合は N >= NEXP = a0(k)−k でちょうど成立。
2. **count 則 (N 非依存)**: 失敗行 i の負 Newton 成分個数は常に k+2−i
   (N によらず不変。失敗集合は N とともに縮むが個数は動かない)。
3. **出口則**: 行 i の出口 exit(i) = 最終失敗 N + 1 は狭義単調増加、
   隣接 gap は {1,2}、最初の出口は 55+開始ギャップ、最後の出口は
   ちょうど NEXP。再入場なし。
4. **dip 出口異常則**: 全 8 表で個数異常は 9 件 (k=28: {(60,24):2,
   (61,25):3}, k=31: {(69,26):4}, k=33: {(56,15):7, (58,16):17,
   (60,17):7}, k=35: {(57,14):17, (74,23):5, (83,30):3}、他は 0)。
   すべて N = exit(r)−1 に位置する、すなわち「行がきれいに通過する
   のではなく最後の失敗 N で個数が中途下落する部分回復」である。
   k=28 の 2 件は K8492 の束分割、k=31 の 1 件は a897218c xcheck の
   {26:4}、k=35 の 3 件は本項目が初の全数調査。
5. **stall⟺出口欠損全単射**: (N,N+1) が stall (行集合同一) ⟺ N+1 に
   出口なし。identical (個数まで同一) は k 順に 0,2,4,4,7,5,10,9 で
   k=28..34 は K8492 出版系列と厳密一致 (k=29 の「+1」は NEXP 超過の
   自明空対 (67,68) で本集計からは除外)。deviant は 1,0,0,1,0,3,0,3 で、
   各 deviant stall は「N+1 に異常があり出口なし」と厳密対応し、
   異常が他行の出口と同時 (k=28 の (61,25)) の場合は mask されて
   stall を生まない。
6. **k=35 の 2 法則破れ (新規)**: (a) バンド開始則 f(55)=48−k は
   k=28..34 で成立するが k=35 で f(55)=14≠13 としてはじめて破れる
   (トップ count の増分が +2 から +1 に低下)。(b) 開始ギャップ
   (最初の出口−55) は k=28..34 で {1,2} だが k=35 で 3 となり、
   (55,56) identical と (56,57) deviant の隣接 stall ペア (3 連続 N
   で同一行集合) が史上初めて現れる。

総計: 119 行・177 窓 N・1614 bad entries・identical 41 + deviant 8 stall・異常 9 件。

## 検証

fail-closed 検証器 (G1: リテラル完全性・サフィックス・窓/NEXP・バンド開始則、
G2: count 則と異常全数調査、G3: 出口則、G4: stall 全単射と機構と K8492 系列
クロスチェック、G5: 8 出版キット module import・blob SHA 固定・g4 パラメータ
機械読み取り + 交差検証・famP/famS 再構成による全表再計算 0 不一致 + 出版
json からの機械抽出照合、G6: tamper 10/10 検出)。ALL PASS 約 4.5 秒、再実行
バイト同一。全リテラルは出版 json から機械生成 (手転写なし)。

## 未解決・次の観測ポイント

- k=36 以降で (a) バンド開始則の破れが継続するか (49−k 型への移行か
  揺り戻しか)、(b) 開始ギャップが 3 のままかさらに伸びるか、
  (c) 隣接 stall ペアが再発するか。k=36 の表がキットとして出版されたら
  本キットの TRANS/PINS を 9 表に拡張するのが最短の次ステップ。
- 異常の k 側パターン (k=28,31,33,35 に集中、29,30,32,34 は 0) の
  機構: K8492 の閾値表の j=0 早期 exit 分類で k=35 の 3 件を束分割型か
  別型か判定するのは未実施。
- 出口 gap 列の k 間の規則性 (k=34/35 で先頭 6 個が 2 並び等) は
  記録のみで法則提案なし。

## データ由来

8 表とも main の出版キット出力 json (en_scan_base{90,94,99,103,108,112,117,121})
から機械抽出し、G5 でキット module 由来の再計算と照合 (0 不一致)。
出版キットスクリプトの git blob SHA は検証器に固定済み (t28: 4f8a3dea..、
t29: a813577b..、t30: 9062e9f4..、t31: dcc68106..、t32: 19749da8..、
t33: 653824be..、t34: 751e0cc6..、t35: 3f36104f..)。
