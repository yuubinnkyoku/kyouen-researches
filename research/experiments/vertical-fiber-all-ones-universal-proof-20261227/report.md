# 全1トークン族残余閉形式の全称証明 (k>=3) — 型機械による (FP) の全称成立

実験: `vertical-fiber-all-ones-universal-proof-20261227` (2026-12-27)
対象: K3509 「全1トークン族残余ゲームの閉形式 CF(k,z,R)」の k>=3 全称部分の昇格
(conjecture → proved)。

## 命題

全 k>=1, z>=0, R>=0 で

  f(k,z,R) = H(R;(1^k);z) = CF(k,z,R)   (CF は cf.js の明示的区分閉形式)。

k=1,2 は補題A/B (手証明・proved) で既に全称成立。本実験は残りの k>=3 を閉じ、
K3509 を proved に昇格させる。

## 証明構成

### L1 (手) 削減補題

f=CF は、不動点恒等式

  (FP)  CF(k,z,R) = mex( {CF(k-1,z+1,R-1)} ∪ {1^CF(k,z-1,R-1) : z>=1} )
        (全 k>=1, z>=1, R>=1)

の全称成立から従う。理由: f は同じ再帰 (残余ゲームのmex再帰) を満たし、
R についての帰納法 (R=0 は f=CF=0、k=0 は f=CF=0、z=0 行は定義的
mex{CF(k-1,1,R-1)} の単一要素) で全 (k,z,R) の一致を得る。空ファイバー
(z が行の容量を超える点) も手で確認済み (merge 行として CF 側に同じ値が入る)。
したがって残る仕事は (FP) の全称証明のみ。

### L2 (手・cf.js 直接読み) 閾値族補題

cf.js の全分岐条件は、閾値 t ∈ {k+c ('K'), 2j+c ('J'), 2k-2j+c ('W')} (c は
小整数、j=(z-1)/2 (奇数行) / z/2 (偶数行)、merge 行は 'K' のみ) との
R の比較と、(k mod 4, j mod 4) で決まる残差条件のみで書ける。

### L3 (機械) 比較補題

2閾値の順序比較は全て w := k-2j と定数の比較に帰着する:
K(a) vs J(b): w vs b-a、K(a) vs W(c): w vs a-c、J(b) vs W(c): w vs (c-b)/2、
同族は定数差。全構成にわたる定数の最大値 Cmax を機械計算し、
Wmax = ceil(Cmax)+24 > Cmax を主張 (実測 Cmax=7, Wmax=31)。
w >= Wmax+1 の比較は全て一様に決着するため、汎用 w は w mod 4
バケットで扱える。

### L4 (機械) セル分解

セル = (親タイプ (oddKO/oddKE/even/merge), w [正確値 or w>=Wmax+1 の
w mod 4 バケット], j mod 4 [k mod 4 は k=w+2j で決まる], j=0 分割,
子タイプ分割, zケース)。セルを固定すると全閾値比較の真偽と残差オフセット
クラスが固定され、順序つき閾値リスト (セグメント構造) と各関数の
(セグメント, R mod 4) 上の値はセル不変量になる。

### L5 (機械) 被覆

セルのメンバーは (k0+8n, j0+4n) シフト (全閾値 +8n、残差保存)。
正確 w セルは rep (n=0) + シフトメンバー (n=1) の掃引で全
(セグメント, 残差) を実現。バケットは (w0+4m, j0+4n)、m∈{0,1,2}, n∈{0,1}:
成長セグメントは m=2 で全 4 残差に到達し、J-fam 固定セグメントは rep が
直接被覆する。シフトメンバーの cut<4 は J-fam のみという機械表明
(違反で fail-closed) により、シフトで動くセグメントは全て掃引済み
メンバーで 4 残差掃引される。merge セルは k を +4n シフト (全閾値 'K')。
j=0 セルは w あたり唯一のメンバー (k=w) を直接掃引。

### L6 (機械) 掃引範囲

収集オフセット範囲 K∈[-1,4], J∈[-1,6], W∈[-5,3] (機械表明)。真の閾値は
maxT+3 を超えないため、各メンバーの R ∈ [1, maxT+60] の掃引は全変化点を
余裕 >= 57 で含み、tail は各分岐の最終定数/偶奇 return で永久継続する
(tail 内の値変化はパターン検証が fail-closed 検出)。

### 機械による (FP) 全称確認

`universal.js` は全セルの全掃引メンバーについて (FP) を点ごとに検証し、
さらに各メンバーの 3 関数 (P=CF(k,z,·), A=CF(k-1,z+1,·), B=CF(k,z-1,·)) が
全 inter-threshold セグメントで const/parity/mod-4 パターンに従うことを
検証する (見落とした値変化点があればパターン破壊で fail-closed)。
L2-L5 によりこの有限掃引は全 (k,z,R) を被覆する。

## 機械実測値 (output/audit.json)

- verdict: ALL-PASS (fail-closed: 違反時は非ゼロ終了)
- Cmax=7 (oddKO/oddKE/even 各 7, merge 0) → Wmax=31
- セル 325 / メンバー 733 / 掃引点 82,128、(FP) 違反 bad=0
- パターン破壊 unexplained=0 (全セグメントで const/parity/mod-4)
- セル内 cross-member 一致検証: (セグメント真理ベクトル, R mod 4) → 値 の
  キーでセル内メンバー間比較 57,399 件、うち cross-member 一致 32,160 件、
  衝突 0 (L4/L5 セル不変性の独立的裏付け)
- engine 交差 (CF vs 生エンジン H): 7,847 点 bad 0
- ランダムスポット (CF vs H, w 〜 2,992 までの大型 (k,j)): 300,000 点 bad 0
- 決定性: 2 回実行で audit JSON byte-identical
- 改ざん電池 3 種 (far+2 / 2s-thresh-2 / merge-thresh+2) 全て検知
  (298 / 54 / 32 違反)
- 別追加検証: tail 偶奇反転 tamper 12,428 違反で検知、大 w プローブ
  (w 〜 400, 100,288 点) bad 0 (いずれも開発時実行、本 audit 外)

## 信頼の境界 (何が機械で、何が手か)

- L1 (削減)、L2 (閾値族の手抽出し)、空ファイバー、z=0 行の定義性: 手。
  L2 は cf.js の直接読みによる。機械の symThresholds は手抽出しの鏡写しで
  あり、過少収集はパターン検証が fail-closed で捕捉する (過大収集は安全)。
- L3-L6: 機械が表明・検証 (Cmax 計算、オフセット範囲、cut<4 J-fam 制限、
  パターン検証、cross-member 一致)。
- 残る仮定: cf.js の分岐構造が L2 の手列挙で尽きていること、および
  cf.js が出版時点の正本と byte 一致していること。後者は
  git blob 1e15a6bd57600d0f7871e992b3fb6d72cbbea14b (cf.js) /
  563e361faff9935ce7f96d607923a7c2905f5a5a (engine.js) の SHA 照合で確認。
  cf.js / engine.js は既存実験
  `vertical-fiber-all-ones-residual-closed-form-20261227/` からの
  byte 一致コピーである。

## 結論

(FP) が全称成立したため、L1 により f(k,z,R)=CF(k,z,R) が全 k>=1, z>=0, R>=0
で成立する。k=1,2 は補題A/B、k>=3 は本実験。よって K3509 は proved。

## スコープ注記

- 標準 11×11 の空盤・二石 root は本命題の範囲外。空盤 UNKNOWN は不変。
- verdicts は不消費。
- 一般 X (混合トークン |X|>=3) は範囲外 (次の標的候補)。
- check.py / build.py は未実行 (慣例開示)。

## 再現

```
node universal.js   # ALL-PASS を出力し output/audit.json を書く
```

依存: cf.js (閉形式正本), engine.js (生エンジン)。
