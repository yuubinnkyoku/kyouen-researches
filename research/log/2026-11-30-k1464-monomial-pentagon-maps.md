# 2026-11-30 K1464: 単項式超楕円 M_d の pentagon 写像 (定理PM・補題DV・ミラー輸送・定理CT)

## 経緯

- 着手時 HEAD `e87943bc` (K1460)。`id: K1464` は search_code で不在を確認
  (一致 1 件は K1460 log のレジューム言及のみ)。
- K1460 レジューム候補 (a)「K1458 残務 monomial 版定理A」の前段として、
  monomial hyperoval の pentagon 点の閉形式が存在しないこと着手。
  K1453 定理A′ (4-subset δ 閉形式) を合成するだけで 4 カテゴリ全部の
  pentagon が閉形式で書け、共点性が形式指数 D で全称証明できることを
  発見 → K1454 系H の monomial 一般化として K1464 を編成。
- 探索中に 2 度の env リセットで作業 tree を喪失 (kit は会話内から再構成)。
- **定理CT の発見**: probe N4 (hexagon 6 pentagon 点検査) の初回実装で
  ペアリング不一致があり、修正のデバッグ中に「d=2^{h−1} では 6 点が
  すべて INF に一致する」行が判明。原因を追及し {P(t)}∪{N} ⊂ X²+YZ
  (nucleus INF) の conic 軌跡として手証明で確定 (M_2 の XZ+Y²/N の
  ミラー)。K1458 N5b の pentagon_coincident 退化行の説明にもなる。

## 成果 (K1464・PROVEN・全称)

- **定理PM**: par4+N → Wp=δ4(a,b,c,u)×δ3N(a,b,c)、par4+INF →
  Wi=δ4×δ3I、par3+INF+N → Wn=δ2(a,b)×δ3N(a,b,c) (12 項明示展開)、
  par5 → U=δ4(a,b,c,u)×δ4(a,b,c,v)。共点性は dot-product 恒等式を
  GF(2) 形式指数 (c1,c0)=c1·D+c0 で機械証明 → 全 d に厳密。
  座標単項数 Wp/Wi=132・Wn=12・U=588、D=2 で K1454 系H に正確帰着。
- **補題DV**: 全座標が各 d で Δ₄ (Wp/Wi)・Δ₃ (Wn)・Δ₅ (U) で可除
  (substitution 核イデアル論法)。
- **ミラー輸送**: τ(Wp^(d)(t)) = Wi^(d')(t^d) (d'=2^h/d)。
  K1453 定理B の pentagon 写像レベルへの昇格。
- **定理CT**: d=2^{h−1} で {P(t)}∪{N} ⊂ X²+YZ=0・nucleus INF・
  hexagon {P(t1..t5),N} は 6 pentagon 点すべて INF に一致
  (K1455 定理D6c の適用)。

## 検証

- probe_k1464.py **13/13 PASS** 約 31s (S1 K1453 A′ 再現・S2-S5 共点+
  alt-pair 整合・S6 D=2 帰着・S7 対角消失・S8 fingerprint・N1/N1b
  機構一致 全列挙 q=8 d=4,6 / q=16 d=8・N2 標本 q=32 d=2,4,6,8,16 /
  q=64 d=2,32 / q=128 d=2,4,6,8,16,32,64・N3 ミラー・N4 hexagon:
  d=2^{h−1} 行のみ conic_coincident_INF=checked、他は 0)。
  2 走 byte 同一 out sha256 `0d4b97e0…`。
- verify_k1464.py **7/7 ALL_OK** 約 10s (第二既約多項式を実行時探索・
  直線を点三重積 cross product で構成 (chord 閉形式不使用)・共点を
  3 直線係数の行列式で判定・conic を 5×5 小行列式・nucleus を接線交点
  で計算 (probe の RREF/polar-kernel と独立)・V2 は GF(8)^5 完全
  32768+4096+512 タプル・V6 は定理CT の全称機械確認)。
  2 走 byte 同一 out sha256 `a167e2e7…`。
- 開発バグ 5 件は PROOF.md §5 開示 (substitution 両スロット誤り・
  probe N3 の d' を field pw で計算・probe N4 ペアリング不一致 (これが
  定理CT の発見経路)・verify polar 係数順序不一致・JSON の elapsed_s
  で 2 走同一性破壊 → 出力から除去)。
- env リセット 2 回で kit を再構成 (byte は会話ログから復元し再実行で
  hash 一致を確認)。

## 改番

- 出版直前の再確認で並走レーンの `K1461-gq22-blocking-number-and-s1-parity.md`
  (doily ブロッキング数) が見つかった (当初の search_code `id: K1461` は
  インデックス遅延で不一致だった・K1453/K1454 衝突の再発)。
  本項を **K1461 → K1464 に改番** (item・PROOF・MANIFEST・log・K1453/K1454
  relation の全参照を更新)。

## 出版

- experiment dir `research/experiments/ag2q-monomial-pentagon-maps-20261130/`
  (PROOF.md・probe・verify・fresh_run.sh・MANIFEST・out 2 件 + stdout 2 件)
  + K1464 item + K1454 item 更新 (scope 残務閉鎖・relation) + K1453 item
  更新 (relation) + 本 log。1 commit。
- push 直前に最新 main を再取得し `id: K1464` の不在を再確認
  (hourly 並走注意)。fetch-back で byte 検証。
- check.py/build.py は sandbox に repo 全体が無く未実行 (開示)。

## レジューム (着手前に必ず最新 main 再取得・hourly 並走注意)

- 次の K 番号は **K1465** (K1462=doily 盤カタログ・K1463=W(3,3) スペクトル・K1461→本項の改番 K1464。search_code で `id: K1465` の実在を必ず確認)。
- 候補 (情報価値順):
  (a) **K1458 残務 (a) の本体**: monomial hexagon {P(t1..t5),N} の
      6 pentagon 点 {5 Wp, U} の 6×6 Veronese 行列式 det6 の閉形式。
      入力点は定理PM で閉形式済み・補題DV で Δ-可除性既知・
      定理CT で d=2^{h−1} 行は det6≡0 (6 点が INF に縮退) と説明済み。
      d=2 の Δ₅² (K1458 定理A) の一般化か、d 依存の新因子かが焦点。
  (b) Wp/Wi/U の σ-型対称簡約表現 (D 線形指数の対称関数環での整理)。
  (c) 定理CT の残り hexagon 型 ({6 有限点}・{5 有限+INF}・{4+INF+N})
      の d=2^{h−1} での様子。
  (d) K1453 §5 開放問題 7 件 (Segre per-line 計数の軌道特徴付け等)。
- 作業 tree `/home/user/work/kfast41/` は env リセットで消滅し得る
  (kit は main 出版 byte から再構成可・fresh_run.sh で probe ~31s +
  verify ~10s)。
- push は `github_app.push_files` (内容は sandbox から読込)・fetch-back
  は get_file_contents の resource.text で byte 比較。
- **標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN・verdict 不消費。**
