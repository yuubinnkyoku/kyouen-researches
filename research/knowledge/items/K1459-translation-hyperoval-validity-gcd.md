---
id: K1459
title: "2べき単項式超楕円 M_{2^i} の妥当性の全称定理: M_{2^i} が PG(2,2^h) の hyperoval ⟺ gcd(i,h)=1。共線3点組は閉公式 q(q−1)(2^g−2)/6 (g=gcd(i,h)) で全確定し、K1458 の monomial 妥当性表・col 観察値の全行を全称説明。あわせて K1458 item の「q=16 は d=2 のみ」を d=2,8 に訂正 [PROVEN・全称 q=2^h, 1≤i≤h−1 / d=6 は EXHAUSTIVE/observed]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称] 定理V: M_{2^i} = {(t^{2^i}, t, 1)} ∪ {N=(1,0,0), INF=(0,1,0)} が PG(2,2^h) の hyperoval ⟺ gcd(i,h)=1。証明: λμ≠0 直線上の 3 点 P(a),P(b),P(c) の共線は (a+b)^{2^i−1} = (a+c)^{2^i−1} = (b+c)^{2^i−1} = μ/λ と同値 (差のキャンセル + char 2 の (a+b)^{2^i} = a^{2^i}+b^{2^i})、根群は x^{2^i−1}=1 の根 = GF(2^g)^* (g=gcd(i,h)、gcd(2^i−1,2^h−1)=2^g−1)。g=1 では剰余類が 1 元で a+b=a+c ⟹ b=c の矛盾。g≥2 では F_{2^g} ⊆ GF(2^h) 全点が直線 X+Y=0 に乗る (|F_{2^g}| ≥ 4)。λ=0/μ=0 直線は ≤2 点。"
- "[PROVEN・��称] 定理T: M_{2^i} の共線 3 点組数 T = q(q−1)(2^g−2)/6 (g=gcd(i,h)、g=1 で 0)。順序つき共線 3 点組と「F_{2^g}^* 剰余類 × 類内順序対 (p,q), p≠q × a ∈ F_q」の全単射 (p+q も自動的に類内)。4 つの K1458 実測値を閉形式で再現: (16,4)→80・(64,4)→1344・(64,16)→1344・(64,8)→4032。"
- "[PROVEN・全称] 系L: ν=0 直線 X^{2^i}+uX=0 の M 交点数は u ∈ im(x^{2^i−1}) なら 2^g ({0} ∪ c·F_{2^g}^*)、そうでなければ 1 (P(0) のみ)。2^g 点直線は (q−1)/(2^g−1) 本。"
- "[EXHAUSTIVE/observed] d=6 (Segre 型) は h 奇数 (3,5,7) で VALID・h=4 で無効 (全数列挙)。完全な単項式 o-polynomial 分類 (2べきは gcd 条件のみ・d=6 は h 奇数のみ) は外部文献による既知結果で本項の証明には含めない。"
relations:
- type: extends
  target: K1458
  note: monomial 妥当性表 (N5a) と col 観察値の全行を定理V/T で全称昇格。「d-q 片側拘束は予想の素材」を閉鎖。K1458 item の「q=16 は d=2 のみ」を d=2,8 に訂正 (erratum)。
- type: depends_on
  target: K1453
  note: M_d の点集合定義・定理B (mirror M_{2^i} = τ(M_{2^{h−i}})) を再確認・利用 (gcd(i,h)=gcd(h−i,h) と整合)。
- type: extended_by
  target: K1460
  note: 定理T の第2証明 (φ_u の一律繊維による直線センサス) と、3..2^g−1 点直線の不存在が K1460 で全称証明された。残務 (c)「3 点ちょうどの直線の閉公式」は閉鎖 (存在しない)。
- type: extended_by
  target: K1480
  note: 定理V (translation hyperoval ⟺ gcd(i,h)=1) の系A として組み込まれ、非零 t 規約の P(0) 補正計数 T_nonzero が全称証明された (定理R/T')。
- type: extended_by
  target: K1481
  note: gcd 条件を満たす 2^i が全センサス (q∈{8,16,32,64,128}・全指数) で hyperoval を与えることが確認され、2^i 以外の既知族 (Segre・CN3・Glynn) と追加逆元対が同定された。
artifacts:
- path: research/experiments/ag2q-2power-hyperoval-validity-20261130/PROOF.md
  role: proof
  note: 定理V/T・系L の完全証明・K1458 表の全行の説明・erratum・開発バグ 6 件の開示
- path: research/experiments/ag2q-2power-hyperoval-validity-20261130/probe_k1459.py
  role: verification
  note: 主実装 9/9 PASS (S1 整数恒等式・S2 核/根群・N1/N2 全数列挙 h=3..7・N3 系L・N4 K1458 表 byte 再現・N5 全行 gcd 説明・N6 mirror・N7 d=1 スコープガード)。2走 byte 同一 out sha256 89194ebf…
- path: research/experiments/ag2q-2power-hyperoval-validity-20261130/verify_k1459.py
  role: verification
  note: 独立実装 8/8 ALL_OK (探索第 2 既約多項式・log/exp 表・原始元探索・行列式不使用の直線交点計数)。2走 byte 同一 out sha256 80550374…
- path: research/experiments/ag2q-2power-hyperoval-validity-20261130/out/probe_k1459.json
  role: output
- path: research/experiments/ag2q-2power-hyperoval-validity-20261130/out/verify_k1459.json
  role: output
- path: research/log/2026-11-30-k1459-2power-hyperoval-validity-gcd.md
  role: completion
  note: 経緯 (K1458 出力の q16d8 矛盾検出から着手)・検証・erratum・残務
scope: PG(2,q) 標数 2・d = 2^i (1 ≤ i ≤ h−1) の monomial M_d に限る全称命題 (q=2^h, h≥2)。d=6・一般単項式の完全分類は観察/外部文献層。LS/一般 6-arc・δ 塔・monomial 版 Veronese 行列式 (K1458 残務) は対象外。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
---

# K1459: 2べき単項式超楕円の妥当性 = gcd 条件

## 主張

M_{2^i} = {(t^{2^i}, t, 1)} ∪ {N, INF} が PG(2,2^h) の hyperoval であるのは
gcd(i,h)=1 のとき、かつそのときに限る。さらに共線 3 点組の個数が
q(q−1)(2^g−2)/6 という単一の閉公式で確定する。

## 中心的な構造

- 共線判定が「3 つの差が同一の剰余類 c·F_{2^g}^* に入る」ことに帰着し、
  剰余類 (q−1)/(2^g−1) × 類内順序対 (2^g−1)(2^g−2) × a ∈ F_q の
  積構造で全数確定する。g=1 は剰余類が 1 元になる退化として hyperoval 性を
  即座に与える。
- Frobenius 冪の固定体 GF(2^gcd(i,h)) と乗法群の剰余類分解が全てを運ぶ
  (整数恒等式 gcd(2^i−1,2^h−1)=2^gcd(i,h)−1 が両者の橋)。
- K1458 の妥当性表の見かけの「d-q 片側拘束」は、h=3,5,7 が素数だったこと
  と h=4,6 での gcd の失敗の組合せで完全に説明される。
- h=4 の d=8 は VALID (gcd(3,4)=1・mirror τ(M_2)) で、K1458 item 本文の
  「q=16 は d=2 のみ」は誤記 (probe 出力自体は正しく VALID と出していた)。

## 検証

- probe 9/9 (固定既約多項式・carry-less 乗法表・全 C(q+2,3) 列挙)。
- 独立 verify 8/8 (探索第 2 既約多項式・log/exp 表・行列式を使わない
  直線交点計数)。両 2 走 byte 同一、全 (h,d) で値一致。

## 限界・残務

- d=6 (Segre 型, h 奇数) の妥当性は観察層 (完全分類は外部文献)。
- K1458 残務「monomial 版定理A (pentagon 像の Veronese 閉形式)」は未解決の
  まま (ただし対象 (q,d) の集合が全称確定した)。
- 共線 3 点組を持つ直線のうち 3 点ちょうどのもの: 【2026-11-30 K1460 で
  閉鎖】存在しない (全 3 点以上直線はちょうど 2^g 点)。
