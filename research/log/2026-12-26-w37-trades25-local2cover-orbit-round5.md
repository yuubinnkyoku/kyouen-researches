# log: 片側25の既約トレード、局所探索2-coverの既知族移送同定とY0重なり5・残差I408 — 2026-12-26 round5

開始時 main 545d19719b（round4出版済、クリーン同期）。新規 K は **K3315**
（明示的既約トレードa=25）と **K3316**（局所探索2-coverは既知pseudo族移送、
overlap5観測・残差I408）。K3314は不変。K3315は途中 commit fb109527c9 で先行出版。
残りは本logと一緒にround5bで出版。teammate全員commitせずrootが検証・統合。

## 1. p5 cover差から片側25の既約トレード3種（K3315, root）

- p5_02不変m4 cover完全872個の全379,756対の交差を再計算。正の交差は最小25・
  最大175（全て5の倍数）。最大175の対は106組。
- 差 P=A∖B,N=B∖A は各25直線。同型を除き3種。端点は
  T0: N-cover idx35→P-cover idx29、T1:97→29、T2:161→142。
  結ぶ対数52,52,2の合計106。
- 各辺25直線は互いに素な部分spreadで、同じ200点を各1回ずつ覆う。点別incidence
  はP,Nで等しい→d=1_P−1_Nはincidence kernelの整数trade。
- P,Nを両側頂点とし共通200点を辺とする二部グラフは25+25頂点・8正則・200辺・
  単一連結成分[50]。任意の印加可能部分tradeはこのグラフの連結成分合併に限られ、
  単一成分なので非自明部分tradeなし。**3種ともインデコンポーザブル**。
- K3296はa3..7不可能・a8以上未決。a=25の初明示実例。一般trade最小値やa8..24
  非存在は不明。
- 既知他群cover（p3_00 2683,p3_01 10583,B closed10,C closed12,zero-fixed C,D）で
  このtradeを向き適用できるものは0件。p5内は52,52,2対で閉じる。
- CP-SATで端点除外・片側強制のm4再探索30秒×3はUNKNOWN、新coverなし。
- 独立検証 `verify_trades25.py` exit0、成果物約20KB。→ K3315出版済み。

## 2. 2-cover局所探索で有効cover多数→直ちに既知族移送と判明（K3316）

### 2a. local-2covers teammateのC局所探索
- `ls.c`は`I(S)=Σ_p C(load_p,2)`を増分O(1)更新。`Σ(load−2)^2=2(I−400)`、
  I=400 iff 2-cover。SA/tabu/ILS/penalty-tabuで**14個の有効2-cover証明書**。
  全件root/workerが100相異なる等方直線・loads{2:400}・交差グラフ8正則400辺を検証。
- 最初のtabu0は2.27秒・13,593 swaps、Y0重なり17。ILS0は10秒、Y0重なり27。
- rootは直ちにこれらを新軌道と喜んだが、グラフprofileを照合:
  H_A `{2356,1664,456,72,2}`型8個、H_B `{2296,1744,476,32,2}`型6個。
  Y0型 `{2422,1592,416,104,16}`は0個。既知pseudo1428のprofileに一致。
- rootは追跡pseudo_full_240.logの1428解をquotient.model_forで復元。
  profiles: H_A586、H_B428、Y0型414。さらにHtabu0,Hils0のランダムSp移送を走査:
  - Htabu0のSp画像が反復77,312で既知1428 maskに**完全一致**。
  - Hils0のSp画像が反復18,796で既知1428 maskに**完全一致**。
  よって最初の2候補は既知pseudo不変coverのsymplectic移送であり、新軌道・
  非対称ではない。固定B疑似不変ではない（g(H)∩H=29,28）が別のSp元の移送。
  安定化群は共役な位数2元を含むためK3293でこの軌道はY0と素になり得ない。
- 14候補全てH_A/H_B型で第4profileなし。workerのCP-SAT aut監査はH_Aの一つに
  非自明graph automorphism（4固定96移動、全隣接保存）を発見、H_Bは30秒UNKNOWN。
- workerは他にSA8×10s有効0（I418..422）、純Y0補集合tabu8×120s有効0（bestI412..420）、
  penalty-tabu q1/q2/q3でも有効重なり<8なし。rootの重なり8証人warm-startで
  **重なり0非cover残差 I=408**を発見: 100直線全てY0外、loads{1:8,2:384,3:8}、
  不足8点[14,85,140,188,236,284,332,380]、過剰8点[16,86,143,200,208,265,322,372]、
  二乗偏差16、I408。有効2-coverではない。warm restricted tabu8×150s改善なし。
- → 新軌道・非対称2-cover・disjoint候補は0。教訓: 見かけの新2-coverは既知移送だった。

### 2b. rootのsymplectic orbit samplingでY0重なり5（K3316）
- 任意のsymplectic transvection T_v,t(x)=x+t<x,v>v 2400個を用意（M^TJM=J assert）。
  Htabu0にランダム積12回を作用。全画像は自動的に2-cover、profile H_B。
- 初期20k seed12345 min8。主250k seed20261226で**min5**（ov5=5件）。
  seed7–10各600kも各min5。合計2.65M samplesで観測分布:
  ov5=19, ov6=46, ov7=147, ov8=445, ov9=1184, ov10=2699。**ov≤4は0件**。
  19件の重なり5証人を取得。`best_orbit_candidate.json`は100相異なる等方直線・
  loads{2:400}・Y0重なり5・seed1重なり32・seed2重なり25。
- adaptive hill150秒（低重なりhit restart、seed555）でも最小5のまま、改善なし。
  2.65Mは全軌道でなく、min5は観測値。分布tailの急減からorbit minの可能性は高いが
  非存在証明ではない。重なり5証人も既知pseudo族移送なのでK3293により素になり得ない。
  固定B疑似族min9を移送で5へ改善した明示低重なり記録。Y0自身の移送軌道はmin2(K3290)。
- → K3316。新2-coverの実在は局所探索で量産できたが、新軌道性はSp移送一致・
  グラフprofile・aut監査で否定的。真に非対称な2-coverは依然未発見。

## 3. AI scouting・失敗

- Muse round5は1回で完走、DeepSeek round5は300秒timeoutし最終回答なし
  （output0・reasoning上限）。Muse提案は (1)m4 cover overlap71近傍のY0拡張、
  (2)重み付きランダムm2 sampling+正準化で新orbit判定、(3)小trade walk、
  (4)LP頂点丸め、(5)K5混合cover線形結合。未実行案。Museの(Idea2)正準化・
  安定化群早期判定は本roundの教訓と一致。
- seeded CP-SAT/LNSのm4-diversify workerはサーバ障害で最終回答なし。残存ログは
  p5 cover c2 screen等で新cover最終証拠なし。rootのtrade解析は別途K3315で確定。
- AI記録は `w37-ai-scouting-round5-20261226` に保存。モデル案は証拠にしない。

## 4. 未決と次の一手

- **固定Y0のm4拡張=非対称2-coverの存在**は依然未決。今回の重なり5は既知対称軌道
  なので、K3293で素になり得ない。重なり0残差I408は有効coverでなく、I=400へ
  あと8不足点/8過剰点を解消する必要（汎用局所探索では届かず）。
- 真に新軌道の2-coverを狙うには、既知3 profile H_A/H_B/Y0以外のグラフprofileを
  探索直後に判定するのが次の現実的フィルタ。または非対称m4 coverをtrade/別手法で
  構成して分割する。K3315のa25 tradeはp5族を閉じるだけだったが、a8..24探索や
  trade poolの他群適用が未開拓。
- 新m4対称族の完全化（p3/B/C/A/D）とQ9.1はround4から変化なし。Q9.1は未決。
- 新規K3316・更新なしK3314/15はtargeted validate 0エラー0警告。scratch削除・
  容量確認後round5b出版。
