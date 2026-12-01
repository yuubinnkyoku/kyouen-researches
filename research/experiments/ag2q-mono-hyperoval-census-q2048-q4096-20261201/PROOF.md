# K1488 — 単項 hyperoval 指数センサス q=2048・q=4096 (PROOF)

## §1 主張

- **q=2048 (h=11, 奇数): EXHAUSTIVE 全 2047 指数中 45 指数**が
  M_d = {(t^d,t,1)} ∪ {N,INF} を PG(2,2048) の hyperoval にする。
- **q=4096 (h=12, 偶数): EXHAUSTIVE 全 4095 指数中 9 指数**。
- q=4096 の 9 指数は **K1486 予想E の h=12 予測 {2,2048,4094} ∪ orbit(32)
  と精確一致** (closure(32)=closure(128) の軌道合体も実測)。
- q=2048 の 45 指数は translation 27 ∪ Segre 6 ∪ Glynn σ+γ 6 ∪
  Glynn 3σ+4 6 に**両方向精確帰属** (beyond-classical なし)。
- **Glynn γ-規約 (計算的 pinning・h=7,9,11)**:
  σ = 2^{(h+1)/2}, γ = 2^{γ'}, 2γ' ≡ (h+1)/2 (mod h)。
  h=7: γ'=2 (σ+γ=20, 3σ+4=52)・h=9: γ'=7 (σ+γ=160, 3σ+4=100)・
  h=11: γ'=3 (σ+γ=72, 3σ+4=196)。h=7 では closure(3σ+4) が Segre 軌道
  {6,22,52,76,106,122} と一致 (Segre を吸収)・h=9 では両 Glynn 軌道が
  合流し {46,100,160,352,412,466}。

## §2 判定基準の完全性 (EXHAUSTIVE 根拠)

K1482 出版の slope-injectivity 補題 (証明つき) を使用:

M_d が hyperoval ⟺ (i) gcd(d, q−1) = 1 かつ (ii) ∀a ∈ F_q で
x ↦ (a^d + x^d)/(a + x) が F_q∖{a} 上単射。

3点共線の全ケース:
- P(x),P(y),P(z) (有限 3 点): 行列式は (a^d+x^d)/(a+x) 型の slope 相等
  に帰着 (a を 1 点に固定) → (ii) で排除。
- P(x),P(y),N: x^d = y^d ⟺ gcd(d,q−1) > 1 → (i) で排除。
- P(x),N,INF / P(x),P(y),INF: 直線 INF–P(t) = {(st^d+r, st, s)} は
  s=1 のとき第 2 座標が t に固定され第 3 点は P(t) 自身のみ。
  直線 N–INF = {(α,β,0)} は P 点 (第 3 座標 1) を含まない。
  → INF は常に 2-secant のみに関与し条件不要。
- a=0 の slope は x^{d−1}: F_q^* 上単射 ⟺ gcd(d−1, q−1) = 1 (前置き)。

各 q の stage 計数の総和が q−1 と一致し全指数を判定:
- q=2048: 111 (gcd) + 108 (a0) + 1 (d=1) + 1783 (scan reject) + 45 (member) = 2047 ✓
- q=4096: 2367 + 1232 + 1 + 487 + 9 = 4095 ✓

## §3 実装

- **実装A**: 原始多項式 0x805 (x^11+x^2+1) / 0x1053、指数・a・x 昇順。
- **実装B**: 第二原始多項式 0xA01 (x^11+x^10+1 の奇数係数形・コード内
  探索で primitivity 検査済) / 0x1069、指数・a・x 降順・別乱数系列。
- 両者とも log/exp 表サイズ q のみ (M 表不使用・K1484 の 16MiB 上限を回避)。
  slope は EXP2[LOG[a^d ⊕ x^d] + INVLOG[a ⊕ x]] (char 2 で減算=加算=XOR)。
- 原始性は要素 2 の位数が 2^h−1 であることの素因数別検査で in-code 検証
  (2047=23·89 / 4095=3²·5·7·13)。

## §4 検証チャンネル

1. **Canary**: q=32 (11 指数)・q=256 (9)・q=1024 (9) が K1481/K1482/K1484
   出版表と完全一致 (out/canaries.txt)。
2. **2実装一致**: A/B の member 集合が両 q で完全一致。
3. **各実装 2 走 byte 同一**: 決定的コードのため run1/run2 の出力 byte 一致
   (out/COMPARE.txt)。
4. **第 3 チャンネル (補助)**: member 各指数に seeded ランダム直線
   (q2048: 128 本/指数=5,760 本・q4096: 64 本/指数=576本) の交点数が
   全て {0,2} (bad=0)。これは補助証拠であり、超過主張はしない。
5. **六変換閉包整合**: 両 census が Theorem 2.13 六変換で閉じている
   (全 member の closure ⊆ census・out/attribution.txt)。
6. **帰属**: closure_attribution.js が closure union と census の両方向
   精確一致を検査 (q=2048: attribution exact PASS・q=4096: 予想E PASS)。

## §5 開示・バグ

1. 初回の帰属分析 run で sixClosure の逆元計算 (拡張 Euclid) が誤実装で
   spurious な閉包集合を出力した。センサス自体には影響なし (slope 走査
   は逆元を table で保持)。修正版のみ kit に収録。
2. 中間分析出力で N(12) の表示式を 3+6(12/2−1)=33 と誤記した (正しくは
   3+6(φ(12)/2−1)=9・実測 9 と一致)。表示バグのみで主張への影響なし。
3. check.py / build.py / unittest は repo 全体が sandbox に存在しないため
   未実行 (K1474/K1478/K1482–K1484 と同じ開示)。
4. 第 3 チャンネルは seeded 有限標本であり、member 判定の根拠は (i)+(ii)
   の完全走査のみ。
5. h=11 第二原始多項式 0xA01 は trinomial 探索の最初の hit (決定的)。
   h=12 は 0x1053, 0x1069, 0x107b が見つかり、A=0x1053・B=0x1069 を使用。

## §6 残務

- σ+γ 軌道の Glynn (1982) 一次資料との文言照合 (γ-規約は h=7/9/11 の
  帰属からの計算的 pinning であり文献引用は K1485 経由の二次資料のみ)。
- 予想E の h≥14 偶数・h=13 (q=8192) センサスは未計算 (予想のまま)。
- q=2048 の 45 指数のうち非 translation 18 指数の o-equivalence 分類
  (Segre/Glynn 軌道への帰属は指数集合として精確だが、projective
  同値の向きは Theorem 2.13 依存)。
