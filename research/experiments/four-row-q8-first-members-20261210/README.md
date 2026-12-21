# four-row-q8-first-members-20261210

4行8点円テンプレート・sig19 実現 211 族（K2069/K2072・A ≤ 2000）の**完全クラス列挙**と
**最初のメンバー（任意署名）の決定**（K2069 次課題 2）。z-root 完全クラス走査
（収束分数 + 中間分数ヒット・前置期 + 2 周期窓・状態反復検出）による。

## 主張

1. **完全クラスリスト（211 slope・418 クラス）**: 各実現 slope の族方程式
   Q M² − P L² = 8（P = A²−B²・case 3: Q = A²−9B² / case 2: Q = (A²−9B²)/9）の
   正整数解 (M,L) は、基本単元 ε = U+V√(PQ) の軌道ごとに最小元を 1 個持ち、
   軌道数（クラス数）は **4 slope が 1 クラス・207 slope がちょうど 2 クラス**。
   1 クラスの 4 slope はすべて case 2 の (945,41)・(945,137)・(1161,95)・(1593,175)
   （いずれも λ=8・z=0）。全 418 クラスが族方程式・弦正性・maxchord・sig27・
   L 昇順・軌道自己最小性・(λ,z)/(M,L) 軌道独立性の BigInt 検証を通過
   （verify_all: 0 失敗・capped 0・walked 0）。
2. **最小 first member**: **(729,143)（case 2）の maxchord
   14166618354255537069466471609090267（35 桁 ≈ 1.417×10³⁴）**
   （λ=2・z=57900・sig27=[1,9,9,1]・L=11339692625947570653925258742274・
   M=41258618391187119319964741160647・弦
   2366653494376020943956555637145225, 8404268223547967391240120101892039,
   11647420314568972598262744102182403, 14166618354255537069466471609090267）。
   次小は (1271,198) の 38 桁。最大は (1925,288) の 315,136 桁。
   first member の sig27 分布は [1,9,9,1] が 134・[19,0,0,19] が 77、
   λ 分布は 1 が 202・2 が 5・8 が 4。
3. **C8 階段への含意**: 全 211 first member が f10 = 5766072158 を超えるため、
   **sig19 実現 211 族は C8 階段に 5766072158 < m < 1.417×10³⁴ の新ステップを
   寄与しない**。第 2 クラスはすべて ≥ 102 桁（最小も (729,143) の第 2 クラス
   102 桁 = K2069 出版の最小 sig19 メンバーと同一要素）で、階段の近い将来に影響しない。
4. **実現可能性閾値補題（紙証明 + 機械検証）**: 弦 a の正性は
   M/L < A/(3B)（case 3）⟺ M/L < A/B（case 2）。任意の解で
   M/L = √(P/Q + 8/(QL²)) > √(P/Q) なので、
   **A/B ≤ 2+√5 ≈ 4.2360679 ⟹ その slope の全解で弦 a ≤ 0（自動未実現）**。
   A/B > 2+√5 なら軌道沿いに妥当解は接尾辞（suffix）をなし、軌道最小元が
   非妥当でも前方へ歩いて最初の妥当要素に到達する（例外域は
   L ≤ L* = ⌊√(72Q/(B²(u²−18u+9)))⌋, u = (A/B)² の小領域のみ）。
   211 実現族の最小 A/B は 995/234 = 4.2521 で補題と整合。
   battery1 の 709 空 slope（うち 71/18・121/36・149/36・245/72 は Pell 解が存在するが
   全て弦 a ≤ 0）が機械検証。
5. **出版メンバー交差検証**: K2069 の 64 メンバー + K2072 の 147 メンバー
   （計 211・sig19 方程式 81PQ 上の最小 9|M / 9|L 要素）が、本走査の 2 クラス
   軌道上の最初の可除要素として**桁数 211/211 完全一致**
   （xcheck_published・mod 9 前方歩行で最初の可除 k を特定後に全桁計算）。
6. **方法の機械検証**: battery1 = 生成 713 slope（case 3: A∈[28,250]・B≡0 mod 9・
   3B<A・3∤A・gcd=1 / case 2: A≡0 mod 27・A≤250・9∤B・gcd=1）+ 較正 4 slope
   （9/1・47/6・53/12・83/18）の **716 slope で走査と総当たり L ≤ 3×10⁶ の両方向一致**
   （走査クラスは BF に正確出現・BF 解は ε 簡約後に走査クラスに帰着・
   走査 0 クラス slope は BF 空）。battery3 = 較正 3 slope の L ≤ 10⁸ で軌道簡約完全性。
   較正 = 9/1 は C8 階段の 73・2773・105301・3998665 の 4 ステップを (M,L) まで
   正確再現（9/1 のクラスはちょうど 4 つで打ち切り=9/1 の階段寄与は完了）、
   47/6 = 1067653 + 62 桁第 2 クラス、53/12 = 1893727 + 103 桁第 2 クラス。
7. **実装**: fundUnit を周期終了検出（状態 (m,d)=(⌊√D⌋,1)）+ 積木法
   （convMatrix プロダクトツリー）に置換し最大約 3000 倍高速化
   （(695,126) の D=158896528009 で 100.3s → 0.03s・U 54,220 桁）。
   z² ≡ D (mod p^e) の根列挙は p=2 の Hensel リフト特殊ケース
   （tt≥3 は D0≡1 mod 8 から 4 根・持ち上げは both-or-neither）と
   大奇素数の Tonelli–Shanks を実装。

## ファイル

- `scripts/fm.js` — z-root 完全クラス走査ソルバー（solveSlopeComplete・bruteForce・
  fundUnit・cfScan・allZroots・rootsModPrimePower・tonelli）。`node fm.js cal` で較正。
- `scripts/scan211.js` — 211 slope 本走査（ndjson チェックポイント・レジューム対応）。
- `scripts/battery.js` — battery1/battery3（両方向 BF 一致・レジューム対応）。
- `scripts/verify_all.js` — 全クラスの 9 項目 BigInt 形式検証。
- `scripts/xcheck_published.js` — 出版 211 メンバー交差検証（mod 9 前方歩行）。
- `scripts/slopes211.json` — 211 slope 入力（K2069 の 64 + K2072 の 147・
  verify_members_out.jsonl / verify_ext_out.jsonl から復元）。
- `scripts/published_members.json` — 出版メンバー表 [A,B,case,member_digits,λ,z]。
- `output/scan211-compact.jsonl` — 全 211 slope・418 クラスの compact レコード
  （λ・z・pos・branch・sig27・桁数・maxchord 先頭 24 桁 + 末尾 24 桁）。
- `output/scan211-classes-le1000-full.jsonl` — maxchord ≤ 1000 桁の 38 クラスの
  完全データ（L・M・弦・maxchord 全桁）。
- `output/battery1.ndjson` / `output/battery3.ndjson` — バッテリー結果。
- `output/verify_all_summary.json` / `output/xcheck_published_summary.json` — 検証概要。
- `output/cal.log` — 較正 3 slope の完全出力。

## 再現手順

```sh
cd scripts
node fm.js cal                 # 較正（9/1・47/6・53/12・出版値再現）
node battery.js b1             # battery1: 716 slope 両方向 BF 一致（~5 分）
node battery.js b3             # battery3: L<=1e8 軌道簡約完全性（~2 分）
node scan211.js                # 211 slope 本走査（~10 分・scan211.ndjson 約 134MB）
node verify_all.js             # 全クラス 9 項目検証（~35 秒）
node xcheck_published.js       # 出版 211 メンバー交差検証（~25 秒）
```

## エピステミック状態

- **クラスの存在は無条件**: 全 418 クラスは族方程式 Q M²−PL²=8 の BigInt 直接検証・
  弦正性・maxchord・sig27 再計算と一致（verify_all 0 失敗）。first member の値も無条件。
- **クラスリストの完全性**（見落としゼロ）は、(a) λ²|N の全列挙、(b) 原始解クラスの
  z-root 全列挙（z²≡D mod N′）、(c) 前置期+2 周期窓での収束分数+中間分数ヒット被覆、
  に基づく。(c) は古典的な収束分数定理（Legendre）を |N′| < √D 域外（例: 9/1 は
  |N′|=64 > √640）まで拡張するもので、9/1 較正では全ヒットが中間分数経由で観測。
  battery1（716 slope・L≤3×10⁶ 両方向）・battery3（L≤10⁸）・出版 211 メンバー交差検証
  で強く機械検証されているが、一般ケースの紙証明としては古典的な不定二元二次形式の
  還元理論に依拠する（1 サイクル内被覆）。走査打ち切り（capped）は 211 全 slope で 0。
- **実現可能性閾値補題**は紙証明（M/L > √(P/Q) は恒等式・弦 a の正性条件は代数変形。
  u²−18u+9 > 0 ⟺ u > 9+4√5 = (2+√5)²）。709 空 slope が機械検証。
- 211 slope の入力リストは K2069/K2072 の出版実現リストと同一（211/211・合同条件
  B≡0 mod 9 / A≡0 mod 27 を全数確認済み）。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・WIN/LOSS 裁定は chain owner 専限・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・パソコン到達不可
  （scheduled task 実行）。
