# w37-anchored2-round9-20261226

Round9: 第一a24トレードの両辺を固定した残差2-cover（anchored 2-cover）の
解多様体と、第二a24トレードの非拡張性。

## 幾何的設定

第一a24 `A,R`（各24直線、同じ192点Sを各1回、全体400点）。XがRを含みAを避ける
有効2-coverなら残る76直線は S上load1・S外load2を満たす。352自由直線・400等式の
CP-SATは**即座にFEASIBLE**。逆向きA included/R avoidedも同様。第二a24では
両向きとも **INFEASIBLE（0.15秒）** で、第二tradeはどの2-coverの差でもない
（第一tradeは2-cover差として実現）。

## 結果

- rootの初期解:
  - R-in/A-out D: 100直線loads2、Y0重なり17、profile H_A。
  - そのtrade twin D'=(D−R)∪A: 重なり18、H_A。
  - A-in/R-out D: 重なり16、H_A。twin重なり15、H_A。
- rootは4証人すべてランダムSp移送が既知固定pseudo1428 maskに一致（反復
  10,840/1,938/390,910/47,024）→既知H_A対称族の移送であり新軌道ではないと同定。
- rootのrandom-objective CP-SAT 24 trials: 20 unique anchored covers
  （H_A17、Y0-type3）すべて既知profile。既知3型のうちH_Bは出ず、第4型もなし。
- rootは目的関数最小化も実行: R-in/A-outでY0重なり最小 **14**（目的10＋固定R中4）、
  A-in/R-outで最小 **15**（目的10＋固定A中5）、各33.6/36.4秒でOPTIMAL。
  最適解・twin4個もSp移送が既知1428に一致。
- worker anchored2-diversity:
  - random-objective trial788記録（518 FEASIBLE、3 OPTIMAL、267 UNKNOWN）。
  - **118 unique anchored2covers**（59 twin pairs）、全件twin-closed、profiles
    **H_A94・Y0_type24、H_B0、第4型0**。overlapY0 range14..31。
  - 119/119（root証人含む）がランダムSp移送で既知1428 maskに到達
    （H_A95/95、Y0_type24/24）。直接一致は0/118。sampled証拠で全数分類でない。
  - no-good cutsで既知解をblockしながら探索してもH_A/Y0-typeのみ。
- **oppositely anchored disjoint pair** X contains R avoidsA、Y containsA avoidsR、
  X∩Y=∅: root CP-SAT **INFEASIBLE0.26秒**、worker独立704vars再構築でも
  **INFEASIBLE0.295秒**（conflicts0,branches1364）。よって第一tradeを挟む
  逆向きanchored2coversは互いに素になり得ない。
- rootはさらに重なりμ=|X∩Y|を最小化: **最小μ=10**（OPTIMAL115.52秒、下界10）。
  X,Yとも100直線、union190直線loads `{4:320,3:80}`、交点10。既存の任意解同士は
  μ48だったので最適化で10まで低減。
- そのunionをm4へ完成するため、deficit80点を覆う10直線で全点load4にする道を
  調べた。80点に完全包含される直線は12本あるが10本は既にunion内、外側は
  たった2本（74,204）。10本を要するため **完成不能**（CP-SAT INFEASIBLE）。
  すなわちこの最小μ=10の和unionは、欠損点内に追加候補が足りず直接m4化できない。
- rootの固定D_RからAを要求しない素な相棒探索（300変数・180秒16workers）は
  **UNKNOWN**、候補なし。anchorを外しても一般disjoint partnerは未決。

## 意義

第一a24 tradeの両辺は既知H_A対称族の多数の移送2coversに拡張できる。
anchored manifoldは大（118+既知）だが、検査した全解はH_A/Y0型の既知pseudo族移送で、
H_B・新profile・非対称新coverは0。逆向きanchored pairは素になれず最小重なり10。
第二a24 tradeはanchored2cover自体を持たない。新しい2-cover・disjoint pair・
固定Y0拡張は未到達。anchored m4（200直線）は別問題で、round8の有界負のまま。

## ファイル

- `REPORT.md`: worker最終報告（全trial表・profile・membership・限界）。
- `output/final_summary.json`, `.log`: 集約（118 unique、119/119既知1428到達等）。
- `root/`: rootの初期anchored証人、最小Y0重なり14/15、opposite min μ10、
  各ログ。`root/opposite_anchored_min_overlap.json`がX,Y,intersection。
- `output/worker_coupled_check.json`: disjoint coupled独立再現INFEASIBLE。
