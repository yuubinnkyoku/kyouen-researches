---
id: K1379
title: "W_24 s=7 の Grundy 機構 — サイズ 9-13 の全 10 クラスで子クラスプロファイルが一様、mex が G を再現する"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- child-class profiles and mex of the W_24 s=7 Grundy layers
- mechanism of the (11-k) mod 3 dodecad pattern
relations:
- type: depends_on
  target: K1293
  note: ゲーム規約（各オクタッドと高々 7 点）と board_w24.txt・dodecad 同定（Golay 重み 12 語）の出自。本項の全数計算の前提
- type: verifies
  target: K1349
  note: 極大拡大プロファイル {12:x, 13:y} を包含多重度マーキングによる独立再計算で全 9 クラス全数再現（D9 {180,21} / N9 {168,14} / D10 {36,12} / N10 {36,4} / D11 {0,12} / N11 {6,1} / DOD12 {0,12} / NM12 {0,1} / MAX12 {1,0}）
- type: related
  target: K1348
  note: ドデカッド 3 層 G = (11−k) mod 3 = 2/1/0 のパターンを本項が機構的に導出（2 族再帰 + 終端構造 + 弁）。G 値自体も独立 bottom-up DP で再確認
- type: related
  target: K1350
  note: クラス分割（D_k/T_12/neither）と個数・G 値の基盤。本項のクラス別ヒストグラムが公表 dpverify 値と全クラス完全一致
- type: related
  target: K1377
  note: 非ドデカッド層 = オクタッド 7 点 + 平面自由部分集合（flavor ≥ 1）の同定。本項の N 族の構造的根拠（flavor 公式からの「6 個の極大 12-cap 子」の導出は未実施で全数事実として使用）
- type: related
  target: K1376
  note: W_22 s=5 で確立した「構造クラス別子プロファイル → mex」機構解析の W_24 版。W_22 では mex{0,1,2} 被覆の G=3 層が現れる点が相違
- type: related
  target: K1342
  note: サイズ別分解（本項の caps_per_k・総局面 6,661,168 のアンカー）
artifacts:
- path: research/experiments/w24-s7-grundy-mechanism-20261128/scripts/mech.c
  role: solver
  note: 全数 DP + 子プロファイル列挙 + K1349 プロファイル再検証 + 恒等式（単一プロセス約 2.5 分）
- path: research/experiments/w24-s7-grundy-mechanism-20261128/scripts/assemble.py
  role: verifier
  note: 公開値（dpverify_raw.json・K1349・個数）との突合 99 項目と mechanism.json 生成
- path: research/experiments/w24-s7-grundy-mechanism-20261128/output/mechanism_raw.json
  role: data
  note: 全 10 クラスの distinct 子プロファイル・子クラス/子G 辺集計・{12,13} プロファイル・恒等式の生出力
- path: research/experiments/w24-s7-grundy-mechanism-20261128/output/mechanism.json
  role: certificate
  note: 監査済み機構表（all_checks_pass true、99/99）
- path: research/experiments/w24-s7-grundy-mechanism-20261128/output/mech_run.log
  role: log
  note: mech.c 実行ログ（全構造チェックの進行記録）
- path: research/experiments/w24-s7-grundy-mechanism-20261128/README.md
  role: log
  note: 方法・機構表・証明スケッチ・再現手順・限界
- path: research/experiments/w24-s7-grundy-mechanism-20261128/MANIFEST-sha256.txt
  role: manifest
  note: 実験dir の SHA-256 マニフェスト
- path: research/log/2026-11-28-w24-grundy-mechanism.md
  role: log
  note: 発見順・判断・次の一手
scope: W_24（S(5,8,24)、board_w24.txt）の s=7 ゲーム（局面 = 各オクタッドと高々 7 点）におけるサイズ 9-13 の全 cap 局面 6,661,168 個とその全合法手子（親子辺 58,609,152 本）。
evidence: mech.c が 759 オクタッドの F2 張から Golay [24,12,8] 符号（重み分布検査済み）で dodecad 2,576 を再構成し、safe 9-14 点集合を全走査（14 は 0 個）、dodecad k-部分集合（k=9,10,11）のマーク多重度 1（一意性）、極大 12-cap 1,020,096 の定義による全数再列挙と直接終端確認、極大 13-cap 30,912 の直接終端確認、bottom-up DP で全 6,661,168 局面の Grundy を厳密計算しつつ各局面の全合法手子をクラス分類（D10/N10/D11/N11/DOD12/NM12/MAX12/MAX13）して親 10 クラス別に order-insensitive プロファイルを収集。結果は全 10 クラスで distinct プロファイルが 1 種類（count = n、不一致 0）— D9 子 {D10:3, N10:12} G{0:12,1:3} mex 2 / N9 {N10:14} G{0:14} mex 1 / D10 {D11:2, N11:12} G{0:2,2:12} mex 1 / N10 {N11:12} G{2:12} mex 0 / D11 {DOD12:1, NM12:12} G{1:13} mex 0 / N11 {MAX12:6, NM12:2} G{0:6,1:2} mex 2 / DOD12 {MAX13:12} G{0:12} mex 1 / NM12 {MAX13:1} G{0:1} mex 1 / MAX12・MAX13 終端。mex は全クラスで G を再現し、インシデンス恒等式 4 本（18,701,760 / 22,782,144 / 16,723,392 / 401,856 = 各 (k+1)×caps(k+1)）が全数一致、K1349 の {12:x, 13:y} が全 9 クラスで単一値として全数再現、(k, クラス) G ヒストグラムが公開 dpverify_raw.json（別実装の再帰 memo DP）と全 k・全クラス完全一致、再帰クロスチェック 1,000 サンプル不一致 0、assemble.py の 99/99 検査 PASS（all_checks_pass true）。構造的説明は証明付き — 相異なる dodecad の交差 ≤ 8（Golay 最小重み 8）から k ≥ 9 の dodecad 部分集合の一意性と「非ドデカッド親は dodecad 部分集合の子を持たない」弁、dodecad-octad 交差 ≤ 6 から dodecad 親の 12−k 内部 + 12 外部子の全部合法、非極大 12-cap の子はすべて極大 13-cap（G=1）。

---

# W_24 s=7 の Grundy 機構（子クラスプロファイル → mex）

## 命題

W_24 s=7 ゲームのサイズ 9-13 の全 cap 局面（6,661,168 個）は次の 10 クラスに分かれ、
**各クラスの子（合法手 +1 局面）のクラス別・G 値別ヒストグラムは層内で完全一様**であり、
**mex が実際の Grundy 値を再現する**:

| 親クラス | 個数 | G | 子クラス内訳（全親で同一） | 子 G | mex |
|---|---:|---:|---|---|---:|
| D9（dodecad 9-部分集合） | 566,720 | 2 | D10×3 + N10×12 | {G0:12, G1:3} | 2 |
| N9（非ドデカッド 9-cap） | 728,640 | 1 | N10×14 | {G0:14} | 1 |
| D10 | 170,016 | 1 | D11×2 + N11×12 | {G0:2, G2:12} | 1 |
| N10 | 1,700,160 | 0 | N11×12 | {G2:12} | 0 |
| D11 | 30,912 | 0 | DOD12×1 + NM12×12 | {G1:13} | 0 |
| N11 | 2,040,192 | 2 | MAX12×6 + NM12×2 | {G0:6, G1:2} | 2 |
| DOD12（dodecad） | 2,576 | 1 | MAX13×12 | {G0:12} | 1 |
| NM12（d11+外点 12-cap） | 370,944 | 1 | MAX13×1 | {G0:1} | 1 |
| MAX12（極大 12-cap） | 1,020,096 | 0 | 終端 | — | — |
| MAX13（極大 13-cap） | 30,912 | 0 | 終端 | — | — |

子数は D9 15 / N9 14 / D10 14 / N10 12 / D11 13 / N11 8 / DOD12 12 / NM12 1 で
各クラス一様。親子辺の総数 58,609,152 は 4 つのインシデンス恒等式
（9→10: 18,701,760 = 10×1,870,176、10→11: 22,782,144 = 11×2,071,104、
11→12: 16,723,392 = 12×1,393,616、12→13: 401,856 = 13×30,912）で閉じる。

## 機構（なぜこうなるか）

- **弁（一方通行性）**: 相異なる 2 つの dodecad の交差は ≤ 8 点
  （Golay 符号の最小重み 8 から）。よって k ≥ 9 の dodecad 部分集合は一意の
  dodecad に所属し、非ドデカッド親の子が dodecad 部分集合になることはない。
  dodecad 親の子は内部継続（12−k 個、d_{k+1}）と外部継続（12 倍、n_{k+1}）で、
  dodecad-octad 交差 ≤ 6 のためすべて合法。
- **終端構造**: 極大 12/13-cap は終端（G=0）。非極大 12-cap の子はすべて
  極大 13-cap（dodecad 12 個 / NM12 1 個）なので G = mex{0} = 1 に揃う。
- **2 族再帰**: N_k = mex{G(N_{k+1})×c_k}（弁のため子は N 族のみ）、
  D_k = mex{G(N_{k+1})×12, G(D_{k+1})×(12−k)}。境界は N11 = mex{0×6, 1×2} = 2
  （唯一の 13-cap 親から NM12 子 2 個 + 極大 12-cap 子 6 個）、
  D11 = mex{1×13} = 0（全子が非極大 12 で G=1）。
  ここから (N9, N10, N11) = (1, 0, 2) = (10−k) mod 3、
  **(D9, D10, D11) = (2, 1, 0) = (11−k) mod 3** が導出される。
  K1348 の 3 層パターンは「終端 12/13 → 非極大 12 は G=1 → N11 が 0 と 1 の
  両方の子を持ち 2、D11 は全子 G=1 で 0」という終端構造と、
  交差 ≤ 8 による弁の合成として機構的に生じる。
- **「なぜ D9=2 で N9=1 か」**: D9 は内部継続 3 点（子 D10 の G=1）を持ち
  外部継続 12 点（子 N10 の G=0）と合わせ mex{0,1} = 2。N9 は内部継続がなく、
  省略点 x の追加が octad 完成で禁止されるため子は N10 の 14 個のみ
  （すべて G=0）→ mex{0} = 1。層の識別子である極大拡大プロファイル
  {12:180, 13:21} vs {12:168, 13:14}（K1349）もこの子構造の差を映す。

## 根拠の強さ

量化は有限範囲（W_24 s=7・サイズ 9-13 の全局面と全親子辺）で、
全数計算（mech.c、単一プロセス約 2.5 分）+ 証明された補題（弁・終端・合法手数）
により範囲内で完全に確定した。G 値の正しさは 3 重確保:
(1) 本実験の bottom-up DP（独立実装）の (k, クラス) ヒストグラムが
公開 dpverify_raw.json（再帰 memo DP）と全クラス完全一致、
(2) 再帰クロスチェック 1,000 サンプル不一致 0、
(3) クラス G 単一値 + クラスサイズ一致により全局面レベルの一致に帰着。
assemble.py の 99/99 検査（公開値突合・一様性・mex・恒等式・終端性・一意性）PASS。

## 限界

- 範囲はサイズ 9-13。k ≤ 8（パリティ層）の「D/T 所属が G を分裂させない」
  理由の機構的説明は含まない（K1350 のサンプル検証のまま）。
- N11 がちょうど 6 個の極大 12-cap 子を持つ理由を flavor 公式（K1377）から
  導出してはいない。本項では全数事実（K1349/max12-structure でも全数確認済み、
  本項でも子列挙で全数再現）として使用した。
- 「サイズ ≤ 11 の全 cap は極大 13-cap に含まれる」は有限計算で数学的証明は
  未取得（K1350 と同じ限界）。本項は全局面の子列挙で再確認したが証明ではない。
- 他の盤・他の s への一般化は含まない。W_22 s=5 とのパターン比較は K1376 を参照。
