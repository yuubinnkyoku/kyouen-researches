# n7-k12-row-20261209 — 7×7の12石極大安全行の完全列挙（K1926）

2026-12-09 s11高速レーン。7×7標準盤・q=4共円ゲームの12石極大安全配置行
（容量行K_7=14の二つ下の行）の完全列挙と、ρ/minb/τ/b・guard構造の確定。

## 結果（有限確定値）

- **D4軌道数ちょうど19,106**（うち18軌道はサイズ4=安定化群位数2・
  19,088軌道はサイズ8=位数1）・**総配置152,776**。
  **2026-10-17予備測定「19,097軌道」を反証**（実測は+9）。
- 探索: 22,477,148節点・2,485.3秒・
  prunes F=540,206 skip=243,518 force=0 width=0 canon=10,343,476 U=0。
  depthNodes [1,10,171,2397,25930,204481,1099717,3711197,7116237,6896789,
  2934998,463379,21841]。leaves=19,106=witnesses=19,106（到達葉はすべて極大）。
- **K1924セッションlogで登録済みのdepthNodes予測が両部とも的中**:
  深さ0..10がk=13/14行と完全一致・深さ11は463,397（k=13行）より小さい
  463,379（−18）。予測は「F-boundが深さ≤9で発火しない限り」という条件節付き
  だったが、k=12ではF-bound発火が540,206回（k=13行の9,109回）と桁違いに
  多いにもかかわらず深さ0..10の配列は完全一致した。これはF-bound発火の
  ほとんどが深さ≥11であったことの観測的示唆だが、発火深度分布は本ログからは
  直接取り出せないため、ここでは観測事実（配列の完全一致と深さ11の減少）のみを
  主張し、機械的説明の精密化は次回課題とする。
- ρセンサス: **ρ軌道ヒストグラム {1:18,634, 2:472}**（k=13行{1:173,2:71}に
  続く2つ目の混合行・ρ≥2軌道比率2.47%）・minb軌道 {1:12,603, 2:6,292, 3:211}
  （minb=4の軌道は不在・k=13行には3つあった）・
  **τ分布（19,106代表×37空点=706,922点）{1:72,374, 2:339,478, 3:274,249,
  4:20,800, 5:21}**・**maxτ=5（21点・k=13行の8点を上回る）・
  maxb=13（b=13点は4点・k=13行の1点を上回る）**。
- τ=5の21点はすべて明示的5-hitting setで厳密確認（例: 代表310点8は
  b=10・hitting=[0,1,2,7,10]）。τ>5の点は不在。

## 検証スタック（本セッションはTS独立実装1系+探索器・標準JS/Pythonスタックは次回）

search2.jsは7×7 k=13行（22,477,825節点）で同一コマンド二重実行により
決定論が確立済みのblobとsha256一致（下記ピン・n7-k13-row-20261209と同一）。
本セッションの実行環境ではbashツールが恒久的な障害（DB接続エラー）に
なりnode/pythonが実行不能になったため、標準スタック
（verify_maximal_row.js・rho_census.js・verify_rho_census.py）は未実行。
代わりにVibe TSサンドボックスで書き下ろした独立実装で検証した
（scripts/independent_ts_verify.jsが実行したアルゴリズムと同一・
output/ts_verify_k12.logが実行記録）:

1. **pass1 カタログマスク検証**（catalog_n7.jsonのrich曲線・24+25ビット
   マスクpopcount・search2.js内部に非依存）: 19,106証人すべて安全+極大・
   D4正準形distinct 19,106（重複0）・ヒストグラム{4:18, 8:19088}・152,776配置。
2. **pass2 センサス**（カタログ不使用・整数同次座標で石三つ組の直線/円を
   構成して全空点を照合・τは昇順総当たりhitting set）:
   ρ/minb/τ/bの全集計（上記）。
3. **pass2c guard**: |G|ヒストグラム {0:634,548, 1:51,252, 3:21,122}
   （|G|=2は0回・K1918補題と整合）・universal guard 0軌道・
   **K1918 addendum 2の3同一性が成立**（b=1点≡|G|=3点=21,122・
   τ=1点≡センサス=72,374・no-τ1軌道≡ρ≥2軌道=472）。
4. **hard点分類**: ρ≥2軌道472のhard点は、disjoint pairを持つ16,934点に加え
   **どの2つも交わる（総交わり空・空guard）blocking triple族を持つhard点が
   530点**（k=13行の24点を大幅に上回る）・族サイズ {3:394, 4:122, 5:14}・
   合併サイズ {6:404, 7:126}。族サイズ5は**7×7の行センサスで初出現**
   （k=13行は最大4。erratum: K1918の18行センサスには三角形+2辺型=族サイズ5が
   すでに4点出現しており「行センサス初出現」ではない。530点のタイプ分類は
   K1926追記3: 三角形型394・三角形+1辺112・Pasch型10・三角形+2辺14・全τ=2）。

### 次回課題（本dirの追試・標準スタック）

- pack_result.py再実行によるmaximal JSONの内容一致確認
  （output/maximal_n7_k12.jsonはTS packによる・キー順の一致も含め確認）。
- verify_maximal_row.js・rho_census.js・verify_rho_census.pyの標準3実装実行
  （TS実装の全集計との一致確認）。
- search2.js同一コマンド再実行による決定論確認（k=13と同じ二重実行・
  nodes/leaves/witnesses/prunes/depthNodesの完全一致）。

## 再現

```
node scripts/catalog.js 7 output/catalog_n7.json   # k13 dirと同一blob（ピン下記）
node scripts/search2.js 7 12 noconstr output/catalog_n7.json 86400
python3 scripts/pack_result.py 7 12 run/prod_n7_k12.log output/maximal_n7_k12.json
node scripts/verify_maximal_row.js 7 12 output/maximal_n7_k12.json output/catalog_n7.json
node scripts/rho_census.js 7 12 output/catalog_n7.json output/maximal_n7_k12.json output/rho_n7k12.json
python3 scripts/verify_rho_census.py 7 12 output/maximal_n7_k12.json output/rho_n7k12.json
node scripts/independent_ts_verify.js run/prod_n7_k12.log output/catalog_n7.json
```

注: output/maximal_n7_k12.json・output/rho_n7k12.jsonは本セッションでは
TSサンドボックス生成（前者はpack_result.pyと同じ内容・キー順の一致は次回確認、
後者はrho_census.js相当の集計にguard・hard点・τ=5明示的hitting setの
TS実装フィールドを拡張した形式）。

エピステミック状態: 本dirの数値は有限盤（7×7・k=12行）の完全列挙による確定値。
k=10, 11行への外挿なし。検証は探索器+TS独立実装1系（標準スタック未実行・
上記の通り開示）。check.py/build.py未実行（repo checkoutなし・慣例開示）。

## ピン（sha256）

```
7620d15021edef001bcf255a0bc594370917a6ac91dcd121d66916399d5425e7  run/prod_n7_k12.log
f2c08446bbea8564fe6f73a8d804df37c47771a92c4448d97793c06ee1eaef78  output/maximal_n7_k12.json
6dc51184ddb49c885aaaa5af16a3c48266bb7f74d5c14c271dca688c498dd356  output/rho_n7k12.json
6a7fa4b01ef868a3cadfce2b44fc0814f221c56bffd124e41cb321bc60ad016a  output/ts_verify_k12.log
121f8d8f9bfa019d020a8675553b4485be9c3f2cbe166ef32d18e48d0a4540d5  output/catalog_n7.json
c18b9effd47c73bea8ac3398094b0d917e0cc63a12ab821e6a059eb0f9ef08cd  scripts/search2.js
8f4f8bb9082fe37a1e5115378bf33344a6ba47672994448115f4fc099f86e772  scripts/catalog.js
ca8bb7e9a9975851d0138483615cafb63c5e55aadf140921097378fd869d5aec  scripts/pack_result.py
ca32fbc306c1c9495993b49865eeb22309354578b0173122be9c5b7b82d2f93e  scripts/verify_maximal_row.js
72deed94097b793743375355304b035cd875f2dd1d7a4a99b073c8b665ab4215  scripts/rho_census.js
e5de0ddd1565766f932a095570386a2b6aab09a15ee1c574f50c1df19a65ec21  scripts/verify_rho_census.py
bf2b1734d1d1e1659278c5b388564a21b16b424021db3b25e140918c5e3ff20a  scripts/independent_ts_verify.js
```

search2.js以下6スクリプトとcatalog_n7.jsonはn7-k13-row-20261209のピンと
sha256完全一致（同一blob）。sha256はTSサンドボックス内の自作実装
（「abc」・空列の既知ベクトルで検証済み）による。
