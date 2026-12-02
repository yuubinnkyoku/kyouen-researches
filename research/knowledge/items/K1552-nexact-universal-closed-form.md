---
id: K1552
title: "PGL(2,q) の S3-regular 6 点軌道数 N_exact の全称閉形式（全素数幂・全標数）。吸収軌道目録は S4/D12/S5 に完全掃討、A5:0 は regular S3 ⊄ A6 のパリティ論法で全称確定、S5 吸収は char 5 限定（Borel 論法）"
kind: proposition
status: proved
topics: [group-theory, combinatorics, verification]
aliases: [w79, nexact-closed-form, absorption-inventory]
relations:
  - {type: extends, target: K1549, note: "定理 C（R/|G| 閉形式）と定理 D（N_exact = 6R/|G| - 6Σ吸収 s/|K|）の接続を完結。未解決『char 3 の吸収（q=9 の S4）の一般条件』を解決: char 3 の吸収軌道は S4 ×[4|q-1] のみ（補題3: Borel 型 K は K ∩ U = C3 を軌道サイズ 3^j ∤ 6 で強制し K = H が確定）。重量表の A5:0 を補題2（regular S3 の対合は奇置換 → regular S3 ⊄ A6 → s(A5) = s(A6) = 0）で全称確定。"}
  - {type: extends, target: K1550, note: "定理 F（D12 単一軌道）・定理 G（S4 ⟺ 4|q-1 単一軌道）・定理 X（char 5 の S5 吸収）を N_exact の会計に接続。新規に S5 型吸収が char 5 以外で不可能なことを証明（補題4: s>0 → K は S 上推移的 → 点安定化群 F20 ≤ Borel が p'-群として F_q^× 巡回群に単射し矛盾。同論法で K ≅ S6 型も全標数で不成立）。"}
  - {type: related, target: K1551, note: "同一の k=6 P¹ 安定化群シリーズ。C3 型不存在（K1551）は本項目の会計には不要（C3 は s=0）だが、目録掃討（補題5）で安定化群型の外延を共有。"}
  - {type: related, target: K1547, note: "S3-regular 軌道数の定義の出発点。本項目は素数幂・全標数で閉形式を確定し、K1547/K1549 の吸収軌道目録が閉じていることを証明した。"}
artifacts:
  - {path: research/experiments/w79-nexact-closedform-20261202/proof.md, role: proof, note: "補題1（K ↪ S6・元位数 ≤ 6）・補題2（regular S3 ⊄ A6 → s(A5) = s(A6) = 0）・補題3（Borel 型掃討・char 3 で K = H）・補題4（S5 は char 5 限定・S6 型不成立・点安定化群の Borel 帰着）・補題5（Dickson 目録の掃討: dihedral m ≤ 6、subfield q0 ≤ 5（q0=7 は nonsplit 位数 8 で除外）、A4/巡回/p-初等は S3 なし）・補題6（個数は w77 F/G/X を引用）・定理 Y（4 標数場合の閉形式）。"}
  - {path: research/experiments/w79-nexact-closedform-20261202/w79.js, role: verifier, note: "LEVEL A: 全素数幂 q ≤ 100000（9700 体）の積分性・非負性主張と w76 出版値 18/18 照合。LEVEL B: 独立全数センサス 23 体（q=2..49 全素数幂）: GF 再構築（体公理機械検査）→ PGL 列挙（|G| 主張・生成元閗包再確認）→ 全 C(q+1,6) 軌道 BFS → 安定化群全要素再走査（|G|/|orbit| 主張）→ s(K) を位数 3 元 × 対合 全ペアで直接構成。検査 (a)〜(e) 全 PASS。"}
  - {path: research/experiments/w79-nexact-closedform-20261202/README.md, role: output, note: "定理要約・検証結果・数値表（q=43→6・q=47→7 は出版センサス範囲外の新規全数確定値）・バグ開示 4 件。"}
  - {path: research/experiments/w79-nexact-closedform-20261202/outputs/, role: output, note: "w79_levelA.json（9700 体集計・出版照合）・w79_levelB.json（23 体の全検査結果・吸収目録）・両 console log。"}
---

## 命題

q を任意の素数幂、G = PGL(2,q)、P = P1(F_q) とする。
6 点部分集合の G-軌道のうち安定化群が S 上自由推移的な
S3 を含むもの（S3-regular 軌道）の個数 N_exact(q) は:

- char 2: N_exact = [3|q-1](q-4)/6 + [3|q+1](q-2)/6
- char 3: N_exact = (q-3)/6 - [4|q-1]
- char 5: N_exact = [3|q-1](q-4)/6 + [3|q+1](q-2)/6 - 1/2
- その他奇標数:
  N_exact = [3|q-1](q-4)/6 + [3|q+1](q-2)/6 - 1/2 - [4|q-1]

吸収軌道（|K| > 6 かつ s(K) > 0）は char 2 では存在せず、
char 3 では S4 ×[4|q-1]、char 5 では S5 ×1、その他奇標数では
D12 ×1 + S4 ×[4|q-1] のみ。

## 証明の骨子

w76 定理 D の N_exact = 6R/|G| - 6Σ_吸収 s/|K| に
w76 定理 C の R/|G| と吸収目録を代入。目録の閉性:

1. K ↪ S6（3 点固定で恒等）なので元の位数 ≤ 6。
2. regular S3 の対合は奇置換 → regular S3 ⊄ A6 →
   s(K) = 0 for K ≅ A5, A6（A5 は単純で像 ⊆ A6）。
3. S3 ≤ Borel は char 3 のみ。char 3 で K ≤ Borel なら
   K ∩ U の軌道サイズ論法（3^j が 6 を割らない）で
   K ∩ U = C3、補群位数論で K = H（位数 6）。
4. s > 0 → K 推移的 → 点安定化群 ≤ Borel。F20/S5 が
   巡回商に単射不可能なことから S5 は char 5 限定、
   S6 型は不成立。
5. Dickson 目録の残り（dihedral・subfield・A4 等）は
   元位数上限で掃討され、吸収候補は S4/D12/S5 のみ。
6. 個数は w77 定理 F/G/X（D12 ×1〔奇 char∉{3,5} で
   6|q∓1 は常に成立〕・S4 ⟺ 4|q-1〔char 5 では μ4 = F5^× の
   候補 {0,∞}∪x·μ4 が P1(xF5) subline に吸収〕・S5 subline 単一軌道）。

## 検証

- LEVEL A: 素数幂 q ≤ 100000（9700 体）で積分性・非負性。
  w76 出版値（w74 センサス由来 18 体）と 18/18 一致。
- LEVEL B: 独立全数センサス 23 体（q = 2..49 全素数幂）で
  N_exact・吸収目録・36·Σs/|K| = 36·R/|G| が全一致。
  q=43（N=6）と q=47（N=7）は出版センサス範囲外の
  新規全数確定値（定理 Y の系として閉形式とも一致）。

## 意義

- K1549 定理 D の重量会計が全素数幂で閉じ、
  K1547 以来の S3-regular 軌道数が任意 q で O(1) 計算に。
- w76 重量表の A5:0 が観測でなく全称定理になった。
- char 3 の吸収条件（w75 の予想）が確定。

## 限界・備考

- N_exact^PSL は K1553（w80）で全称閉形式として解決済み（PSL 分裂則・D12 非対称性・S4/S5 降下条件込み）。
- 補題 5 の subfield/例外群の存在条件は Dickson 分類依存
  （補題 2・4 は Dickson なしで自立）。
- 標準 11×11 空盤・closure class は全時点 UNKNOWN・verdict 不消費。
