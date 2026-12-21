# w76: PGL(2,q) の S3 部分群の完全分類と raw count の全称閉形式（定理 A-E）

日付: 2026-12-02。前段: w75 (K1548)。

## 内容

G = PGL(2,q)、P = P1(F_q)、H = <sigma, tau> は S3（tau sigma tau = sigma^2）。
w75 は素数幂 8 体の有限会計だった。本稿は類分類・類サイズ・fixfree・
raw count R = (1/6) * sum_H fixfree(H)（対 (H, 自由 H 軌道) の総数）を
全称定理として確定し、独立実装（w76.js。GF(p^n) から全要素構築、
PGL 位数 closure 検査つき）で 18 体
q in {5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,49} を機械検証した。

## 定理（proof.md、証明 + 機械検証）

- 定理 A（類分類・類サイズ）: S3 の共役類は (sigma の flavor, tau の flavor) で
  完全決定。|N_G(H)| = 12（奇 q、char 3 以外）、6（char 2 と char 3）。
  類サイズ = q(q^2-1)/12（奇）、q(q^2-1)/6（char 2, 3）。
  classSize = |G|/|N_G(H)| を N_G(H) 全要素実測により 18/18 検証。
- 定理 B（fixfree の類別閉形式）: (s,s): q-7、(s,n): q-1、(n,s): q-5、
  (n,n): q+1（奇 q）。char 2: (s,u): q-4、(n,u): q-2。char 3: (u,s): q-3。
  18/18 一致。
- 定理 C（raw count の全称閉形式、任意の q = p^n）:
  R/|G| = [3|q-1](q-4)/36 + [3|q+1](q-2)/36（char != 3）、(q-3)/36（char 3）。
- 定理 D（軌道重量恒等式）: 6 点集合軌道 O について
  sum_O s(K_O)/|K_O| = R/|G|、
  N_exact = 6 R/|G| - 6 * sum_{|K|>6} s/|K|。
  w74 出版センサス 18 体の [6] 型軌道と重量（S3:1, S4:4, D12:1, S5:10,
  A5:0, C6:0）で 18/18 一致。
- 定理 E（char 2 の全称 N_exact、すべての q = 2^n）:
  N_exact = [3|q-1](q-4)/6 + [3|q+1](q-2)/6。吸収軌道なし
  （Dickson 分類 + 核自明性で K は S6 に埋め込み、位数と w75 の char 2 補題で
  Borel/dihedral/subfield/A5 を排除）。q=8,16,32 で 1,2,5 を再現。

## w75_s3classes.json の訂正（結論への影響なし）

独立実装で次が誤りと確定した（w75 の一次記録は AGENTS.md 方針により改変しない）。

- q=8: classSize 56 -> 84（|PGL(2,8)|/6。56 は位数 9 の正規化群を意味し
  H <= N_G(H)、|H| = 6 と矛盾）
- q=9: classSize 36 -> 120（|PGL(2,9)|/6。36 は位数 20 を意味し矛盾）
- B_free の注記 "|N_G(H)|=12 in all 7 bodies" ->
  12（奇 q、char 3 以外）/ 6（char 2 と char 3、すなわち q=8,9,16,27,32）。
  q=16 (680), 25 (1300), 27 (3276), 32 (5456), 49 (9800), 13 (182) の
  classSize は最初から正しい。

nExact / contribution / total / census 一致の記録は |G|/6 分母で計算されて
いるため本訂正の影響を受けない（例: q=8 の contribution 1 = 84*1/84 と整合）。

## 観測（computed、18/18、全称は未主張）

- 奇 q（q >= 7）では [6] 型の D12 軌道がちょうど 1 個（13 体すべて）。
- S4（八面体）吸収軌道は q = 1 mod 4 のときのみ出現
  （q=9 は出現、q=7,19,23,27,31 は不出現、18/18）。
- 奇 q の N_exact: 5:0, 7:0, 9:0, 11:1, 13:0, 17:1, 19:2, 23:3, 25:3,
  27:4, 29:3, 31:4, 37:4, 41:5, 49:6。

## ファイル

- proof.md: 定理 A-E の証明。
- w76.js: 独立検証器。node w76.js で LEVEL1（18 体）と定理 D 照合を再実行。
- outputs/w76_level1.json: LEVEL1 の機械読み取り値（類別 classSize/nGH/fixfree、
  R/|G|、閉形式照合、allMatch）。
- outputs/w76_theoremD.json: w74 出版センサスに対する定理 D の照合値。

## 開示

- 実行環境: Vibe sandbox（決定論的、Math.random 不使用）。GF 構築は既約判定
  x^(p^n) = x mod f と gcd(f, x^(p^(n/r)) - x) = 1（素因子 r すべて）で検査、
  add/mul/inv 表の self-test つき。PGL 位数 q(q^2-1) を closure 検査。
- 工程: S3 列挙は order-3 元の C3 pairing（sigma と sigma^2）と反転対合
  （tau sigma tau = sigma^2 を P1 全点で判定）から構成し closure 6 を検査。
  N_G(H) は全要素 g について g S g^-1, g T g^-1 が H 内に入るかを全点判定で
  実測。fixfree は H の非自明 5 元の不動点和集合の補集合。
  定理 D は出版 w74_census_q*.json の types（stabOrder/part/orders）から
  位数プロファイルで s を決定（6 で位数 6 元は C6 として除外、12 は位数 6 元で
  D12、24 は位数 4 元で S4、120 は S5、60 は A5 で s=0）。