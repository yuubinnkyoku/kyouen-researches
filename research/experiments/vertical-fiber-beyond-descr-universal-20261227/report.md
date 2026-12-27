# beyond行記述子=ボディ全称 (K3506)

date: 2026-12-27
related: K3490 (ボディ定義), K3502 (全y閉形式予想), K3503 (descrBeyondGen定義・beyond行有限確認), K3505 (族1橋・基底y=1完成), K3504 (族0橋)

## 0. 結果

**定理B1 (beyond descriptor=body、全称).** すべての f>=0、すべての d>=f+2 (beyond行)、
すべての z>=0 (x=z+d>=1)、すべての R>=0 において

    descrBeyondGen(f, par(z), R-z, x) = bodyFor(f)(z, x, R)

が成立する。証明は規則ごとの全ケース照合 (手証明、全称、§1〜§3) + 機械監査
計1,729,606点 bad 0 (§4)。これにより既存の有限確認 (verify_beyond_rows.js check 1:
f<=16・d=f+2..f+14) が全 f・全beyond行に拡張された。

## 1. 両側の規則 (正本 verbatim)

descrBeyondGen (verify_beyond_rows.js、zp分岐なしの統一5規則、off=R-z・zp=par(z)):

    r1: off <= zp-1 かつ par(off+zp)=1 → 2      (T-ladder)
    r2: off === 2f+(1-zp) → 2                   (ピン点)
    r3: bk(off, f) → 1                          (off奇 かつ 1<=off<=2f-1)
    r4: par(off)=0 かつ 2f+2 <= off <= x+f → 1  (band)
    r5: par(x+f)=1 かつ off >= x+f+1 → 1         (tail)
    他 → 0

bodyFor(f) は f奇なら makeOdd(f)、f偶なら makeEven(f) (verify_identity_cases.js)。
beyond行 d>=f+2 でボディが取る形:

- merge枝 (x <= z-f-1、すなわち d <= -f-1) は d >= f+2 >= 2 > -f-1 で不活性。
- R<=0 → 0 (両側。r1..r5 は off=-z で全て不成立、ボディは冒頭分岐)。
- inT の値2: ladder (z奇: R奇 かつ R<=z、z偶: R奇 かつ R<=z-1)、
  ゲート付きピン枝 ((d+3f)%4∈{0,2}・op=(d+3f)/2∈[f+1,2f] は d<=f を強制するので
  beyond行で不活性)、beyond規則 R===z+2f (z奇) / R===z+2f+1 (z偶)。
- inP の値1: bY=bk(off,f)、および band系と tail:
  - makeOdd: bandBase (off偶・2f+2<=off<=x+f) / bandInt (off偶・2f+2<=off<=x+f-1) /
    tail (x偶 かつ off>=x+f+1)。枝の選択は (zp, d偶奇) で決まる (§3の表)。
  - makeEven: band (off偶・2f+2<=off<=x+f) / tail (x奇 かつ off>=x+f+1)。
    beyond行では d偶奇にかかわらず bY || band || tail。

## 2. 基本パリティ facts

(F1) par(x) = par(z+d)。z奇では R奇 ⟺ off偶、z偶では R奇 ⟺ off奇。
(F2) ladder: r1 は zp=1 (z奇) で off偶 かつ off<=0、zp=0 (z偶) で off奇 かつ
     off<=-1 を値2にする。(F1)よりこれは ladder の off 換算と完全一致。
(F3) ピン点: beyond行の inT 値2点は R===z+2f (zp=1) / R===z+2f+1 (zp=0)、
     すなわち off===2f / off===2f+1 = r2。
(F4) r3 = bY (同一関数 bk(off,f)。f=0 では両側恒等的に不成立)。
(F5) tail の統一符号化: par(x+f) = par(x) と par(f) の排他的論理和 (mod 2)。
     makeOdd の tail条件は x偶、makeEven は x奇。f奇なら par(x+f)=1 ⟺ x偶、
     f偶なら par(x+f)=1 ⟺ x奇。よって r5 の par(x+f)=1 は両ボディの tail条件を
     一つの式で符号化する。
(F6) band の上限: r4 が off=x+f で発火するのは par(x+f)=0 (off偶) のときのみ。
     そのとき r5 は不活性。逆に par(x+f)=1 なら off=x+f は奇で r4 はその点で
     発火せず、r5 が活性。よって「r4 が off=x+f を含む ⟺ bodyのband系の上限が
     x+f (bandBase または makeEven band)」「r4 が off=x+f を含まない ⟺ 上限が
     x+f-1 (bandInt)」であり、区別は par(x+f) のみで決まる。

## 3. 定理B1の証明 (8ケース照合)

値2: (F2)(F3) より r1∪r2 = ladder∪ピン点 = beyond行の inT 値2集合。✓
値1: r3 = bY (F4)。残りは r4∪r5 vs (band系∪tail)。f偶奇・zp・d偶奇の8ケース
(x = z+d の偶奇が各ケースで決まることに注意):

    f奇, zp=1, d偶 (x奇, x+f偶): makeOdd odd(z)枝の d偶 → bandBase (上限x+f)。
        r4 も上限x+f で off=x+f (偶) まで発火 = bandBase。r5 不活性、tailなし。✓
    f奇, zp=1, d奇 (x偶, x+f奇): → bandInt (上限x+f-1) ∪ tail (x偶で自動成立)。
        r4: off=x+f は奇 → 実効上限 x+f-1 = bandInt。r5 活性 = tail。✓
    f奇, zp=0, d奇 (x奇, x+f偶): makeOdd even(z)枝の d奇 → bandBase。(同上) ✓
    f奇, zp=0, d偶 (x偶, x+f奇): → bandInt ∪ tail。(同上) ✓
    f偶, zp=1, d偶 (x奇, x+f奇): makeEven → band (上限x+f) ∪ tail (x奇)。
        r4 = band (off偶条件で同一域)、r5 活性 = tail。✓
    f偶, zp=1, d奇 (x偶, x+f偶): → band ∪ tail不活性 (x偶)。r5 不活性、r4=band。✓
    f偶, zp=0, d奇 (x奇, x+f奇): → band ∪ tail (x奇) = r4 ∪ r5。✓
    f偶, zp=0, d偶 (x偶, x+f偶): → band ∪ tail不活性 = r4、r5不活性。✓

各ケースで r4∪r5 = band系∪tail が成立し、値1集合が一致する。R=0 も両側 0
(off=-z: zp=1 では off奇で r1 の par(off+zp)=0、r2 は off=2f>=0 に反し、
r3..r5 は off>=1 を要求。zp=0 では off偶で r1 の par(off)=0、r2 は off=2f+1奇に反す)。
以上により全 (f, d, z, R) で descrBeyondGen = bodyFor(f)。∎

## 4. 機械監査 (TSサンドボックス、決定性)

- check B1 (密掃引): f=0..20・d=f+2..f+10・z=0..60・R=0..x+z+f+50、
  計1,579,473点 bad 0 (f=0..10: 766,953点、f=11..20: 812,520点)。
- check B2 (疎広域掃引): f=0..60・d=f+2..f+5・z=0..40 (step 2)・
  R=0..x+z+f+40 (step 5)、計150,133点 bad 0。

計1,729,606点、すべて bad 0。実装は repo 正本 (verify_beyond_rows.js) から
verbatim 取得した descrBeyondGen/bodyFor そのものであり、出版直前に新規取得した
正本に対して両チェックを再実行し、点数・bad 0 を再確認した。
既存の verify_beyond_rows.js check 1 (f<=16・d=f+2..f+14・R<=x+z+f+60) と合わせる
と、f=17..20 の密域と f=21..60 の疎域が今回新しく覆われた。
有限監査は全称性の根拠ではなく、全称性は§1〜§3による。

## 5. K3502への接続

K3503の帰納ステップにおけるbeyond行の変換 (d>=f+2 の行で descrBeyondGen(f) →
bodyFor(f)) が全称で正当化された。K3505系A2 (基底y=1) の A_D/B_D/C_D 変換の
beyond行も本定理で全称確定。K3502の残課題は descrFam=body の全称化
(f>=2、全行 d=-f..f+1) のみ。

## 6. 限界

- K3502全体はopenのまま (descrFam=body (f>=2) が未証明)。
- node移植版検証器は公開時点でネイティブ未実行 (軽量環境制約)。
- 11x11 rootはUNKNOWN、verdicts not consumed、adoption-pending。

## 7. ファイル

- report.md: 本書 (規則の同定と8ケース照合証明)。
- verify_beyond_universal.js: node検証器 (check B1/B2、期待値固定、repo正本の
  verbatimスライスで自己完結)。
- output/audit.json: TSサンドボックス実測値の正本。