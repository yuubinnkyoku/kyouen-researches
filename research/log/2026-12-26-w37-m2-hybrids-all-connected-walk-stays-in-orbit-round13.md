# log: 明示1621個の2-cover全pair差tradeが単一連結成分→二親hybrid全数不能、walk新規134も既知orbit・三元XOR/SAT負 — 2026-12-26 round13

開始時 main 02543160e2 クリーン。round13新規は当初K3418としたが統合時originで
同番号が他laneに使用済み・max3419まで先行していたため **K3420**（m2 pairwise hybrid全数負＋
E0 tabu/SA walkの新規explicit134全件既知orbit＋三元XOR/SAT負）。K3408の非対称m4
1,962個は不変。teammate/AIはcommitせずrootが独立検証・curate。

## 1. 明示2-cover pool1621の全pair差trade成分分解（全数）

- pool A=round12 local repair186（H_A136,H_B30,Y0type20）、B=fixed B_pseudo1428
  （H_A586,H_B428,Y0type414）、E7=Y0＋root修復4（idx404/675/1347/128）＋
  m2 trade closure new2。合計**1621 distinct valid2covers**、A/B/E互いに素、
  全件wplane 100直線・400点load2再検証。
- 任意の2有効2cover D1,D2でP=D1∖D2,N=D2∖D1はbalanced trade。P∪Nの二部線交差
  graph成分は各々balancedで、成分選択hybrid H=D1△union chosen compsは有効2cover。
  異なる共役involutionを持つA186同士でも成分混合すれば対称性を壊せる可能性を検証。
- **全C(1621,2)=1,313,010 unordered pairsをBFS成分分解**（worker m2-hybrids186）:
  A-A17,205、A-B265,608、A-E1,302、B-E9,996、E-E21、B-B1,018,878。
  **全group k_hist={1:全pair}、multi-component pairs total0**。全差が単一連結
  balanced成分なので内部hybridは2^1−2=0、端点D1,D2以外生成不能。
  multi_*.jsonl.gz全て空。A-A差side|P|46..93、最小B-B a24 trade440対等も全てk1。
- 独立NetworkX incidence-based connected-components監査13,545 pairs
  （A-A200 random,B-B200 random,B-B |P|≤33全1,826,B-E/A-E/E-E全数）:
  mismatches0、全単一balanced。cross workerも同じpool1621を独立に全数分解し
  `C(1621,2)=1,313,010`全k1を確認（D-Y0186,D-D17205,D-K265608,Y0-K1428,
  K-K1018878＋E追加分9,705）。**pairwise component hybridはこの明示pool内で
  一切新2coverを生まない有限全数負**。共役involutionを混合するAI提案経路不成立。
- tracked `w37-m2-hybrids-round13-20261226` among186＋cross 5.5MB:
  README/REPORT/results_summary、pairs_summary gz、pools gz、stats/audit/logs、scripts。

## 2. E0 tabu/SA/ILS walkの新規134個も全件既知pseudo orbit

- worker m2-walkがrepaired186をseedに固定size100 energy E=Σ(load−2)²=0の
  tabu/SA/ILS/reset walkを実行（walker.c）。全生hitをdedup:
  **233 distinct valid2covers**、全件100直線・400点load2独立検証。fixed1428 direct0。
  99は既にrepaired186、残る**134個がrepaired186∪fixed1428外の新explicit mask**。
  novel134 profile内訳 **H_A89・H_B25・Y0_type20**、新profile0。233全体は
  H_A158,H_B43,Y0type32。
- 134各maskにrandom Sp transvection walk budget20,000,000:
  **134/134がfixed1428 maskに命中**、terminal masks134/134再検証・125 distinct
  known masks。hit step min691,p10 9036,median61591,p90 219600,max524387,
  mean95749。walk-resistant0。各H=g(K),K∈fixed1428なので既知pseudo-involution
  orbitの移送、共役非自明stabilizer保持→非対称2coverでない。
- novel134のovY0はH_A13..36,H_B12..35,Y0type14..36、0/100なし。
  repaired186との最大重なり37..76。disjointなし。
- rootはnovel最初の1個をNetworkX full enumerationしAut order4（identity+3非自明）
  を確認、既知orbit移送と整合。134全部のAut個別計算は不要（全件既知maskへの
  正のSp移送hitがあるため）。
- bounded heuristic samplingでありE0解の全数ではない。低tenure tabuは小さい既知
  orbit部分集合を巡回しがち。得られた新規は既存orbitのexplicit実現134追加のみ。
- tracked `w37-m2-walk-round13-20261226`217KB＋root evidence:
  README/REPORT/results_summary、hits_classified.gz、novel134_evidence.gz、
  spwalk_novel_all.tsv、walker.c等。

## 3. 三元XOR・直接SATの追加負（root）

- **三元XOR**: repaired186から重複なし `C(186,3)=1,055,240` のT=D1△D2△D3を
  全走査0.9秒。size分布min126/max236、**size100候補0**、loads2の2cover0。
  load2なら|T|=100が必要なのでweightだけで全滅。triple XOR経路不成立。
- **直接SAT**: 400vars各点8直線中ちょうど2本のexact2of8 CNF25,600節＋
  known1428∪rep186=1614 masksのno-good節。CaDiCaL195が82.86秒で既知block外
  model0発見: hex `0x31048605...c450`、loads2、H_B profile。NetworkX linegraph
  full enumerationで**Aut order16**（identity含む16 autos, complete）→非自明。
  random Sp walkが100,555 stepでfixed1428 maskに命中→既知orbit移送。
  追加モデルは時間切れで未探索。root独立で既知orbitしか出ないことを再確認。
- AI round13: Muse74.89秒343語、DeepSeek plain119.05秒296語、両方初回。
  Y0-zeroing hybrids、aligned-stabilizer component switch、triple local recomb、
  containment split等を提案。hybrid全数負、triple XOR186負、containment splitは
  既知m4 unsplitと矛盾。aligned-stabilizerは共役σ同士でも差connectedで成分なし。
  tracked `w37-ai-scouting-round13-20261226`。E16等繰り返しはDropped。

## 4. 状態・次

- round13の正の知見は「明示1621有効2coversの全pair差が単一balanced trade」
  という強い有限構造と、walkで新explicit134個を得たが全て既知orbit移送と確定した
  こと。新profile・新orbit・非対称2cover・Y0-disjoint coverは未取得。
- 非対称m4 cover明示1,962個（K3408,位数60含む）は変わらず。
- 新2cover orbitを得るには、既知orbit外の種（別対称型m4や全く別の2cover）や
  多親Boolean構成、固定Y0直接探索が必要。a16..23tradeも未決。
- K3420新規、targeted validate後commit/push。scratch/cache削除。
