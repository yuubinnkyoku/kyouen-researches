# n7-k13-row-20261209 — 7×7の13石極大安全行の完全列挙（K1924）

2026-12-09 s11高速レーン。7×7標準盤・q=4共円ゲームの13石極大安全配置行
（容量行K_7=14の一つ下の行）の完全列挙と、ρ/minb/τ/b・guard構造の確定。

## 結果（有限確定値）

- **D4軌道数ちょうど244・すべて軌道サイズ8（安定化群位数1）・総配置1,952**。
  2026-10-17予備測定（244軌道）を完全列挙で確定。
- 探索: 22,477,825節点・2,446.6秒（1回目）/ 再実行は下記log。
  prunes F=9,109 skip=40,562 force=0 width=0 canon=10,344,588 U=0。
  depthNodes [1,10,171,2397,25930,204481,1099717,3711197,7116237,6896789,
  2934998,463397,22228,272]。
- **depthNodesはk=14行（K1923: 22,477,828節点）と深さ11まで完全一致**
  （深さ12で22,228 vs 22,229・深さ13で272 vs 272）。F-bound・coverage伝播の
  枝刈りは浅い深さではkにほぼ依存しないことの観測。
- ρセンサス: **ρ軌道ヒストグラム {1:173, 2:71}**（k=9行は全軌道ρ=1・
  k=14行は全軌道ρ=2の中間）・minb {1:82, 2:114, 3:45, 4:3}・
  **τ分布（244代表×70空点）{1:298, 2:2600, 3:4781, 4:1097, 5:8}・b最大13**。
  **τ=5は2D行センサスで初出現**（K1923のk=14行でτ=4に続く。
  3D小箱では(2,4,4)のτ=4が同日K1922 addendum 2で初出現済み）。

## 検証スタック（K1923と同一の3実装）

1. **verify_maximal_row.js**（カタログ照合・search2.js内部に非依存）:
   244証人すべて安全+極大・D4非同値（distinct 244・重複0）・
   ヒストグラム{8:244}・1,952配置・安定化群位数1（全配置）・ALL PASS。
   特徴量: triples {2:16,3:56,4:280,5:456,6:432,7:408,8:176,9:88,10:40}・
   directions {2:40,3:216,4:608,5:608,6:344,7:112,8:24}・
   sides {3:8,4:1944}・corners {0:16,1:368,2:1128,3:440}。
2. **rho_census.js**（カタログベース）: maxRho=2・rhoOrbits={1:173,2:71}・
   minbOrbits={1:82,2:114,3:45,4:3}・maxTau=5・maxB=13・histMatch=true。
3. **verify_rho_census.py**（独立・カタログ不使用・整数同次座標で3点組の
   直線/円を構成して全点照合）: **VERIFY PASS**
   N=7 K=13 orbits=244 rho_orbit={2:71,1:173} minb_orbit={3:45,2:114,1:82,4:3}。
4. **guard_analysis_k13.py**（guard_analysis.pyのk13行限定版・本dir):
   τ=1点298/8,784・|G|ヒストグラム {1:210, 3:88}・universal guard 0軌道・
   no-τ1軌道71（≡ρ≥2軌道71・K1918 addendum 2の3同一性が成立）・
   ρ≥2軌道のhard点のうちdisjoint pairなし（族サイズ{3:21,4:3}・
   合併サイズ{6:21,7:3}・すべて空guard）は24点
   （output/guard_n7_k13.json）。

## 決定論の再実行

同一コマンドを2回実行（1回目 01:12-01:53Z・2,446.6秒 / 2回目 02:01-02:47Z・
2,628.4秒・いずれも環境リセットで作業dirが消滅した後の再導出）。
nodes/leaves/witnesses/prunes/depthNodesは完全一致（elapsed_sのみ相違・wall time）。
2回目の生log・結果JSONが本dirの成果物。

## 再現

```
node scripts/catalog.js 7 output/catalog_n7.json   # sha256 pinはREADME末尾
node scripts/search2.js 7 13 noconstr output/catalog_n7.json 86400
python3 scripts/pack_result.py 7 13 run/prod_n7_k13.log output/maximal_n7_k13.json
node scripts/verify_maximal_row.js 7 13 output/maximal_n7_k13.json output/catalog_n7.json
node scripts/rho_census.js 7 13 output/catalog_n7.json output/maximal_n7_k13.json output/rho_n7k13.json
python3 scripts/verify_rho_census.py 7 13 output/maximal_n7_k13.json output/rho_n7k13.json
python3 scripts/guard_analysis_k13.py
```

エピステミック状態: 本dirの数値は有限盤（7×7・k=13行）の完全列挙による確定値。
k=10..12行への外挿なし。check.py/build.py未実行（repo checkoutなし・慣例開示）。

## ピン（sha256）

```
121f8d8f9bfa019d020a8675553b4485be9c3f2cbe166ef32d18e48d0a4540d5  output/catalog_n7.json
c18b9effd47c73bea8ac3398094b0d917e0cc63a12ab821e6a059eb0f9ef08cd  scripts/search2.js
8f4f8bb9082fe37a1e5115378bf33344a6ba47672994448115f4fc099f86e772  scripts/catalog.js
ca8bb7e9a9975851d0138483615cafb63c5e55aadf140921097378fd869d5aec  scripts/pack_result.py
ca32fbc306c1c9495993b49865eeb22309354578b0173122be9c5b7b82d2f93e  scripts/verify_maximal_row.js
72deed94097b793743375355304b035cd875f2dd1d7a4a99b073c8b665ab4215  scripts/rho_census.js
e5de0ddd1565766f932a095570386a2b6aab09a15ee1c574f50c1df19a65ec21  scripts/verify_rho_census.py
cbe31c613b8336e0013455e8ccc52806d029da524ead75abccf72f8b28b2448e  scripts/guard_analysis_k13.py
2e96e54f36cd43eabb15a26dcfe895aa45d2478b9609da9d89e55aaf76d0e289  output/maximal_n7_k13.json
d9f8c01c7e4da65e21fa6c8953f5efeb7443084a151684861a5f3823d77a8662  output/rho_n7k13.json
```

search2.jsは maximal-exhaustive-validation-20261208 のものとバイト一致
（md5 99def94c356c4de100d6b8aa195b6df1）。
