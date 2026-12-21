---
id: K1803
title: 平面 K_2D(7,10)=16（a=7 列 m=10..16 完結）。上界は k=17 (=3a−4) 完全列挙 116ラン（4P 20 + 2P1S 60 + S2 12 + PE 24・全 found:false・pack_enum6・(4,5)/(4,6) k=8 構造仮定なし交叉検証済み）、下界は K1798 の k=16 SA witness ×4。線形域 K=m+6 は m=10..14 の5連続に拡張
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, stabilization-length, complete-enumeration]
aliases: [k2d 7x10 exact 16, a7 column complete m10, k2d linear regime m+6 five consecutive, k2d 3a-4 complete enumeration]
relations:
- type: extends
  target: K1796
  note: a=7 列 m=11..16 完結（17,18,19,20,20,21）に m=10 を追加し m=10..16 を完結。線形域 K=m+6 は m=11..14 の4連続から m=10..14 の5連続に拡張
- type: depends_on
  target: K1758
  note: 列構造定理（列キャップ≤3・不足和強制・x 反射軌道被覆）と予算定理
- type: related
  target: K1798
  note: 下界 K_2D(7,10) ≥ 16（k=16 SA witness ×4・Fraction 1820 組 0違反）。本項目は上界 ≤16 で値を確定し K1798 の下界がタイトだったことを確定
- type: related
  target: K1791
  note: a=6 列（m=6..13 完結・線形域 m+5 は m=8..13 の6連続）との対比。a=7 は線形域 m+6 が m=10..14 の5連続で m=15 で K=m+5 に停滞
artifacts:
- path: research/experiments/planar-k2d-column-exact-20261207/output/t710/
  role: data
  note: (7,10) k=17 (=3a−4) 完全列挙 116ラン（4P 20 + 2P1S 60 + S2 12 + PE 24・全 found:false・合計 14,102,243,640 nodes・pack_enum6・checkpoint/resume 900s budget loop・環境リセット越しに完走）
- path: research/experiments/planar-k2d-column-exact-20261207/output/xv6/
  role: verification
  note: pack_enum6 モード意味論の構造仮定なし交叉検証（(4,5) k=8 安全集合 142・(4,6) k=8 安全集合 7,284・brute 全安全集合の軌道被覆照合・soundness/mode fails 0・2独立走とも VERDICT PASS・xv6_rerun.txt は第二走）
- path: research/experiments/planar-k2d-column-exact-20261207/scripts/pack_enum6.js
  role: code
  note: k=3a−4 列挙器（4P/2P1S/S2/PE 4モード・checkpoint/resume・catalog guard・既存 T/P/2P/S/3P/PS/E コードパスは pack_enum5 と byte-equivalent）
- path: research/experiments/planar-k2d-column-exact-20261207/scripts/xv6_driver.js
  role: code
  note: 交叉検証ドライバ（brute.js 全安全集合と pack_enum6 全軌道ランの照合・soundness/mode/coverage 3検査）
scope: >-
  平面格子 {0..6}×{0..9}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズの厳密値 K_2D(7,10)=16 の確定と、a=7 列 m=10..16 の完結。
---

## 主張

1. **K_2D(7,10) = 16**。下界: K1798（k=16 SA witness ×4 seed すべて発見・
   代表 [2,5,6,12,14,16,21,27,31,39,50,56,57,60,67,69]・catalog-free
   Fraction 検査 C(16,4)=1820 組 0違反）。上界: k=17 (=3a−4) の完全列挙。
   列キャップ ≤3（同一列4点は共線禁止）より k=17 の列不足和は
   3a−k = 4。不足の分割は {1,1,1,1}（4P）/ {1,1,2}（2P1S）/
   {2,2}（S2）/ {1,3}（PE）の4型のみ（K1758）。x 反射軌道の代表制約で
   - 4P 20ラン（QUADS c1<c2<c3<c4・c1+c2+c3+c4 ≤ 2(a−1)=12）
   - 2P1S 60ラン（P2S p1<p2, s∉{p1,p2}・p1+p2+s ≤ ⌊3(a−1)/2⌋=9）
   - S2 12ラン（S2C s1<s2・s1+s2 ≤ a−1=6）
   - PE 24ラン（P1E p≠e・p+e ≤ a−1=6）
   の計116ランがすべて found:false（合計 14,102,243,640 nodes・pack_enum6）。
   各軌道はサイズ2（4P は鏡像順序反転）で代表制約は過被覆として健全
   （pack_enum6 ヘッダの被覆論法・(4,5)/(4,6) 交叉検証で軌道被覆 0 fail を実証）。
2. **a=7 列 m=10..16 の完結**: 16, 17, 18, 19, 20, 20, 21
   （m=11..16 は K1796・m=10 は本項目）。線形域 K=m+6 は
   **m=10..14 の5連続**（K1796 の m=11..14 から m=10 に拡張）。
   m=15 で値は 20 のまま停滞し K=m+5 に転落（(7,14)=(7,15)=20・3a−1 重複）。

## 証拠

- 上界: `output/t710/out_t710_*.json` 116ラン（全 found:false・単一 JSON
  に mode・nodes・dead・wall_ms を記録・budget 900s の checkpoint/resume で
  環境リセット越しに損失ゼロで完走）。列挙の健全性は (a) 列構造強制
  （列キャップ≤3 の全称的事実と鳩の巣）、(b) x 反射軌道被覆の被覆論法、
  (c) C1/C2 必要条件の出版補題（K1758/K1759）、(d) catalog 完全性の二重構成
  （quads_7x10.json・18,121 quads・sha256 41b8c8f0…・--verify PASS）、
  (e) xv6 交叉検証（下記）で支えられる。
- xv6 交叉検証: (4,5) k=8 で brute.js が構造仮定なしで全 142 安全集合を
  列挙し、列構造分類は 4P型 34 + 2P1S型 100 + S2型 8（他構造ゼロ・
  不足和4分割の実証）。19軌道ランの found:witness はすべて brute 集合の
  メンバーで Fraction safe・**全142集合が軌道代表で被覆**・
  soundness/mode fails 0。(4,6) k=8 は全 7,284 安全集合（4P 894 +
  2P1S 5,108 + S2 1,002 + PE 280）で同様に PASS（2走とも）。
  PE の陰性意味論（found:false ⟺ その構造族に witness なし）は
  (4,5) の PE 8ラン全陰性 vs brute PE型 0 集合で独立検証。
- 下界: K1798 の witness 4本（Fraction 検査各自 1820 組 0違反）。
- 軌道数の独立検証: 116ランの軌道数（4P 20・2P1S 60・S2 12・PE 24）と
  各ランの代表制約充足を、制約式からの独立全列挙で再確認
  （config file 116/116 valid & canonical）。

## エピステミック状態

上界は有限完全列挙（116ラン・軌道被覆の被覆論法）・下界は Fraction 検査
witness・ともに厳密。SA は下界の witness 発見にのみ使用（失敗は証明しない）。
標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure class
は全時点 UNKNOWN・verdict 不消費。check.py/build.py は sandbox に repo 全体が
ないため未実行（慣例開示）。
