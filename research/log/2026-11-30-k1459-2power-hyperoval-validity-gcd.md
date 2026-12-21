# 2026-11-30 K1459: 2べき単項式超楕円の妥当性全称定理 (gcd(i,h)=1)・共線3点組閉公式・K1458 erratum

## 経緯

- 着手時 HEAD `82b82f6e` (K1458 + 長期レーン第19ホスト検証log)。毎回の手順通り
  最新 main・AGENTS.md・`id: K1459` 不在 (search_code 2 種) を確認後に着手。
- K1458 のレジューム候補 (a)「monomial hyperoval 内 pentagon 像の全称化」を
  見たところ、まず妥当性表そのもの (どの (q,d) が hyperoval か) が観察層の
  ままであることに着目。K1458 item 本文の「q=16 は d=2 のみ」が
  **自実験の出力 (out/probe_k1458.json N5a: q16d8='VALID') と矛盾**している
 ことを検出したのを機に、2べき単項式の妥当性を全称定理化する方向へ切り替え
  (こちらが先: 対象 (q,d) の集合が確定しないと pentagon 像の全称化の土台が
  不確かになる)。
- 手計算で、共線 3 点組が「3 つの差の同一剰余類」構造を持つことと、K1458 の
  4 つの col 実測値 (80, 1344, 4032, 1344) が閉公式 q(q−1)(2^g−2)/6
  (g=gcd(i,h)) で全部再現できることを確認してから実装着手。

## 成果 (K1459・PROVEN・全称)

- **定理V**: M_{2^i} が PG(2,2^h) の hyperoval ⟺ gcd(i,h)=1。
  証明の核: λμ≠0 直線上の 3 点共線 ⟺ 3 つの差が全て x^{2^i−1}=μ/λ の
  根集合 S_u に入る。S_u は空か剰余類 c·F_{2^g}^* (g=gcd(i,h))。
  g=1 では剰余類が 1 元 → 差が一致 → 矛盾。g≥2 では F_{2^g} 全点が
  直線 X+Y=0 に乗る。
- **定理T**: 共線 3 点組 = q(q−1)(2^g−2)/6。順序つき 3 点組と
  (剰余類, 類内順序対, a) の全単射。
- **系L**: ν=0 直線族 X^{2^i}+uX=0 の 2^g 点条件と (q−1)/(2^g−1) 本。
- **K1458 表の全行説明**: h=3,5,7 素数 → 全 2べき VALID、h=6 は i=5 (d=32) のみ、
  h=4 は i=1,3 (d=2,8)。4 つの col 値も閉公式で再現。
- **erratum**: K1458 item「q=16 は d=2 のみ」→ 正しくは **d=2,8**
  (gcd(3,4)=1・K1453 定理B の mirror M_8=τ(M_2) からも裏付け)。K1458 item を
  訂正 (実験 log・out は一次資料として不改変)。

## 検証

- probe_k1459.py 9/9 PASS (S1: 整数恒等式 h≤24 全件・S2: 核=GF(2^g)・
  N1/N2: h=3..7 全 i の全 C(q+2,3) 列挙で定理V/T・N3: 系L・N4: K1458 表
  byte 再現・N5: 全行 gcd 説明・N6: mirror・N7: d=1 スコープガード)。
  2走 byte 同一: out/probe_k1459.json sha256
  `89194ebfd81efcedfdc96be40f10dcde8e1d9810bae7b822a1831ad12f7fcc58`。
- verify_k1459.py 8/8 ALL_OK。独立路線: 探索第 2 既約多項式
  (h=3..7 → 0xd/0x19/0x29/0x49/0x89)、log/exp 表 + 探索原始元、
  **3×3 行列式を一切使わない**直線交点計数 (点対→直線→正規化辞書→
  C(k,2) から k 復元)。2走 byte 同一: out/verify_k1459.json sha256
  `805503740520e8b9acb4a48a31a0746f64e16753013d922a546f27e20132dc11`。
- 両実装の妥当性・col 値は全 (h,d) で一致 (80/1344/4032/1344 を含む)。
- 開発バグ 6 件は PROOF.md §10 に開示 (N7 期待値 C(q+2,3)→C(q,3)、
  verify 原始元探索の置換、out からの elapsed_s 削除で 2 走 byte 同一を厳密化等)。

## 出版

- experiment dir `research/experiments/ag2q-2power-hyperoval-validity-20261130/`
  (PROOF.md・probe・verify・fresh_run.sh・MANIFEST・out 2 件)。
- K1459 item `research/knowledge/items/K1459-translation-hyperoval-validity-gcd.md`。
- K1458 item 更新 (alias の「q=16 は d=2 のみ」訂正・relations に K1459
  (extended_by) 追加・残務の「予想の素材」を昇格済みに訂正)。
- check.py/build.py は sandbox に repo 全体 (uv lock 環境) が無く未実行
  (例時通り開示)。push 前に HEAD `82b82f6e` 再確認・`id: K1459` 不在再確認
  → 1 commit・fetch-back byte 検証 (結果は本 log 更新または次回 log に記録)。

## レジューム (着手前に必ず最新 main 再取得・hourly 並走注意)

- 次の K 番号は **K1460** (search_code で `id: K1460` の実在を必ず確認)。
- 候補: (a) d=6 (Segre 型) の h 奇数 ⟺ hyperoval を repo 内証明体系で示す
  (観察層 h=3,5,7 有効・h=4 無効は今回確保済み)。(b) K1458 残務
  「monomial 版定理A (pentagon 像の Veronese 行列式閉形式)」— これが本線。
  対象 (q,d) は K1459 で全称確定済み。(c) 定理T の 3 点ちょうど直線の
  個数の閉公式。(d) 共線 3 点組構造の δ 塔 (K1453 δ(S)) との接続。
- 作業tree `/home/user/work/kfast40/` は env リセットで消滅し得る
  (kit は main 出版 byte から再構成可・fresh_run.sh で probe ~40s + verify ~60s)。
- **標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN・verdict 不消費・nodes/wall は bookkeeping。**
