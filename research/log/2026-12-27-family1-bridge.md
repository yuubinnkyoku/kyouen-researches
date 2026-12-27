# 2026-12-27 高速レーン: 族1記述子=ボディ橋とbeyond全称 (K3505+K3506)

## 背景

K3502 (全y閉形式予想) の残課題は (a) 基底y=1用の descriptor=body 変換と
(b) 帰納ステップ用の全称化に分かれていた。(a) のうち族1全行型とbeyond行が未確定だった。

## 実行内容

1. repo正本 (verify_ladder_y12.js・verify_beyond_rows.js・verify_family0_bridge.js) を
   新規取得し、descrFam/makeOdd/descrBeyondGen/bodyFor/Hs を verbatim で用意。
   スライス長チェック (f1: 7439 / f2: 6290) で改変を検知する仕組みを確立。
2. 定理A1: descrFam(1)=makeOdd(1) を8ケース明示形照合で手証明 (全称)。
3. 系A2: fit鎖帰納で基底y=1 (H(R;(x,1);z)=bodyFor(1)) を手証明。
4. 定理B1: descrBeyondGen=bodyFor(f) (全f>=0・d>=f+2) を8ケース規則照合で手証明。
   r5 の par(x+f) によるtail一様符号化 (makeOdd: x偶 / makeEven: x奇) と
   r4 発火条件の par(x+f) 依存が鍵。
5. 機械監査: A1 404,612点 / A2 121,739点 / A3 5,616点 (独立2トークン再帰H2) /
   B1 1,579,473点 / B2 150,133点、すべて bad 0。出版直前の新規取得正本に対して
   再実行し全点数を再現 (B1は f=0..10: 766,953 + f=11..20: 812,520 に分割実行)。
6. K3505・K3506 を proved で新規追加、K3502 を現状 (残り: descrFam=body f>=2 のみ)
   に更新、node検証器2本とaudit.json 2件を公開。
7. 教訓: 記憶ベースの再構成は正本と乖離する (descrBeyondGen の規則構造を誤って
   記憶していた)。必ず正本を取得・照合してから記述する。

## 気づき

- makeOdd/makeEven の band系の上限の違い (bandBase: x+f / bandInt: x+f-1) は
  par(x+f) で一義的に決まり、descrBeyondGen の r4/r5 はこれを統一記法にしている。
- H2 (2トークン再帰) はメモ化必須。素朴実装はRで指数爆発する。

## 残課題

- 全称 descrFam=body (f>=2、全行 d=-f..f+1)。現状は有限機械確認
  (ladder f<=40・族0,1,2行 90,768点・band f<=15)。ここがK3502の最後の壁。
- node検証器のネイティブ実行 (軽量環境では未実行)。
- generated/ と README.md の再生成は未実施 (ネイティブ tools 必要)。
- 11x11 root: UNKNOWN、verdicts not consumed、adoption-pending。
