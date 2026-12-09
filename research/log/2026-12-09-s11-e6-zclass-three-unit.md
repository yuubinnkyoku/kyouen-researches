# 2026-12-09 s11高速レーン: 補題A'（ℓ=3単位）で95分岐全scooped・DEAD類台帳・neither軌道上界の全面更新

第22セッション。前回（K1994/K1995、a844d1b1）の残課題①
「ℓ=3単位・pq偶数2単位のパターン決定補題で残り75分岐をscooped化」に
取り組み、**補題A'を紙証明で確立**して95候補分岐をすべてscoopedにし、
全クラス台帳を更新した。結論: **scooped 95/95**、**DEAD 37,974類**
（j = v₃(g) = 0 は実現不能）、**neither軌道上界 = #MIXED が全95分岐で
成立**（neg(17305348,12046613) 18144→4788、pos(301729,60817) 14688→6180、
pos(89,17) 208→36 ほか）、**e5の結果はtypeE5として完全再現**
（95/95、e5-scooped 20分岐は型完全一致）。MIXED=0の分岐は0個で、
構造ルートの大域neither自由閉包は今回もなし。

## 成果

1. **K1996**（proposition/proved）: 補題A'（ℓ=3単位）と系D'/E'。
   - 前提: 3^k‖C、3∤pq（gcd(C,pq)=1から自動）、e:=v₃(aL)≧2
     （k≧2では=2ちょうど）。
   - (i) v₃(w²+1)=0 常に（w²≡0,1 mod 3）⟹ (0.4)から
     **v₃(s⁺)+v₃(s⁻)=2k ちょうど**。
   - (ii) a+b=2k≧2 と s⁺−s⁻=6w から min(a,b)≧1 ⟹ **3|r 常に**、
     v₃(X)=e+v₃(w)≧2 から **3|g 常に（j≧1）**。
     ∴ **j=0 の列挙z類は実現不能（DEAD）**。
   - (iii) k=1: (a,b)=(1,1) のみ ⟹ 3単位は**常にneutral**。
   - (iv) k≧2: neutral ⟺ j≧k ⟺ (a,b)=(k,k)。非neutral ⟺ a≠b ⟹
     j=min(a,b)∈[1,k−1]、**ブロック側付値はjちょうど、被覆側は2k−j
     ちょうど**（v₃(r)=min(a,b)、v₃(w)=j−1 ちょうど を導出）。
   - (v) **dichotomy は補題Aと同一の判定式**:
     σ=+1（s⁺ブロック・s⁻被覆）⟺ z≡+3pq (mod 3^{2k−2j})。
     導出: z≡(aL/3)w₁r̃⁻¹ (mod 3^{2k−2j})（w=3^{j−1}w₁、r=3^j r̃）、
     被覆側 s⁻=3^j(r̃−w₁) の付値 2k−j から r̃≡w₁、
     aL/3−3pq=±2C²/3 の v₃=2k−1≧2k−2j (j≧1)。
   - (vi) **列挙類側のdichotomy保証**: v₃(g)∈[1,k−1] のz類は
     v₃(M)=2k+2−2j≧4>2=v₃(Δ') から **v₃(z)=1 ちょうど**、
     Z=z/3 が Z²≡(aL/9)pq≡p²q² (mod 3^{2k−2j}) ⟹ Z≡±pq
     （3∤2pq、ちょうど一方）。∴ dichotomy失敗クラスは存在しない。
   - 系E': 3単位は非neutralなら常にhard（w²≡−1 mod 3 不可解、softなし）。
   - **pq偶数の2単位はvacuous**: gcd(C,pq)=1 ⟹ 2|pq なら 2∤C で
     2単位が存在しない。∴ 補題A/A'/Bで全単位カバー、**95分岐すべて
     scooped**、系Dが全分岐に適用可能（系D'）。
2. **K1997**（computation/computed）: E6キットによる全適用。
   - **scooped 95/95**、unscooped 0。前提検査（v₃(aL)≧2・k≧2で=2・
     pq偶数2単位不在）0失敗。
   - 117,170類の再分類: **DEAD 37,974・MIXED 44,254・boundLive
     79,196**。bound照合95/95、countPP照合19,721件、dichotomy 0失敗。
   - 補題A'点検査 324+1,872+104=2,300件（3|r・付値和=2k・k=1の(1,1)）
     0失敗。実点の被覆深さ 2k−j・ブロック側 j が**ちょうど**である
     ことを全決定3単位で検査。
   - **e5完全再現**: typeE5計数・bound・canonicalKnown 95/95一致。
     e5-MIXED 42,832 = kept 28,960 + lostToDead 13,872（95/95で
     kept+lost=e5MIXED）、newFromThree 15,294、
     e6 MIXED 44,254 = kept+newFromThree ✓。
     **e5-scooped 20分岐はe6型と完全一致（DEAD 0）20/20**。
   - neither点4/4がMIXED類（系D'）。172/172軌道が単一類（再確認）。
     |w|≦25000掃引124点は全点センサス内。
   - **上界更新（75分岐の新規scooped、代表例）**:
     neg(17305348,12046613) 18144→4788、pos(301729,60817) 14688→6180、
     pos(2026009,53353) 7344→3586、pos(577,145) 6732→1728、
     pos(5473,1) 6048→1956、pos(471745,99793) 4284→2434、
     neg(1338397,1020548) 3888→1770、pos(89,17) 208→36、
     neg(2137,1220) 144→18。
   - **MIXED=0の分岐は0個**。e4 threshold PASS 9分岐（neg(2137,1220)
     など）は構造ルートでは閉じないことが確定（MIXED 18>0）。
     構造的閉包の新規なし。
   - hard-neither類（gap≦80）: pos(121138,35369) 6/6、pos(1465,2) 36/36、
     pos(8875105,825266) 36/36、neg(3809,3137)/neg(949,493) 2/22
     （e5と不変。3単位を含む分岐のhard/softも確認）。

## キット

`research/experiments/e6-zclass-three-unit-20261209/`:
e6_zclass_three_unit.js（e5スクリプトをsha256ピンでbyte-exact取得し
23+個のexact-matchパッチで相対生成したprovenanceスクリプト make_e6.py
による。S0ピン→S9要約、BigIntのみ、入力は e3/e4/e5 キット出力の
sha256ピン、__dirname基準絶対パス）、run1/run2 各 e6.log
（TOTAL_BAD=0、byte-identical、sha256 44121319…）、README.md、
MANIFEST-sha256.txt。

## 実装メモ（再現性）

- **e5-MIXEDの単調性チェックは数学的に誤り**: 初版S9は「MIXEDはe5から
  減少しない」を検査してTOTAL_BAD=13（全13件がこの検査由来）。
  lostToDead（e5-MIXED類のDEAD化）は正当な減少なので、正しい検査は
  「kept+lostToDead=e5MIXED」+「e5-scooped 20分岐は型完全一致」。
  修正後にTOTAL_BAD=0。
- typeE5再現の要点: e5の分類は「ℓ=3単位のsig='U'・scooped=!has3」で
  再現できる。e5-scooped 20分岐（3単位なし）では型が変わらないこと、
  unscooped 75分岐ではe5-OPEN類の一部がMIXED化（newFromThree）・
  e5-MIXED類の一部がDEAD化（lostToDead）することを分解して計上。
- make_e6.pyのパッチはexact-match単体assert（出現回数=1）。
  今回、旧版の「S4 counts DEAD init」パッチと新編集の「S4 countsE5」
  パッチが同一段落を二重に書き換える競合を起こし、生成assertで検出・
  解消した（単一パッチに統合）。
- GitHub items ディレクトリのlistは1000件打ち切り。K番号の空き確認は
  code search（`id: K1996`）で行う（前回と同じ教訓の再適用）。

## 決定・方針

- **パターン決定は完結**: 95候補分岐の全単位が補題A/A'/Bのスコープ内。
  今後の上界更新はMIXED類の実現判定（= neither軌道の存在判定）に
  かかる。形式類群・主性判定は長期レーン。
- 高速レーンの次候補:
  (a) hard-neither類の未実現性の十分条件の一般化（K1994系F・系E'の
      さらに先。例: ブロック側付値jとε'の周期の相互作用）、
  (b) MIXED類の実現可能性の小ε'分岐での直接判定（ε'が小さい分岐から
      個別に閉じる）、
  (c) r人対戦・d次元版のパターン決定補題の一般化（補題A/A'/Bの
      高次元類似）。
- 11×11巨大探索への接続: 系D'により95候補分岐のneither軌道数上界が
  #MIXEDに確定したので、長期レーンの実現判定は「#MIXED類の個別判定」
  に純化される（探索空間の縮約として記録）。

## エピステミック状態

- K1996の補題A'・系D'/E'は紙証明つき（K1996本文）。数値的前提
  （v₃(aL)、pq偶数2単位不在）と点・類レベルの検査はE6で機械検証。
- K1997は有限計算（列挙・照合・歩行検査）。計算結果を全称定理としては
  主張しない。
- 95分岐の「上界= #MIXED」は系D'による上界であり、MIXED類の実現可能性
  は未解決（大域neither自由は未確定）。
- 11×11空盤はUNKNOWN（消費しない）。check.py/build.py 未実行
  （repo checkout なし・パソコン到達不可・慣例開示）。
