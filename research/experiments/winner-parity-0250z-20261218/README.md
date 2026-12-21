# winner-parity-0250z-20261218 — 偶数q0のwinner parity拡張とTheorem H（halving fiber）

K2608（image-lb-universal-0240z・定理D/系D1/halving dictionary）の直接続編。
K2608が有限観察として残した「tight事例は4|q0にしか現れない（36類）」の分布を、
halving dictionaryの類レベルへの精密化（Theorem H・手証明）と全偶数q0の族別
スキャンで説明する。併せて、winner parityパターン（K2606はk=60..88のwitness
についてのみ監査）を偶数q0 4..64の全範囲で測定し、q0=30という新例外を特定した。

## Theorem H（halving fiber theorem）— 手証明・全称

設定: q0 ≥ 4 偶数、M 奇数。C = (M, q0, ρ″) を原始類とする
（w ∈ Z²、|w|² = M、w ≡ ρ″ (mod q0)、gcd(ρx, ρy, q0) = 1、repr ≥ 1）。
奇数Mのreprは全て混合パリティであり、ρ″も mod 2 で混合パリティ
（両奇の剰余類にreprは存在しない: w ≡ (1,1) (mod 2) ⟹ |w|² 偶 ≠ M 奇）。
乗法記法: (1±i)(a,b) = (a∓b, a±b)。

**(i) 前像の存在**: S(C) := (2M, q0, (1−i)ρ″ mod q0) は空でない v₂=1 原始類。
rep w = (a,b) に対し z = (a+b, b−a) は |z|² = 2M・両座標奇・
z ≡ (1−i)ρ″ (mod q0)。原始性: g := gcd(ρx+ρy, ρy−ρx, q0) は
(1−i)ρ″ の両座標が奇（ρ″混合パリティ）より奇数。g | ρx+ρy かつ
g | ρy−ρx より g | 2ρx・g | 2ρy、g 奇より g | ρx・g | ρy、
よって g | gcd(ρ″, q0) = 1。

**(ii) ファイバー分解**: S(C₁) = S(C₂) ⟺ ρ″₂ ≡ ρ″₁ または
ρ″₁ + (q0/2, q0/2) (mod q0)。
[ρ ↦ (1−i)ρ (mod q0) の核: a+b ≡ 0 かつ b−a ≡ 0 (mod q0) ⟺
2a ≡ 2b ≡ 0 (mod q0) ⟺ a, b ∈ {0, q0/2}。このうち a+b ≡ 0 (mod q0)
を満たすのは (0,0) と (q0/2, q0/2) のみ。]
よって類写像 C ↦ S(C) はファイバー {C, C′ := C + (q0/2, q0/2)}（サイズ ≤ 2）
を通じて単射に落ちる。

**(iii) repr数の同一性**: |S(C)| = |C| + |C′|。
w ↦ z = (1−i)w は C∪C′ のrepr全体とS(C)のrepr全体の全単射。
[単射: (1−i)単射。全射: z をS(C)のrep（両奇・|z|²=2M・z ≡ (1−i)ρ″ (mod q0)）
とし z = (1−i)ρ″ + q0·t と書く。(1+i)z = 2ρ″ + (1+i)q0t で、
tₓ − t_y ≡ tₓ + t_y (mod 2) なので (1+i)q0t の両成分は mod 2q0 で
同時に 0 または q0。よって w := (1+i)z/2 は |w|² = M・混合パリティ・
w ≡ ρ″ または ρ″ + (q0/2, q0/2) (mod q0)、すなわち C か C′ のrep。]

**(iv) 像パートの完全記述**: S(C) の像（u = (1+i)z、パートは u (mod 2q0)）
は、ファイバー内の「reprを持つ類」ちょうどである:
パート 2ρ″ ↦ C（点集合完全一致）、パート 2ρ″ + (q0,q0) ↦ C′
（C′がreprを持つとき。持たなければ空パート）。
[z = (1−i)w の像点は (u/2 + w0)/q0 = (w + w0C)/q0 = C の w の類点
（パート剰余 2ρ″ の半分は ρ″ なので w0 = w0C）。逆に像パートの点は
すべて (iii) の全単像で C か C′ の点に対応し、u ≡ 2ρ″ (mod 2q0) ⟺
w ≡ ρ″ (mod q0)。パート2が非空 ⟺ C′ がreprを持つ。]
C′ がreprを持つなら C′ も原始類（定理D(iii) の像原始性の帰結）。

**(v) 系 = Proposition T（tight-達成者対応）**: S(C) がtight
（ある像パートの ncut5 が first(q0) を達成）⟺ ファイバー {C, C′} の
いずれかの類が first(q0) を達成。センサス M ≤ MMAX では:
**q0 における tight v₂=1 ソースの集合 ⟺ M′ ≤ MMAX/2 の
odd first達成者ファイバーの集合**（類数は達成者ファイバーが単一のとき
一致し、そうでなければ達成者類数 ≥ tight ソース数）。

## 機械検証（verify_tight_achiever.py・全PASS・exit 0）

- **Proposition T センサス一致**: tight 36 = odd達成者類 36
  （M′ ≤ 5e5）、per-q0（4,4,8,8,4,8）・per-M′ 完全一致
  （tight M/2 = 達成者M: 325, 4225, 71825, {69745, 99905}, 433381, 416585）。
- **達成者ファイバーは全て単一**（36/36）: パートナー類
  (ρ″+(q0/2,q0/2)) は repr なし（例: q0=4, M=325 の4達成者類
  (1,2),(3,2),(2,1),(2,3) のパートナー (3,0),(1,0),(0,3),(0,1) は
  いずれも repr なし）か非達成。よって36=36は過不足のない双射。
- **Theorem H 逆方向（odd → 前像）の直接検証**: 36達成者類 +
  決定的サンプル25類（各偶数q0 4..64から3類 + パートナーreprありの
  最初の類、うち10類はパートナーが実在しパート2を直接検証）で
  (i)–(iv) を全チェック（S(C) のrepr存在・|S(C)| = |C|+|C′|・
  パート1 = C・パート2 = C′ の点集合一致・S(C) 原始）。全PASS。
- **q0 ∈ {28, 30, 32}**: odd達成者は M′ > 5e5 のみ
  （801125, 811801, 801125）⟹ センサス内にtightが現れない理由が確定。

## winner parity 拡張（scan_winner_parity.js・17秒・有限観察）

全偶数q0 4..64で、odd-M族とv₂=1族それぞれについて
最小ncut5とそのM・first(q0)達成者類数を測定（M ≤ 1e6・両族の
センサス類数も記録）。

- **両族にデータがある12個のq0でwinner parity 12/12成立**:
  4|q0 → odd winner（q0 = 4, 8, 12, 16, 20, 24）、
  q0 ≡ 2 (mod 4) → v₂ winner（q0 = 6, 10, 14, 18, 22, 26）。
- **達成者の族別パターンはさらに強い**: 4|q0（4..32の8個）では
  first達成者はodd族のみ（v₂達成者0）、q0 ≡ 2 (mod 4)（6..46の9個）では
  達成者はv₂族のみ（odd達成者0）。
- **q0=30 は新例外**: q0 ≡ 2 (mod 4) だが odd 達成者 M=811801 が
  first(30) = 61 を達成。v₂=1類は M ≤ 1e6 に1つも存在しない
  （odd族の類は存在するが v₂族全体が不在）。センサス内のwinnerはodd。
  K2606のwitness parity（k = 60..88 で k ≡ 2 mod 4 ⟹ v₂=1 witness 7/7）と
  は矛盾しないが、「q0 ≡ 2 mod 4 ⟹ v₂がfirstを運ぶ」の全q0への拡張が
  偽であることを示す最初の有限反例。
- only-odd（v₂族不在）: q0 = 28, 30, 32（28, 32 は4|q0でパターン整合）。
  only-v₂（odd族不在）: q0 = 34, 38, 46（いずれも2 mod 4でパターン整合）。
  両族とも不在: q0 = 36, 40, 42, 44, 48, 50, 52, 54, 56, 58, 60, 62, 64。
- q0=46 の v₂ winner M=791282 = 2·629² は、K2606の16個のケース3反例M
  （q0 ∈ {4,6} での L4 違反・twice-square）と同一のM値。

## tight分布の説明（K2608観察の導出）

K2608: tight事例（像がfirst(q0)を達成するv₂=1ソース）は
q0 ∈ {4,8,12,16,20,24} の36類のみ。Theorem H(v) より
tight(q0) ⟺ odd first達成者ファイバーが M′ ≤ 5e5 に存在。
達成者パターン（上記）より: 4|q0では達成者はodd族
（325, 4225, 71825, 69745, 99905, 433381, 416585 が ≤ 5e5。
ただし q0=28,32 は 801125 > 5e5 でtightなし）、
q0 ≡ 2 (mod 4) ではodd達成者不在（q0=30 は 811801 > 5e5）。
よってtight分布 {4,8,12,16,20,24} はwinner parity達成者パターンの
帰結として導出される（達成者パターン自体は有限観察）。

## スコープ

- Theorem H (i)–(iv)・Proposition T の同値: 手証明の全称定理
  （q0 ≥ 4 偶数・M 奇数・原始類。機械サンプル検証は補助）。
- winner parity・達成者パターン・q0=30例外: M ≤ 1e6・q0 ≤ 64 の
  有限観察。全M範囲での真のwinnerの決定ではない。
- first表: K2554（q0 ≤ 80）・K2557（81..100）に依存
  （スクリプトが起動時読み込み）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。

## 再現

```
node scripts/scan_winner_parity.js          # 約17秒 → outputs/winner-parity*.json
python3 scripts/verify_tight_achiever.py   # 約2分 → outputs/tight-achiever-check.json, exit 0
```

data/image-lb-even-battery.json は 0240z キット outputs/image-lb-even.json
のバイトコピー（tightList の供給源。sha256 は 0240z MANIFEST と一致）。
