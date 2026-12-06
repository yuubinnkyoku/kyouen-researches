---
id: K1730
title: "4×m・q=5 の安全な満行 (4,4,4,4) 16 石配置の最小幅 m*=7 — m=4,5,6 は完全列挙で 0 件・m≥7 は witness（幾何検証済み）で存在・サイズ 16 クラスの厳密個数 m=7:257・m=8:38,427・m=9:2,668,217・m=10:62,508,741・m=11:889,258,631・m=12:7,790,070,066（2026-12-06 addendum・m=13 は計算中→addendum）・K1641 の L3「16 石満杯配置は必ず不安全」は m≥7 で偽（エラータム・μ 値は m=4..22 の全幅で不変）・μ(4,m) ≤ 16 の全称キャップ"
kind: proposition
date: 2026-12-06
experiment: research/experiments/four-row-q5-full-row-16-mstar-20261206/
topics: [rectangles, maximal-safe]
aliases: [mstar full-row, 満行配置最小幅, saturated 16-stone class]
relations:
- type: refutes
  target: K1641
  note: "K1641 の簡約補題 L3 の結論「安全な極大配置は高々 15 石（Σ≤15 列挙は全体の完全列挙）」は m=4,5,6 では真（本 item の完全列挙で 0 件を機械確認）だが m≥7 では偽。m=7 witness [[0,1,2,4],[0,2,5,6],[1,4,5,6],[0,2,5,6]] が反例（幾何検証 PASS）。L3 の書かれた論証（左端列の m=4 カタログ円が 5 石以上を載せる）は石が左端列を占有する前提を必要とし、満行配置は左端を避けられる。μ 値は m=4..22 の全てで不変（μ は最小サイズであり 16 石クラスの存在は最小値を動かさない）"
- type: depends_on
  target: K1641
  note: "円カタログ census（本 item で m=4..15 の出版値と全一致を再確認）・行キャップ L1・カタログ不使用幾何検証器 verify_witness_q5.py（byte-identical 使用）を継承"
- type: related
  target: K0833
  note: "構造対照: K0833 の (4,5) 欠損 witness 帯 m=5..20 と本 item の満行クラスは m=7..20 で共存（双方の極大安全配置が同時に存在）。m=4..6 は欠損クラスのみ"
- type: related
  target: K0857
  note: "m=21,22 では欠損クラスが不在（K0857/K1197）で満行 16 クラスのみ（m21-m22 実験の witness）。μ(4,21)=μ(4,22)=16 は両側から完全"
artifacts:
- path: research/experiments/four-row-q5-full-row-16-mstar-20261206/README.md
  role: proof
  note: "主張（m*=7・個数・エラータム・μ≤16 キャップ・サイズクラス構造図）・手法（カタログ簡約・hot-circle 枝刈り DFS）・多系統検証・範囲と限界"
- path: research/experiments/four-row-q5-full-row-16-mstar-20261206/scripts/mstar_search.js
  role: verifier
  note: "満行クラス witness/count 探索器（行別 delta 表・hot circle 枝刈り・witness モードは列反転対称性で半減・count モードはラベル付き全数）"
- path: research/experiments/four-row-q5-full-row-16-mstar-20261206/scripts/build_catalog.py
  role: verifier
  note: "整数正規化 A(x²+y²)+Bx+Cy+D=0（A>0・gcd 規約）による円カタログ完全構築・出版 census 交叉検証"
- path: research/experiments/four-row-q5-full-row-16-mstar-20261206/scripts/crosscheck_py.py
  role: verifier
  note: "Python 独立実装: m=4..7 全数カタログ判定 + m=5 全 625 構成のカタログ不使用直接 5 点組判定（第三系統）"
- path: research/experiments/four-row-q5-full-row-16-mstar-20261206/scripts/crosscheck_count.py
  role: verifier
  note: "独立ペアベース計数器（JS DFS と異なるアルゴリズム経路）: m=7: 257・m=8: 38,427 が JS count と完全一致"
- path: research/experiments/four-row-q5-full-row-16-mstar-20261206/output/counts_m4_13.txt
  role: data
  note: "サイズ 16 クラスの厳密個数（m=4..12 完了・m=4,5,6 は 0・m=12 は 2026-12-06 addendum・m=13 は addendum 予定）"
- path: research/experiments/four-row-q5-full-row-16-mstar-20261206/output/mstar_witnesses.jsonl
  role: data
  note: "witness 4 件（m=7・m=8 ブロック構成〔m≥8 全幅で有効〕・m=16 shifted-rows・m=21 正の対照）・幾何検証 4/4 PASS"
status: computed
---

# 4×m・q=5 安全な満行 (4,4,4,4) 16 石配置の最小幅 m* = 7

## 主張

満行配置（全行キャップ満杯の (4,4,4,4)・16 石）は各行がちょうど 4 石なので
空セル追加は必ず水平 5 点共線を作り、**安全性のみを課せば自動的に極大**。
q=5・4×m 盤について:

1. **m\* = 7**: 安全な満行配置が存在する最小幅。
   - m=4,5,6: 存在しない（完全列挙・0 件・2 系統で一致、m=5 はカタログ
     不使用の第三系統でも 0 件）。
   - m=7: witness `[[0,1,2,4],[0,2,5,6],[1,4,5,6],[0,2,5,6]]`
     （カタログ不使用 Fraction 幾何検証器で安全+極大 PASS）。
   - m ≥ 8: ブロック構成 `[[0,1,2,3],[0,1,2,3],[4,5,6,7],[4,5,6,7]]`
     （同 PASS）。安全性は石座標のみで決まり幅単調、極大性は自動なので
     m=7 witness も全 m ≥ 7 でそのまま有効。
2. **サイズ 16 クラスの厳密個数**（ラベル付き構成数）:
   m=4,5,6: 0 / m=7: 257 / m=8: 38,427 / m=9: 2,668,217 /
   m=10: 62,508,741 / m=11: 889,258,631 / m=12: 7,790,070,066
   （m=12 は 2026-12-06 addendum・m=13 は計算中・addendum で追加予定）。
   m=7・m=8 は JS DFS と独立ペアベース計数器の 2 算法で完全一致。
3. **μ(4,m) ≤ 16（全 m）**: 安全配置は空配置から貪欲に極大へ延長でき、
   行キャップ 4（L1）により極大安全配置は常に ≤16 石。よって経験則
   μ = 13+⌊(m−15)/2⌋（m=15..22 で成立）は m=23 以降に延長できない
   （m=23 で 17 を予測するがキャップ 16 を超えられない）。

## エラータム（K1641 L3）

K1641（および実験 four-row-q5-mu-minimal-maximal-20261204）の L3
「16 石（全行キャップ満杯）の配置は不安全である → 安全な極大配置は
高々 15 石 → Σ≤15 列挙は全体の完全列挙」について:

- **結論は m=4,5,6 では真**（本 item の完全列挙 0 件で機械確認）。
- **m ≥ 7 では偽**（上記 witness）。L3 の論証は「左端 5 列の m=4 カタログ円が
  満杯配置で 5 石以上を載せる」だが、これは石が左端列を占有する前提を
  必要とし、満行配置は左端を避けられる（m=7 witness が実例）。
  盤全体の満杯（4m 石）に対する L3 の論証は正当。
- 影響: **μ 値は m=4..22 の全幅で不変**。m=7..10 の出版
  「完全ヒストグラム」はサイズ 16 クラスを取りこぼしていた（本 item の厳密個数で補完）。
  m=4..6 のヒストグラムは元々完全。m12plus/m19/m19-s14/m21-m22 実験は
  L3 に依存せず影響なし。旧実験 README は一次資料として書き換えない。

## 根拠（有限完全列挙 + 多系統検証）

- 円カタログ: 整数正規化による完全構築、円数が K1641 出版 census と
  m=4..15 で全一致（5,10,17,28,39,62,85,112,139,170,209,250）。
- 簡約: 満行配置では水平行 4 石・非水平直線 ≤4 点 → 直線は自動安全。
  違反円は 5 石 = 盤上 5 点 → カタログ円のみ関与。安全 ⟺ 全カタログ円で
  Σ_y |R_y ∩ S_y(C)| ≤ 4。
- 探索: 行別 delta 表 + hot-circle 枝刈り DFS（2 行では違反不可・
  3 行目以降 cnt≥5 で枝刈り）。witness モード（列反転半減・早期終了）と
  count モード（ラベル付き全数）。
- 検証: (i) Python 独立反復（m=4..7 全数・m=7 個数 257 と first witness
  一致）、(ii) m=5 全 625 構成のカタログ不使用直接 5 点組判定で 0 件、
  (iii) 安全述語のサンプル一致（m=6,7,8 各 300 構成でカタログ述語と
  カタログ不使用述語が 300/300 一致）、(iv) 独立ペアベース計数器が
  m=7: 257・m=8: 38,427 で JS count と完全一致、
  (v) witness 4 件が出版幾何検証器（byte-identical・sha256 eea2d606）で
  4/4 PASS（m=21 は m21-m22 実験 witness の正の対照）、
  (vi) 決定性（witness モード再実行 byte-identical）。

## 範囲と限界

有限機械列挙（q=5・4×m・満行クラス・m=4..12 完了・m=13 は計算中で addendum で追加予定）。m=14,15 の個数は未計算
（外挿コスト大・kit で再開可能）。m ≥ 14 の存在は幅単調性から自明。
μ 値・M_{4,5} には影響なし。m=23 以降の μ は M_{4,5} 前線と同じ問題
（欠損 witness 再出現なら μ(4,23) ≤ 15、なければ μ(4,23) = 16）。
