# ZSTAR RULES: 1-free族の崩壊bandの完全決定則 (2026-12-27, 0445z 高速レーン第3キット → K3513)

## 0. 概要

κ=1残余ゲーム H(R;X;z)、1-free X（トークン1を含まない、|X|≥2）、m=min(X)、
s=sum(X)、Y=(s-m,m) について、崩壊 band の下限 zstar(X)（= H(R;X;z')=H(R;Y;z')
が全R・全区間 [zstar, s] の行で成立する最小 z。各行の比較は R≤s+z+n-2 で
完全、両側tailはK1312 T-CSUMで s mod 2）の決定則を確立した。

1. **Z0-CLASSIFICATION（予想）**: zstar=0 ⟺ |X|=2（自明: Y=X）または
   X が Z0-form: 3トークンで (w+1,w,w) または (w+1,w+1,w)（w≥2）。
   s≤18の全367族で完全検証（Z0-form は8族: w=2..5の両型）。s=19..23の
   スポットで w=6,7 も確認（(7,6,6), (7,7,6), (8,7,7), (8,8,7) すべて zstar=0）。
2. **ZSTAR-2M（予想）**: 3トークン以上・全等でなく・Z0-formでない
   1-free X（以下 mixed）では **zstar = s - 2m**、すなわち2トークンbodyは
   X をちょうど行 [s-2m, s] で支配する。s≤18の全280 mixed族で完全検証 bad 0。
   s=19..23のスポット14族でも bad 0（min=5,6 を含む）。
3. **ALL-EQ-3 / ALL-EQ-4（予想）**: 全等族 (w^3): dist=2w-2（w=2..7で検証:
   2,4,6,8,10,12）、(w^4): dist=2w-1（w=2..6で検証: 3,5,7,9,11）。
   a≥5の全等族はデータのみ: (2^a≥5): 4、(3^5): 4、(3^6): 6、(5^5): 8
   （単一の閉形式は見つかっていない。次課題）。
4. **ERRATUM #2（K3512の訂正）**: K3512初版は z=0 族を
   (5,3,3),(6,3,3),(5,4,3),(4,4,4) と記載していたが誤り（これらは dist=6 の
   mixed族）。正しくは (3,2,2),(3,3,2),(4,3,3),(4,4,3)（Z0-form w=2,3）。
   K3512のaudit.json実データは初版から正しい。K3512のreport/item/logは
   本キット出版時に合わせて訂正した。

## 1. 構造的意味

- **K3512 E3 band観測の説明**: E3は「1-free族では行 s-1, s-2 でも崩壊」を
  s≤14で観測した。ZSTAR-2Mにより m≥2 では 2m≥4 なので行 s-1, s-2 は常に
  band [s-2m, s] 内側であり、E3観測はZSTAR-2Mの直接の系になる。
- **m=1 境界とE3b補題の接続**: m=1（has-1）では 2m=2 で規則は行 s-1 を
  与えないが、実際 has-1 全1族は行 s-1 の R=s+2 でちょうど逸脱する
  （K3512 E3b・PROVED）。つまり「band幅は m とともに縮む」という構造の
  m=1 端が E3b 補題である。has-1 非 全1族の band（行 s-1 は E3 censusで
  bad 0、行 s-2 は未走査）は次課題。
- **K3511 降下プログラムへの入力**: K3511の L1(s) 制約は行 s-1、L2(s) は
  行 s-2 に生きる。ZSTAR-2Mは「1-free mixed族では行 s-2m..s すべてが
  2トークンbodyで明示的に計算できる」ことを意味し、レベルk制約の検証は
  m≥k なら2トークン側で閉じる。降下の一般形導出の足場。

## 2. 検証電池（verify.js・ALL-PASS・決定的）

- **S0** エンジン交差: 単一 vs K0832 v（x≤12, z≤14, R≤40）6,860点・
  全1 vs K3509 CF（k≤10, z≤12, R≤30）4,550点、bad 0。
  engine.js は出版blob（563e361f...）とbyte一致。
- **S1** 完全census s=4..18 全1-free 367族（2トークン64・Z0-form 8・
  全等15・mixed 280）。Z0-CLASSIFICATION: 違反0。ZSTAR-2M: 280族全て
  zstar=s-2m、違反0。全等族は dist 表として記録。
- **S2** スポット s=19..25: Z0-form w=6,7（4族、zstar=0）・mixed 11族
  （zstar=s-2m、min=5,6を含む）・全等 (7^3) dist=12・(6^4) dist=11、bad 0。
- **S3** band端の失敗構造（s≤14, 79族・データ）: 行 zstar-1 の失敗R点数は
  {1:2, 2:14, 3:23, 4:28, 5:12} と小さい（1点失敗は (2,2,2),(2,2,2,2) のみ）。
- **TAMPER**: 誤規則 zstar=s-2m-1 は280族全てで違反（検知）。
  Z0-form を mixed 扱いする規則は8族全てで違反（検知）。fail-closed。
- **決定性**: audit.json 2回実行 byte-identical
  （sha256 7053a0a048de89dad51a26e6ee8ea3ef9f519e4549d602380baa1b0edd4b3f31）。

## 3. 限界

- Z0-CLASSIFICATION・ZSTAR-2M・ALL-EQ-3/4 は予想（s≤18完全+s≤25スポット）。
  全称証明は残る。手がかり: band端の失敗は小さい（S3）ので、端1行の
  逸脱位置の一般形（E3b補題のmixed版）が証明ルート候補。
- a≥5 の全等族の閉形式は未確定（データのみ）。
- has-1族の zstar は範囲外（E3b補題で m=1 端のみ確定）。
- 標準11×11の空盤・二石rootはUNKNOWN不変・verdicts不消費 (adoption-pending)。
- check.py/build.py 未実行（慣例開示）。

## 4. ファイル

- verify.js: 主検証器（S0-S3・TAMPER・fail-closed・決定的）
- engine.js / vtoken.js / cf.js: 出版済みキットとbyte一致（git blob照合）
- output/audit.json: 実測値正本（zstar完全map 367族・全等dist表・S3構造収録）
- MANIFEST-sha256: kit全ファイルのsha256
