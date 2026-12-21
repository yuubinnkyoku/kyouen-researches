# s12-certify-0730z-20261220

s=12 (k=7) q0 rank certify (fast lane s11, 0730z)。K2702 (S12-PRESCAN)
の次段階で、s=10 で確立した certify 手法 (K2700 S10-CERTIFY) の s=12
展開・完結。rank 公式の全称化を達成。

## 窓と box_q0 (K2685 定理 QG・全偶数 s [PROVED])

- ep−: t = A/B ∈ (cot(π/24), cot(π/25)) = (7.5957541127…, 7.9158150883…)、box_q0 = +g2+g14
- ep+: t ∈ (cot(π/23), cot(π/24)) = (7.2755403221…, 7.5957541127…)、box_q0 = +f14+g14 = 2·Im(z^{14})

## スクリプト (実行順)

1. `poly.js` — 共有多項式機械 (BigInt 多項式・Q 上 Sturm・有理根定理・
   分離・端点多項式 I23/I24/I25)。s=10 order10.js から移植 + バグ修正込み。
2. `order12.js` — 30 符号付き原子の C(30,2)=435 ペア差形式
   ((1+t²)^7 倍・deg≤14) の両開窓 Sturm 根計数 → 座標順序の窓内不変性
   (端点根はすべて t0 = cot(π/24) ちょうど、m24 = [1,8,2,−8,1] で厳密分類)。
   出力 `outputs/outputs_order12.json` (46 端点根・ambiguous 0・allOK)。
3. `certify12.js` — stage 1: 座標-原子写像検証 (各窓 4 ref spot、
   K2701 一般同一性の k=7 機械検証)・C(30,5)=142,506 部分集合の BigInt
   完全列挙 → distinct (us,vs) ペア 4,466 (ep−) / 4,494 (ep+)・
   flip 走査 (差形式 3,512/3,532、flip 74/64 ペア、ambiguous 0、
   有理 flip 点 0)・達成 93 形式の安定生産者
   (formsWithoutStableProducer = [])・box は flip 不関与
   (flipBoxSide = 0)・boxSubsetCount = 82 (ep−) / 2 (ep+)。
   出力 `outputs/outputs_certify12_stage1.json`。
4. `certify-rank12.js` — stage 2: 達成 93 形式の below 分類の全称化
   (Sturm・開窓内根計数・有理根定理)。ep− = always 40 + conditional 2
   (+f12+1, +g4+f10、ともに below ⟺ t > cross、高 t 側) + never 50 + box、
   ep+ = always 37 + conditional 0 + never 55 + box。
   条件付き交差の 1e-15 bracket:
   - cross(+f12+1) ∈ (7742758718021088, 7742758718021090)·10⁻¹⁵
   - cross(+g4+f10) ∈ (7889503902910658, 7889503902910662)·10⁻¹⁵
   どちらも窓内有理根なし (無理点)。below-somewhere + box 形式間の
   開窓内有理一致 0 (値相異性)。hAmbiguous 0。
   出力 `outputs/outputs_certify_rank12.json`。
5. `achieve12.js` — stage 3: achieve 再検査。prescan12.js の pickSpots
   verbatim (B≤20・16 spot/窓) + 新規 8 spot/窓 (21≤B≤60) の計 48 spot
   で C(30,5) 完全列挙を直接測定し、rank 公式予測
   (ep−: 41+[t>cross1]+[t>cross2] ∈ {41,42,43}、ep+: 38 一定)・
   q0count 82/2・達成 93 形式集合・below 形式集合の完全一致を確認。
   t>cross は BigInt (A·10¹⁵ vs bracket·B) で非曖昧に決定 (ambiguous 0)。
   ep− rank は t 単調 (41×12 / 42×10 / 43×2)、ep+ は 38×24。
   出力 `outputs/outputs_achieve12.json`。
6. `xcheck2703.js` — K2703 (S12-EP−-FORMSCAN・並走セッション) の
   480 形式宇宙分類 (always 424 / never 50 / cond 5 / box) との集合レベル
   交叉検査: always40 ⊆ 424・cond2 ⊆ 5・A93∩always = myAlways40・
   A93∩cond = myCond2・my never 50 = universe never 50 (集合一致)・
   1e-15 bracket ⊆ 1e-12 bracket。出力 `outputs/outputs_xcheck2703.json`。
   (formscan12m.json は s12-epminus-formscan kit の出力を argv[2] で指定)
7. `model.js` — model_points/cipow (K2702 kit と verbatim)。

## 結論 (K2707 として出版・0730z セッション)

任意の有理 spot (既約 A/B・窓内) で:

- **ep−: rank(t) = 41 + [t > cross(+f12+1)] + [t > cross(+g4+f10)] ∈ {41,42,43}**
- **ep+: rank(t) = 38 (定数)**
- **q0count = 82 (ep−) / 2 (ep+) (窓内定数)**

## 実装バグ (発見・修正)

- `certify-rank12.js` parseForm: '1' 原子トークン (例: '+f12+1' の '+1')
  が貪欲な係数マッチ /^([0-9]*)(.*)$/ に飲み込まれ (m[1]='1', m[2]='')、
  N^7 原子が黙って落とされていた。'/^([0-9]+)(.+)$/' (係数は後続の
  原子名があるときのみ消費) に修正。修正前の stage-2 分類
  (ep−: 48/1/43、ep+: 45/0/47) は破棄し、修正後に全数再実行。
  stage 1 は cvector を直接構築するため影響なし (formName は出力専用)。
- JSON.stringify への BigInt 直渡しは TypeError (`.map(String)` で回避)。

## 検証

- 決定性: 全 5 スクリプト (xcheck2703 を除く) 2 回実行で byte 一致
  (timestamp/elapsedMs/enumMs/flipScanMs/pairMs 除く)。
- K2702 prescan 32 spot との完全一致 (stage 3 で 16 spot/窓を再現)。
- K2703 formscan との集合レベル交叉検査 allOK (xcheck2703.js)。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。
