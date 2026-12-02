---
id: K1549
title: "PGL(2,q) の S3 部分群の完全類分類（定理 A: flavor 組で決定、|N_G(H)| = 12/6）・fixfree 閉形式（定理 B）・raw count R/|G| の全称閉形式（定理 C）・軌道重量恒等式（定理 D）・char 2 の全称 N_exact（定理 E）。18 体機械検証、w75 classSize 2 件の訂正確定"
kind: proposition
status: proved
topics: [group-theory, combinatorics, verification]
aliases: [w76, s3-classification, rawcount-closed-form]
relations:
  - {type: extends, target: K1548, note: "w75 の S3 類会計（素数幂 8 体の有限確定）を全称定理に昇格。類分類は (sigma, tau) の flavor 組で完全決定（定理 A）、fixfree は類別閉形式（定理 B）、raw count R/|G| = [3|q-1](q-4)/36 + [3|q+1](q-2)/36（char 3 は (q-3)/36）が任意の素数幂で成立（定理 C）。定理 S3/A'/B'/C' の類ごとの会計はこの閉形式の特別の場合。"}
  - {type: extends, target: K1547, note: "K1547 の per-flavor T/6 閉形式の一般化。定理 D は S3-regular 軌道数 N_exact と吸収軌道を結ぶ重量恒等式 sum_O s(K_O)/|K_O| = R/|G|、N_exact = 6R/|G| - 6*sum_{|K|>6} s/|K|（二重計数で証明、w74 出版センサス 18 体で照合一致）。"}
  - {type: corrects, target: K1548, note: "w75_s3classes.json の classSize は q=8 が 56（正しくは 84）、q=9 が 36（正しくは 120）が誤りと独立実装で確定。また |N_G(H)| は奇 q で 12、char 2 と char 3（q=8,9,16,27,32）で 6（w75 の注記 |N_G(H)|=12 in all 7 bodies は訂正）。nExact/contribution/total/census 一致の結論は不変。"}
artifacts:
  - {path: research/experiments/w76-s3-classes-rawcount-20261202/README.md, role: output, note: "定理 A-E の要約、w75 訂正、観測（D12 軌道の普遍性、S4 出現が q=1 mod 4 と一致）、開示。"}
  - {path: research/experiments/w76-s3-classes-rawcount-20261202/proof.md, role: proof, note: "定理 A（正規形による類分類と計数、|N_G(H)|）、定理 B（不動点集合の明示計算、char 3 では f6=1 機構も）、定理 C（類会計の加算）、定理 D（二重計数）、定理 E（Dickson 分類 + S6 埋め込み位数論による char 2 吸収ゼロ）。"}
  - {path: research/experiments/w76-s3-classes-rawcount-20261202/w76.js, role: verifier, note: "GF(p^n) 構築から PGL(2,q) 全要素（位数 closure 検査）、S3 完全列挙（C3 pairing + 反転対合）、N_G(H) 全要素実測、fixfree、R/|G| 閉形式照合、定理 D の出版センサス照合。"}
  - {path: research/experiments/w76-s3-classes-rawcount-20261202/outputs/w76_level1.json, role: output, note: "18 体の LEVEL1 機械読み取り値（類別 classSize/nGH/fixfree、R/|G|、閉形式照合、allMatch 18/18）。"}
  - {path: research/experiments/w76-s3-classes-rawcount-20261202/outputs/w76_theoremD.json, role: output, note: "w74 出版センサスに対する定理 D の照合（[6] 型軌道分解と重量 s、18/18 一致）。"}
---

## 命題・範囲

G = PGL(2,q)、P = P1(F_q)、H = <sigma, tau> は S3（tau sigma tau = sigma^2）。
flavor: split（不動点 2）、nonsplit（0）、unipotent（1）。

1. **定理 A（証明 + 18 体機械検証）**: S3 の共役類は (flavor(sigma), flavor(tau))
   で完全決定。|N_G(H)| = 12（奇 q、char 3 以外）、6（char 2、char 3）。
   類サイズ = q(q^2-1)/12（奇）、q(q^2-1)/6（char 2, 3）。
   正規形計算: split sigma に対する反転対合は x |-> u/x の q-1 個
   （各 flavor (q-1)/2）、char 2 では同型が fp 1、char 3 の unipotent sigma
   には x |-> a - x の q 個（fp 2）。C3 数: split q(q+1)/2、
   nonsplit q(q-1)/2、unipotent (q^2-1)/2。
2. **定理 B**: fixfree（H の非自明元の不動点和集合の補）は (s,s) q-7、
   (s,n) q-1、(n,s) q-5、(n,n) q+1（奇 q）、char 2 は (s,u) q-4、
   (n,u) q-2、char 3 は (u,s) q-3。char 3 では tau が sigma の不動点を
   固定（w75 の f6 = 1 の機構）。
3. **定理 C（全称）**: R/|G| = [3|q-1](q-4)/36 + [3|q+1](q-2)/36
   （char != 3）、(q-3)/36（char 3）。任意の q = p^n。
4. **定理 D（二重計数）**: 6 点集合軌道 O に対し
   sum_O s(K_O)/|K_O| = R/|G|、
   N_exact = 6R/|G| - 6 * sum_{|K|>6} s/|K|。
   s の値: S3: 1、S4: 4、D12: 1、S5: 10、A5: 0、C6: 0。
5. **定理 E（全称、char 2）**: N_exact = [3|q-1](q-4)/6 + [3|q+1](q-2)/6
   （すべての q = 2^n）。吸収軌道なし（核自明性で K は S6 に埋め込み、
   Dickson 分類で Borel/dihedral/subfield/A5 を排除、subfield d=3 は
   504 が 720 を割らない）。
6. **w75 訂正（確定）**: w75_s3classes.json の classSize q=8: 56 -> 84、
   q=9: 36 -> 120、|N_G(H)| 注記の訂正。結論（nExact、contribution、
   総数、census 一致）は不変。

## 検証状況

- LEVEL1（独立実装、GF 構築から全要素）: 18 体（5,7,8,9,11,13,16,17,19,23,25,
  27,29,31,32,37,41,49）で classSize = |G|/nGH、nGH in {6,12}、fixfree 閉形式、
  R/|G| 閉形式が完全一致（allMatch 18/18）。
- 定理 D: w74 出版センサス 18 体の [6] 型軌道分解と重量で 18/18 一致。
- 定理 E: q=8,16,32 で 1,2,5 を再現、char 2 は stab>6 の [6] 軌道なし。

## 観測（computed、全称未主張）

- 奇 q >= 7 で D12 [6] 軌道がちょうど 1 個（13 体すべて）。
- S4 吸収軌道は q = 1 mod 4 のときのみ出現（18 体、q=9 含む）。

## 未解決（次の課題）

- D12 軌道の普遍性と S4 の q = 1 mod 4 条件の全称証明。
- w75 予想 C1（char 2 で C3 型不出現）は K1551 で解決（全素数幂・全標数に強化）。
- char 3 の吸収（q=9 の S4）の一般条件。