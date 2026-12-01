# K1491 — 単項 hyperoval 指数センサス q=8192・q=16384 (h=13, 14)

- **kind**: computation
- **status**: computed (EXHAUSTIVE・全指数・2 実装)
- **date**: 2026-12-01
- **aliases**: monomial hyperoval exponent census h=13 h=14; q=8192 fifty-one exponents; q=16384 fifteen exponents; Conjecture E h=14 verification; beyond-classical absence at h=13
- **depends_on**: K1481, K1482, K1485, K1486, K1488
- **artifacts**: research/experiments/ag2q-mono-hyperoval-census-q8192-q16384-20261201/
- **scope**: char-2 PG(2,q), q ∈ {8192, 16384}; M_d = {(t^d,t,1)} ∪ {N,INF}; exhaustive over ALL exponents d ∈ [1, q−1]
- **relations**: extends K1488 (センサスの h=11/12 から h=13/14 へ拡張・kit コードを多項式引数のみで再利用); resolves K1486 予想E の h=14 検証 (translation のみ 15 指数・N(14)=15 と精確一致); addresses K1488 残務 (h=13 センサス・偶数 h=14); extends K1485 (既知構成六変換閉包への完全帰属を h=13/14 で検証)

## 主張 (EXHAUSTIVE・2 実装)

1. **q=8192 (h=13, 奇数): census = 51 指数** =
   translation 33 (N(13) = 3+6(φ(13)/2−1)) ∪ Segre 6 ∪ Glynn σ+γ 6 ∪
   Glynn 3σ+4 6。**両方向精確一致・beyond-classical なし**。
   members: {2,4,6,8,16,32,64,128,130,190,256,388,512,546,904,1024,1152,1170,1366,1638,2048,2378,2384,2688,2730,4096,5462,5504,5808,5814,6144,6554,6826,7022,7040,7168,7288,7646,7680,7804,7936,8002,8062,8064,8128,8160,8176,8184,8186,8188,8190}
   translation 軌道: orbit(2)={2,4096,8190}・orbit(4)={4,2048,2730,5462,6144,8188}・
   orbit(8)={8,1024,1170,7022,7168,8184}・orbit(16)={16,512,546,7646,7680,8176}・
   orbit(32)={32,256,2378,5814,7936,8160}・orbit(64)={64,128,130,8062,8064,8128}。
   Segre closure(6)={6,1366,1638,6554,6826,8186}・
   Glynn σ+γ closure(1152)={904,1152,2384,5808,7040,7288}・
   Glynn 3σ+4 closure(388)={190,388,2688,5504,7804,8002}
   (σ=2^7=128・γ=2^10=1024・2γ'≡7 mod 13 の解 γ'=10・両 Glynn 軌道は別)。
2. **q=16384 (h=14, 偶数): census = 15 指数** {2,8,32,512,1058,2048,4682,8192,11702,14336,15326,15872,16352,16376,16382} =
   closure(2)={2,8192,16382} ∪ closure(2^3)={8,2048,4682,11702,14336,16376} ∪
   closure(2^5)={32,512,1058,15326,15872,16352} —
   **K1486 予想E の h=14 直接検証成立** (N(14)=15・逆元類 merge
   orbit(2^3)=orbit(2^11)・orbit(2^5)=orbit(2^9) を実測)。
3. **帰属の全称像 (計算事実の集成)**: h=5..14 の全偶奇で census =
   既知構成 (translation 2^i・Segre 6 (h 奇)・Glynn σ+γ・3σ+4 (h 奇)) の
   Theorem 2.13 六変換閉包と精確一致 (K1485 で h≤10・K1488 で h=11/12・
   本項で h=13/14)。beyond-classical な h は存在しない
   (h=7..10 の「追加対」は K1485 で translation 軌道要素と確定済み)。

## 方法

K1482 slope-injectivity 補題 (証明つき)。M 表不要 (log/exp 表サイズ q)。
K1488 kit の census_a.js / census_b.js を多項式引数のみ変更して再利用。
- h=13: A=0x201b (x^13+x^4+x^3+x+1)・B=0x20af。q−1=8191 はメルセンヌ素数
  ゆえ 2 の位数検査は自明に有効 (位数は 1 でなければ必ず 8191)。
- h=14: A=0x402b・B=0x40af。in-code 位数検査 (16383=3·43·127)。
  poly 候補は別スクリプトで全数検定 (h=13: 0x201b/0x2035/0x2053/0x20af/0x20bd・
  h=14: 0x402b/0x4053/0x405f/0x40af/0x40bd が原始と確認済み)。
- stage 総和検査: q=8192 は 1+0+8189=8191=q−1・q=16384 は
  5799+5458+5125+1(d=1)=16383=q−1 で全指数判定を確認。

## 検証

- canary: q=32 (11)・q=256 (9)・q=1024 (9)・q=2048 (45)・q=4096 (9・両実装) が
  K1481/K1482/K1483/K1484/K1488 出版表と完全一致。
- 実装A (昇順 d,a,x・RNG 123456789/1103515245) と実装B (降順全ループ・別
  RNG・第二原始多項式) が両 q で完全一致。各実装 2 走 byte 同一 (diff 確認)。
- 第 3 チャンネル: seeded ランダム直線 128×member 本 (6,528 / 1,920 本・両実装)
  の交点数すべて {0,2} (bad=0)。
- 六変換閉包整合: 両 census は Theorem 2.13 六変換で閉じる (LEAK なし)。
- 帰属は純整数論スクリプト (attribution_h13.js / attribution_h14.js・q−1 上の
  拡張 Euclid・六変換・閉包) で census との両方向照合。
- 実行時間: q=8192 約 12 秒/実装・q=16384 約 14 秒/実装 (K1488 の見積りより
  大幅に軽く・非 member の fail-fast が効く)。

## 限界・残務

- 有限 q ∈ {8192, 16384} の EXHAUSTIVE 計算。全称化 (任意 h で known-only)
  は予想のままで、Glynn (1982) Theorem 2.14 (h≤28) への依存性は K1485/K1488
  と同じ外部引用。
- 次候補: h=15 (q=32768・member 推定 39 = N(15)=21 + Segre 6 + Glynn 12・
  1 実装あたり 10〜20 分と見積り)・h=16 (q=65536・translation のみ 21・
  さらに重い・予想E h=16 検証)。
- check.py/build.py は repo 全体が sandbox に無く未実行 (K1474/K1478/K1488
  と同じ開示)。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費。
