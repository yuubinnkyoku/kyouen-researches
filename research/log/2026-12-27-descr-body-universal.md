# 2026-12-27 高速レーン: 記述子=ボディ全称とK3502完成 (K3507)

## 背景

K3502 (全y>=1 2トークン閉形式予想) の残る壁は最後の1つ: 帰納ステップの変換
descrFam(f)=bodyFor(f) の全称化 (f>=2、全行 d=-f..f+1)。現状は有限機械確認
(ladder f<=40・族0,1,2行 90,768点・band f<=15) だった。

## 実行内容

1. repo正本 (verify_family1_bridge.js・verify_all_y_census.js・verify_ladder_rows.js)
   を新規取得し、descrFam/descrChildren/makeOdd/makeEven/makeEngine を verbatim で
   用意 (diff照合で一致を確認)。cand26.js を makeEngine の正本として使用。
2. 定理U: descrFam(f, par(z), d, R-z, x) = bodyFor(f)(z,x,R) を全f>=1・全行
   d∈[-f,f+1]・全z>=0 (x=z+d>=1)・全R>=0で手証明。構造: 値2集合 (T-ladder=body
   ladder、pin合同 d≡f/f+2 mod 4、pin範囲補題F4: makeEvenのd制限はf偶では合同
   条件で実効一致、対角cap=par(f+zp)、band帯同一式) + 値1集合 (対角kD/thD、
   ラダーk/th表8変体 (zp×par(f)×par(d)×m mod 4)、band: bk∪bandInt∪tail、
   tailのx偶奇はパリティ連鎖x=z+f+1で自動充足、makeEven band上限x+fはx+f奇で
   実効x+f-1) の照合。
3. 系U2: s=x+y+z強帰納+R帰納で全y>=1・全x>=y・全z>=0・全R>=0で
   H(R;(x,y);z)=bodyFor(y)(z,x,R) を手証明。子はA=(x-1,y,z) [x=y合流時
   (y,y-1,z)]、B=(x,y-1,z)、C=(x,y,z-1) ですべてs-1に減少。子ボディ値=子記述子値
   (定理U・K3506・定義的P_S・K3504・K3505) をK3503定理1..8に接続し、親のdescrFamを
   定理UでbodyForに戻す。基底y=1はK3505系A2。
4. 機械監査 (ネイティブ node v22.23.5、期待値固定、手証明と独立の実装):
   U1密掃引 f=1..60 全行 5,054,420点 / U2疎広域 f=1..100 全行 33,601,530点 /
   U3生エンジンend-to-end f=2..10 全行 (x>=f) 103,323点 (descrFam・bodyFor両方と
   照合) / U4 pin範囲補題 f=1..200 両zp 400ケース / U5大f標本
   f∈{100,200,500,1000,2000,5000,10000} 157,640,721点 / U6記述子恒等式再錠
   y=2..16 169,245点。計196,569,239照合点、すべて bad 0、19.3秒。
5. K3507 を proved で新規追加、K3502 を proved (定理) ぐ昇格、K3490 を proved
   (K3502の系) へ更新、node検証器とaudit.jsonを公開。

## 気づき

- descrFamの行規則は両ボディ (makeOdd/makeEven) の行規則の統一記法そのもので、
  f偶奇・d偶奇・zpの全変体が記述子のパラメータでインデックスされていた。
  「記述子=統一記法・ボディ=偶奇展開」という構造が、場合分けの数を
  行種別×zp×f偶奇の少数に抑えた。
- band行のtail枝のx偶奇条件はzp=0のときパリティ連鎖 x=z+f+1 で自動充足される。
  これはdescrFamのband行が「x+f奇なら実効上限x+f-1」としてmakeEven側と一致する
  根拠で、手証明の鍵だった観察。
- pinのop範囲 [f+1,2f] ⟺ d∈[-f+2,f] とmakeEvenのd制限の関係は、f偶では
  mod 4合同条件が制限を完全に吸収する (f奇では制限が実効的に残る)。
  この非対称を明示的に処理しないと証明が閉じない。

## 残課題

- K1249 (y=1..20全称機体) とボディの記号一致: K3502証明により全y>=1で
  ボディ=真理が出たので、有限照合課題に格下げ。
- generated/ と README.md の再生成は未実施 (ネイティブ tools 必要)。
- 11x11 root: UNKNOWN、verdicts not consumed、adoption-pending。
