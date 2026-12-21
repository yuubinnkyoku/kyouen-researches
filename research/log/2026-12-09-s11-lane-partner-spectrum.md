# 2026-12-09 s11 lane: quartet partner掃引と668点census衝突センサス

## 目的

K1953の次課題(1)(2)(3)を1セッションで処理する:
(1) 同一w衝突の全点レベル完全センサス（必要性方向の有限検証）。
(2) census外partnerの全数掃引。
(3) OO+OO問題。

## 実施内容

### 実験1: partner掃引（e2-partner-spectrum-20261209）

- partner_sweep.js: 51中心（49 census neg + 2プルバック中心）× d₂≤5×10⁷ の全数掃引（反復850,000,017回）。TOTAL_BAD=0・2回実行byte-identical。
- ヒット17（順序対）= 既知8対×両順序 + 族k=5。新種0。
- OO+OO不存在定理（mod 8全称証明）、Q対称性（多項式恒等式）、OE空系（K1951 T2系）を確定 → **K1954**。
- 族k=5（neg(51965329,26995669)・span 128,900,318）の独立検証（K1952/K1953 box外予測と厳密一致）。

### 実験2: 衝突センサス（e2-collision-census-20261209）

- e2_collision_census.js: K1947 censusログ668点（sha256 ef6249ba…をGitHubから取得・byte-exact復元・pin照合）の全構造検証とsame-w衝突の完全列挙。TOTAL_BAD=0・2回実行byte-identical。
- **28衝突グループ（14 |w|×±鏡映）がすべてquartet原因**: 14 neg-neg = K1953の7 Q=72対×両符号、14 pos-pos = Φ像+プルバック、neg-pos衝突0。box内で「衝突⟺quartet」が両方向確定 → **K1956**。
- **5点円108組すべて異分岐quartet円**（same-branch/非quartetは0）。
- **twin対合補題**（Dfun保存の多項式恒等式を係数完全展開で機械証明・census T閉包332対+4不動点）→ **K1955**。251 w値すべて複数線（単独w=0）を説明。
- **族k=5のpos像 (12498330,−39480499) はin-boxだがcensus不在**（master阻害）。Pell(10)族のcensus実現はpos側ちょうどk=0..4。
- 61 pos分岐すべてが有理neg前像を持つ（pos census=neg中心世界のΦ像）。
- quartet構成員220/668線。

## 判断・教訓

- censusログの正確な意味論の確立に手間取った（行=(d1,d2,r,span)は4点円 (0,0),(1,d1),(2,d2),(3,r)、w=d1−d2、同一(w,r)に±s双対円が存在）。SHA-256定数を記憶から書くと誤る（partner_sweep.js内蔵実装=coreutils一致版を使うこと）。
- 分岐表の行形式は `span | (w,r) | M:N | name | #pts`（K1947キットのREADMEと実ファイルを都度確認する）。
- Q対称性は掃引での機械検証の後に展開で恒等式と判明（17/17ヒットは両順序でQ=72）。

## 反映

- キット: research/experiments/e2-partner-spectrum-20261209/、research/experiments/e2-collision-census-20261209/
- K項目: K1954（OO+OO不存在・Q対称性・OE空系・掃引17ヒット）、K1955（twin対合補題）、K1956（衝突センサス・必要性方向）

## 次の課題

1. 「同一w衝突⟹Q=72」の代数的全称証明（box外を含む必要性の理論化）。K1953 Thm Aの部分的逆。
2. Pell(10)点のmaster-validityの一般判定則（k=0..4は実現、k=5は阻害の理由の構造化）。
3. census拡張（W・Rを上げた場合の衝突・5点円の追加）は重いので長期レーンで。