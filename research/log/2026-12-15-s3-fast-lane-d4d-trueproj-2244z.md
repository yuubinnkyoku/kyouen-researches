# 2026-12-15：D4d族奇数mの真射影on-set独立全称機械証明 (D4D-TRUEPROJ) — K2471への独立相互検証・case A/B二分法・候補殻のT-facet正当化・dim-0同伴点w*の殻からの再発見

開始時状況: 前回セッション（s2前）でK2472（K2469(a)真射影統計の全称化）の
kit実装中に5つのバグ（classifyLE0のviolAll欠落・Frac valueOf欠落・P6 pred
フラット化・P2期待値誤り・FAILNAMES印刷漏れ）を特定したところで時間切れ。
本セッションはその修正実装から開始。作業中に並走タスクのK2471
（D4D-PROJ・22:18Z出版）がK2469(a)(c)を決着したことを検知し、K2472の
位置づけを「K2471への独立相互検証+新規構造（case A/B二分法・殻のT-facet
正当化・dim-0同伴点の殻からの発見）」に再設定して完成・出版した。

## 成果1: 5バグ修正と正確評価分類の確立

- **classifyLE0/GE0の正確評価化**: 符号チャートのgapとroot区間は
  (0,1/9]を(lo,hi]ブロックで分割被覆し、各奇数m≥3で
  ppEval(poly,1/m²)を直接テスト。root区間内の1/m²は実際には根でない
  場合があるため、チャート符号だけの分類は誤る（前回のviolAll欠落
  バグの本質）。最初のgap(0,hi]は大きいmの無限尾で、正（負）なら
  violTail（beatsTail）フラグ化。この規約で「有限例外m」と「全称違反」
  が機械的に区別され、exceptional=0が厳密に検証できる。
- **Fracの正確floor/ceil**: FracにvalueOfがなくNumber(Frac)はNaN。
  BigInt剰余によるflrF/ceiFと、整数kでF(k²)≥Bfを正確検証するsqrtUp
  で置換（前回NaNで候補殻が空転しties:340と誤計上されていた）。
- **P6 pred構築**: [[ZERO,ZERO,ZERO,ZERO]].concat(...)（ベクトルの
  配列）に修正（前回はフラット化してsets 0/682）。
- **P2ユニットテスト**: b19-strip後のflip符号は全gapに効く
  （(u−1/9)(u−1/16)のgap符号は+,-であって+,+ではない）・
  msInInterval(1/25,1/9]={3}（1/25=loは含まれない）・lo=0ガード追加。
- **pair-tieの二重計上**: case BでV_F[1]を事前pushすると殻が同一点を
  再発見して二重になる。事前チェック（ident照合）と殻の発見を分離。
- **footOK座標変換**: 有理足（β,j）とambient LS中心の比較は
  fromBT（τ=j/m）を挟む（初回は座標系混同で2/684）。

## 成果2: K2471との差別化と位置づけ直し

K2471はM=m²領域・Sturm根計数・帯解析（半径補題ρ²≤7/9・S∞≤0・
拡大極限帯・候補5334件排除）で全284面（dim≥1）を証明。本kitは
u=1/m²領域・符号チャート・候補殻で全341対象（340面+内部）を証明し、
実装・領域・証明構造が完全に独立。同じヒストグラム
{1d:1:64,1d:4:80,2d:2:24,2d:3:90,3d:2:26}・dim-0 {5:40,8:16}に到達
（相互検証）。新規構造:

1. **case A/B二分法**: case A（252面・足∈V）はon-set={0}∪T_F∪同伴点・
   case B（88面=64辺+24三角形・足がVの外）はon-set=V_F（0を含まない）。
   dim≥1ではcase A⟺relint（K2471の196面relint分類と一致）。
2. **case B no-beatsのmembership証明**: f−p0∈V₂₆を26 membership
   チャートで機械証明（V=V₂₆はK2423 S1+S3引用）。
3. **殻のT-facet正当化**: tie wはf−w∈V̄ゆえVのT-facet制約から
   |j_w−j_f(u)|≤1 for ALL u・gap2(b)≤Bf（box+証明書チャート）で
   有限殻が全奇数m≥3を一括被覆（K2471の帯解析に代わるアプローチ）。
4. **dim-0同伴点w*の殻からの再発見**: iso頂点のon-set 8点目
   w*=((1,1,1),1)型（K2423 S5）が恒等的tieとして殻から自然に発見
   され、hist {5:40,8:16}の8が構造的に導出。dim≥1では同伴点0個を
   殻全候補走査で機械確認。

## 実装上の発見（記録価値あり）

1. **正確評価と尾フラグの必要性**: viol配列が全て数値でも
   「有限例外」ではなく「無限尾+有限列挙」の場合がある。gapの
   lo=0は無限尾を意味し、sign>0ならviolTailでV_F（全称違反）に
   分類しないとV_Fが空になる（前回caseB=0の原因）。
2. **殻の正当化はV-membershipから**: |j−j_f|≤1の根拠は
   dist²≤|β_f−b|²+u·δ²ではなく、tie wの弱argmin性（f−w∈V̄）から
   VのT-facet制約で出る。同伴点w*（|j−j_f|=1/2以内）も自然に
   殻範囲に入る。
3. **feasは例外ではない**: V_F（violTail）制約のfeas mは例外（case
   変化）だが、非violTail制約のfeasは正常状態。これを区別しないと
   exceptionalが数千件のスパムになる（初回7898件）。
4. **setTotalの算定**: 341対象×2 m=682（684ではない）。

## 検証

346 checks failures=0（D4DTRUEPROJ_OK）・3回実行stdout byte-identical
（sha256 69f6a131…）・log.json決定論的（80,560 bytes・sha256 c7693e86…）。
stderrは環境由来node警告のみ（PIDはrunごとに異なる）。約15秒。
純JS・依存なし・BigInt Frac・float不使用・P1自己sha256照合。

## エピステミック

11×11空盤はUNKNOWN（不変）。verdicts不消費。check.py/build.py未実行
（repo checkoutなし・fast-lane慣例・開示）。PC到達不可（scheduled task）。
閉胞=弱argmin集合・LS中心の基底非依存性は標準理論（証明文）。
V=V₂₆・w*の存在はK2423（status: proved）の引用。

## 次課題

- K2427（D4D-PARITY）偶数m側への本手法（u領域符号チャート・case A/B・
  殻）の適用（K2471次課題(a)と同軸）。
- 11×11接続は長期レーン（不変）。

## 再採番（K2470→K2472・push後発覚）

push前のsearch_codeスキャンでK2470は未使用と判断したが、これはGitHub
コード検索インデックスの遅延による見逃しで、実際には22:11:01Zのcommit
38de3291で別レーンが K2470-character-twist-of-the-diamond.md
（文字ツイスト・w3q-character-twist-20261216）を出版済みだった。
AGENTS.md規約（main上のK番号は変更しない・衝突側が再採番）に従い、
本itemをK2472へ再採番し、item・README・本logの参照を全て更新。
K2472はcommit一覧とsearch_code双方で未使用確認済み。
教訓: K番号の未使用確認はsearch_codeだけでなく直近commit一覧
（list_commits・コミットメッセージのK番号言及）も確認すること。
