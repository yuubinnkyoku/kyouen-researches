---
id: K2219
title: "satsearch.mjs の lo/hi 2語マスクは m≥65（n≥32）で不健全（JS 1<<32 ラップ・点 idx≥64 が点 idx−32 にエイリアス）: n=32 k=9 掃引は10点 t={−32,−31,−25,−16,0,8,18,20,22,+32} に復号し独立検証で s(32) ≤ 10 が成立 — 2121z 健全再探索（satcheck2.mjs・node-exact移植）で9点証人 t={−20,−10,−7,−4,−3,−1,1,19,32} が発見され s(32)=9 に解決。出版済み n≤31 結果は全て無影響。出版 k=9 証人7件はどれも n=32 に拡張しない。同種バグの Go 版（satsearch.go・uint64・m=65・シフト幅超過でビット消失）は 2236z エラータで解決（K2191 の一時的 s(32)=10 主張を撤回）"
kind: erratum
status: computed
date: 2026-12-12
experiment: research/experiments/parabola-s-extension-1830z-20261212/
topics: [verification, search-methods, maximal-safe, geometry]
aliases:
- satsearch mask aliasing bug m>=65
- s(32) <= 10 ten-point witness
- parabola witness extension analysis
relations:
- type: corrects
  target: K2200
  note: "K2200 §4 の「n=32..46 は k=9 証人探索のみで s=9 が確定する（1830z掃引実行中）」を撤回・修正。K2200 の本体結果（s(23..31)・n≤31）は無影響"
- type: extends
  target: K2200
  note: "n=32 の新しい情報: s(32) ≤ 10（10点証人・独立検証済み）+ 鳩の巣で s(32) ≥ 9 → s(32) ∈ {9,10} → 2121z 健全再探索で9点証人発見・s(32)=9 完全確定（K2200 表に n=32 列として反映済み）"
- type: corrects
  target: K2191
  note: "【2026-12-12 2236z】K2191 が一時記載した「n=32 は s=10（Go 探索で k≤9 完全不在・2,005,598,649n）」は、出版 Go ソルバー satsearch.go の uint64 マスク幅バグ（m=65 で点 idx=64 のビットが常に 0・Go のシフト幅超過は 0 を返す）による偽 UNSAT。9点証人（2121z）+ 第三系統検証（2236z エラータキット parabola-zerosum-go-mask-erratum-2236z-20261212・零和+Bareiss 幾何行列式）により s(32)=9 に訂正。本項の JS エイリアシング（mod 32 ラップ）と Go 版（シフト幅超過で 0）は「盤面サイズ > マスク語長」バグクラスの別様態"
artifacts:
- path: research/experiments/parabola-s-extension-1830z-20261212/output/erratum_n32_aliasing.md
  role: proof
  note: "エラータ本文: バグ機構・影響範囲・n=32 行の意味論・証人拡張解析・健全な再探索の方針"
- path: research/experiments/parabola-s-extension-1830z-20261212/output/search_log_reset7.jsonl
  role: data
  note: "n=32 k=9 行（nodes=102,948,929・witness_idx 10点・エイリアシング由来・s(32) ≤ 10 の根拠）"
- path: research/experiments/parabola-s32-determination-2121z-20261212/README.md
  role: proof
  note: "s(32)=9 の完全確定（9点証人・verify_new_witnesses.py と self-contained 検証の2系統・satcheck2.mjs 5インスタンス node-exact 較正・チャンク実行+チェックポイント記録）"
- path: research/experiments/parabola-s32-determination-2121z-20261212/scripts/satcheck2.mjs
  role: solver
  note: "independent_satcheck.mjs の Number 3語忠実移植（同一の木・m≤78 で健全・n=46 までの掃引に使用可）"
- path: research/experiments/parabola-s-extension-1350z-20261212/solver/independent_satcheck.mjs
  role: verifier
  note: "BigInt 単語マスクの独立実装（m=65 健全・n=25 k=8 で前方実装とノード数一致の較正済み）。s(32) 決定の本命エンジン"
- path: research/experiments/parabola-zerosum-go-mask-erratum-2236z-20261212/README.md
  role: proof
  note: "【2236z エラータ】同種バグの Go 版（satsearch.go・uint64・m=65）の一次記録: クロスレーン矛盾（K2191 の s(32)=10 vs K2200 の s(32)=9）の検出・9点証人の第三系統検証・バグ機構（uint64(1)<<64 == 0・W9 の8記録点の47三重組和に −32 なしで真の証人が棄却される）・影響範囲査定（n≤31 無影響・n=32 は k=9 行のみ無効・インスタンスの7,116零和4点組は独立列挙と一致）"
scope: "放物線盤（m=2n+1）の飽和安全集合探索エンジンの健全性。satsearch.mjs（出版 Go 移植）は n≤31（m≤63）で健全・n≥32（m≥65）で不健全。影響した実行は1830z掃引の n=32 の1行のみ（n=33..35 は kill 断片で廃棄・結果なし）。出版済み結果への影響は皆無。【2236z 追記】出版 Go 実装 satsearch.go も m≥65（n≥32）で不健全（uint64・シフト幅超過でビット消失）。Go レーンの n=32 k=9 完全不在主張（2,005,598,649n・go_search2.json）はこの バグによる偽 UNSAT で、2236z エラータ（K2191 訂正）で解決。n≤31（m≤63）の Go 結果は無影響（n=31 k=8 の 1,048,567,599n は独立 JS 実装とノード数一致）"
evidence: "機構: maskHi は 1<<(idx−32) で構築され、JS のシフトは mod 32 で丸まるため idx=64 → 1<<32 = 1 = ビット0（点 idx=32 と共有）。triples も同一写像で構築されるためエンジンは商盤面（点 p≥64 を p−32 と同一視）を探索する。n=32 k=9（nodes=102,948,929）の解マスクは9ビットだが共有ビットから10点 t={−32,−31,−25,−16,0,8,18,20,22,+32} に復号。verify_new_witnesses.py（零和+一般化円行列式+飽和の独立 Python 述語）で10点すべて安全・飽和と検証 → s(32) ≤ 10。鳩の巣（65−9=56 ≤ C(9,3)=84・65−8=57 > C(8,3)=56）で s(32) ≥ 9。拡張解析: 出版 k=9 証人7件（n=25..31）の三重組和のブロッキングを計算し、n=32 に延びるものなし（n=26 証人は n'=27 へ・n=30 証人は n'=31 へ拡張・既知値と整合。n=31 証人は 18+9+5=32 で −32 をブロックするが +32 をブロックする三重組なし）。n≤31 無影響の根拠: m≤63 → 最大 idx 62 → maskHi ビット ≤ 30 → ラップなし。出版 Go 実装は m≤33 の盤面のみ実行"
solution:
  board: 放物線盤 [−n,n]（零和4点 = 共円）
  level: strong
  outcome: conditional
  classification: [erratum, witness-upper-bound]
  coverage: "s(32)=9 完全決定（9点証人・2121zキット・K2200 反映済み）。n≥33 の掃引は未実施（satcheck2.mjs は m≤78 で健全）"
  conditions: "エラータ: satsearch.mjs の n≥32 使用禁止。s(32) ≤ 10 は実盤面での独立検証に基づきエンジンバグに依存しない"
  verification: [independent-python-predicates, zero-sum, generalized-circle-determinant, saturation]
  certificate: "9点証人 t={−20,−10,−7,−4,−3,−1,1,19,32}（s(32)=9・2121z・verify_new_witnesses.py SAFE+SATURATED・size 9 maximal）+ 10点証人 t={−32,−31,−25,−16,0,8,18,20,22,32}（s(32)≤10・上界として置き換え）"
  independent_check: "証人は検証器が盤面 t∈[−32,32] で直接再計算（エンジン出力を信用しない）"
  note: "エンジン移植時の規約: 語長の暗黙仮定（点数≤64）を超える最初の盤面サイズで証人サイズ照合を含む smoke 検証を行うこと。今回は証人サイズ異常（k=9 で10点）が即座に検出に寄与"
---

# satsearch.mjs マスクエイリアシング（m≥65）と s(32) ≤ 10

## 1. バグの機構と影響範囲

`satsearch.mjs`（出版 Go ソルバーの Node.js 移植・sha256 e8c02278…）は
マスクを lo/hi 2語（各32ビット）に分割し、点 idx ≥ 32 は
`1 << (idx − 32)` で maskHi に格納する。JavaScript のビットシフトは
シフト量を mod 32 で丸めるため `1 << 32 === 1` となり、
**idx = 64（n=32 盤の t=+32）はビット0（idx=32・t=0）にエイリアスする**。
一般に m ≥ 65 で点 p ≥ 64 が点 p−32 にエイリアスする。

triples テーブルも同一写像で構築されるため、エンジンは「点 p ≥ 64 を
p−32 と同一視した商盤面」を探索する。k=9 探索の解は9ビットマスクで、
復号は共有ビットから両点を報告する（n=32 では9点または10点に復号）。

**影響範囲**:

- n ≤ 31（m ≤ 63）は健全（最大 idx 62 → ビット ≤ 30）。出版済みの
  15探索較正（n=15..22）・s(23..30) 確定・n=31 k=9 証人（1550z）・
  n=31 k=8 完全不在（1830z）は **すべて無影響**。
- 出版 Go 実装は当時 m ≤ 33 の盤面のみ実行だった（無影響）。
  【2236z 追記】その後 Go レーンが n=32（m=65）を実行し、Go 版の
  マスク幅バグ（§6）で偽 UNSAT が出た。エラータキット
  `parabola-zerosum-go-mask-erratum-2236z-20261212` 参照。
- 影響した実行は1830z掃引の n=32 の1行のみ。n=33..35 の行は
  kill による書き込み断片として廃棄（結果は存在しない）。

## 2. n=32: s(32) ≤ 10 の成立（2121z に s(32)=9 で解決）

n=32 k=9 ライン（nodes=102,948,929）の witness_idx は10点
t={−32,−31,−25,−16,0,8,18,20,22,+32} に復号した。この集合は
**実盤面で独立検証され安全かつ飽和**（verify_new_witnesses.py:
全4点部分集合が零和・一般化円行列式の両述語で禁止されず・
全外点ブロック済み・size 10 maximal）。よって:

- **s(32) ≤ 10**（構的証人・エンジンバグに依存しない独立検証）。
- 鳩の巣補題で s(32) ≥ 9（k=8 は 57 > 56 で先験的不可能）。
- **s(32) ∈ {9, 10}**（当時）。エイリアス探索は最初の9ビット解で停止する
  ため、実9点解の存在/不在を示さない。→ **2121z 解決**: 健全エンジンに
  よる再探索（§4）で実9点解 t={−20,−10,−7,−4,−3,−1,1,19,32} が発見され
  **s(32)=9** が確定した。

## 3. 証人拡張解析（n=32 への無料の道は閉じている）

安全性は盤面非依存なので、盤面 n の証人が新点 ±(n+1..n') を
すべてブロックすれば盤面 n' の証人になる。出版 k=9 証人7件で
三重組和のブロッキングを計算した結果:

- n=26 証人は n'=27 に・n=30 証人は n'=31 に拡張（既知値 s(27)=9・
  s(31)=9 と整合する別証人）。
- **n=32 に拡張する証人はなし**。n=31 証人 t={−31,−27,−1,1,2,3,5,9,18}
  は 18+9+5=32 で t=−32 をブロックするが、t=+32 をブロックする
  和 −32 の三重組を持たない。

## 4. s(32) の決定（2121z 着地: s(32)=9）

`independent_satcheck.mjs`（1350z・BigInt 単語マスク・逆順序DFS）は
`1n << BigInt(r)` でラップがなく m=65 で健全。較正済み
（n=25 k=8: found=false/exhausted=true/nodes=155,782,435 が前方実装と
完全一致）。

**2121z 着地: s(32)=9。** 同実装の Number 3語忠実移植
`satcheck2.mjs`（同一の木・n=23/24/25 で original と node-exact・
witness-exact・n=25 k=8 は出版較正値に一致・チャンク実行+
チェックポイント機構・m≤78 で健全）で n=32 k=9 を探索
（limit 1e12・7チャンク・計~28分・2回のコンテナリセットを挟むも
進捗喪失なし）し、**1,022,676,845 nodes で9点証人
t={−20,−10,−7,−4,−3,−1,1,19,32} を発見**（first-witness-stop）。
証人は verify_new_witnesses.py（両述語+飽和）と self-contained 検証
（安全3定式化+飽和2定式化）の2系統で検証済み。鳩の巣下界
（k=8: 57>56）と併せて **s(32)=9 完全決定**
（キット `parabola-s32-determination-2121z-20261212/`・K2200 反映済み）。

今後の n≥33 掃引は独立実装（または3語マスク版）で行うこと
（satcheck2.mjs は m≤78 で健全・k=9 計数可能域 n≤46 まで対応可）。

## 5. 教訓

語分割マスクは語長の暗黙仮定（ここでは点数 ≤ 64）を伴う。
盤面サイズが仮定を超える最初の値での smoke 検証には
**証人サイズの照合**（k 点探索は k 点証人を返すべき）を含める
こと。本件ではサイズ異常（k=9 に対し10点）がバグの即座検出に
直結した。検証器（verify_new_witnesses.py）はサイズを暗黙検査
しないため、サイズ照合は明示的に行う必要がある。

## 6. 同種バグの Go 版（satsearch.go・uint64・2026-12-12 2236z エラータ）

Go レーンが 2026-12-12 22:10Z に出版した go_search2.json の n=32 エントリは
「k=9 完全不在（exhausted=true, found=false, 2,005,598,649n）+ サイズ10証人」
として **s(32)=10** を主張し、2121z レーンの s(32)=9（22:28Z 出版）と
main 上で直接矛盾した。2236z レーンが第三者として検出・解決した:

- **第三系統検証**: スクラッチ独立実装（零和 + Bareiss 整数4×4行列式の
  幾何共円述語・出版コードと無共有）で9点証人
  t={−20,−10,−7,−4,−3,−1,1,19,32} が安全（0/126 零和・幾何共円0）かつ
  飽和（外点56/56ブロック・幾何交叉一致）と再確認 → s(32)=9 が確定。
- **バグ機構（JS 版との差分）**: satsearch.go は単語 uint64 マスク
  （`uint64(1) << uint(p)`）。Go 仕様ではシフト量は「1回ずつ n 回シフト」
  として定義され、シフト幅（64）以上のシフトは **0 を返す**（JS の
  mod 32 ラップとも C の未定義動作とも異なる第三の様態）。
  m=65 で点 idx=64（t=+32）のビットが常に 0 になり、t=+32 を含む
  飽和集合はマスク上表現できない。W9 の記録される8点の3重組和は
  47値に圧縮され −32 を含まないため、腐化した saturated() は真の
  証人を棄却する（偽 UNSAT）。
- **影響**: n≤31（m≤63）の Go 結果は無影響（n=31 k=8 の
  1,048,567,599n は独立 JS 実装と一致）。n=32 の k≤8 行は鳩の巣で
  先験的に真。無効なのは n=32 k=9 行のみ。インスタンス生成は健全
  （零和4点組 7,116 個は独立列挙と一致）。
- **帰結**: K2191 の「n=32 は s=10」「s=9 ブロックは n=25..31」を
  s(32)=9・ブロック n=25..32（長さ8）に訂正。エラータキット
  `parabola-zerosum-go-mask-erratum-2236z-20261212/` が一次記録。

教訓の追加: 語長の暗黙仮定は移植先言語ごとに異なる失敗様態で現れる
（JS=mod ラップ・Go=0・C=未定義）。**m > 語長 の assert と証人サイズ照合は
実装言語に依らず必須**。Go 版は witness_popcount_check フィールドを
出力に含んでおり、サイズ照合を行っていれば即座に検出可能だった。
