# 2026-12-26 族0ボディ=単一トークン閉形式の橋 (K3504)

## 経緯

1. K3503追記6 (定理8) のpush確認後、K3502残り2ピースのうち(a) 基底y=1に着手。
   戦略記述「B子は単一トークン(x,z+1)でK0832帰着」の橋、すなわちfit鎖の族0成分
   (descrFam(0) / bodyFor(0)) とK0832単一トークン閉形式v(x,z+1,·) の一致を確認。
2. K0832本文からvの正確な定義を取得。最初にbodyFor(0)をmakeOdd(0)と取り違えて
   569,205点中73,533点の不一致 (最初の不一致 x=1,z=0,R=2)。0は偶数なので
   bodyFor(0)=makeEven(0) が正しく、再実行で全点一致。
3. makeEven(0)の行別明示形を導出 (Y=0で不活性な分岐を列挙: pin枝・対角cap枝・
   bk(·,0)・inP対角偶z・inPの空レンジ)。v(x,z+1,·)の高さレジームとの構造対応を発見:
   merge/対角行 (d<=0) ⟺ v高レジーム、band行 (d=1) ⟺ v対角スライス (z'=x)、
   beyond行 (d>=2) ⟺ v中間レジーム。族0にラダー行が存在しないこととvにラダー概念が
   ないことがちょうど噛み合う。
4. 5ケース分岐比較で手証明完了。ブートフォース単一トークン再帰とのsanity照合
   (8,056点) でvのテーブル読みと再帰意味論 (A手/B手/C手) を独立検証。
5. descrFam(0)の2行 (diag0/band0) とbodyFor(0)同行の分岐一致も手証明
   (K3503追記6 check Dの有限確認と整合)。よって系として
   descrFam(0,zp,d,R-z,x)=v(x,z+1,R) (d∈{0,1}) が成立し、fit鎖のy=1ラダー行の
   B子記述子は真の単一トークン値であることが確定。K3503追記6 check Cのy=1ケース
   (B子にbodyFor(0)を使用、70,227点 bad 0) は真値でのend-to-end確認であった。
6. 出版: 実験dir (report/verifier/audit) + K3504新設 + K3502更新 + 本ログ。

## 結果

- 定理B0 (全称証明): bodyFor(0)(z,x,R) = v(x,z+1,R) (全x>=1・z>=0・R>=0・全行)。
- 命題D0 (全称証明): descrFam(0) 2行 = bodyFor(0)同行。
- 系: fit鎖の族0記述子成分は真の単一トークン値 (ラダー行)。
- K3502基底y=1の残課題が「族1全行型+族0merge/beyond行のdescriptor=body」に狭まった。

## 機械監査

check S 8,056点 / A 569,205点 / W 380,745点 / C 15,708点、計973,714点、
すべてbad 0 (TSサンドボックス、決定性)。

## 限界・次課題

- 族1のdescriptor=body (descrFam(1)・descrBeyondGen(1)・merge(1)) が次の最優先。
- 11x11 UNKNOWN、verdicts not consumed、adoption-pending。
