# DECLARATION — AG(2,q) s=2 子profile決定性の q=13 検査 (ag2q13-childprofile-determinacy-20261128)

- 実験ID: `ag2q13-childprofile-determinacy-20261128` (高速レーン)
- 方式: publish-then-execute・単一オーナー。本宣言を出版した後、
  事前登録値と fresh 再実行が完全一致することを確認してから kit を出版する。
- 宣言時 HEAD pin: `f0d60c57f0dc499e15cf9524ac83278bbd473cc0`
  (path-independent。n11長期レーン・REMOレーンの並走commitと衝突しない個別pathのみを作成する)
- K番号: 仮採番 **K1407** (統合時に衝突解消の対象)

## 目的

K1405 の次課題「q=13 錐DPでの K1405 補題と K3/K4 (子profile多重集合・集合のみ)
決定性の成否」を決着する。特に:

1. K1405 補題 (セカントヒストグラムは (k,M) の関数) の q=13 での機械検証。
   備考: 錐位置はキャップなので全アフィン直線は S を高々2点で刺し、
   hist[2]=C(k,2), hist[1]=k(q+1)−2·C(k,2)。よって sechist は実は k 単独の
   関数である (K1405 の主張より強い形式)。q≤11 では全位置で直線掃引と
   閉形式の一致を機械検証し、q=13 では閉形式を用いる。
2. K3 (子profile多重集合のみ)・K4 ((k,M,子profile集合)) の q=13 成否。
   q≤11 では両者とも混合0だった。
3. profile の計算は新手法「割り算漸化式」
   Σ_{p∈add(S)} profile(S+p)[t] = (t−k)·profile(S)[t]
   (S⊆M 極大のとき M∖S の各点は S で加可能なので各 M がちょうど (t−k) 回
   数えられる) を用い、出版済み K1404/K1405 のサブマスク全列挙法で
   **in-place 減算**により全位置完全検証する (fail-closed)。

## 実装・較正

- `scripts/cone_keys13.c` (zig cc 0.13.0, tarball sha256
  `d45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea` でビルド)。
  q∈{5,7,9,11,13} の錐 F={0,1,q} 全位置 DP (169bit mask・オープンアドレス)。
- 出版済みキー族 12種 (kM, E, F, G, H, I, J, K1, K2, K3, K4, K5) を全て再現。
  子profile/M は整数ID正準化 (ベクトル/ビットマスクとの全単射・整列はID順。
  文字列辞書順との差は partition 不変)。
- 較正ターゲット: K1405 kit `shallow_q{5,7,9,11}.json` (py)・`node_q11.json`
  (node)・AG(2,q) スペクトラム kit `cone_ag2q{q}_py.json`・q13 kit
  `cone_ag2q13_node2.json` (calibration/ に同梱)。

## 事前登録値 (宣言前scratchで単一実装Cにより実行・開示)

scratch実行: 2026-11-28、q5..q13 各1走 (cq*.json)、以下の値を得た。
宣言後の fresh 再実行はこれらと完全一致しなければならない。

### q=5..11 較正 (12キーすべて出版値と一致しなければならない)

| q | kM | E | F | G | H | I | J | K1 | K2 | K3 | K4 | K5 |
|--:|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 6/0/0 | 6/0/0 | 4/2/46 | 7/0/0 | 7/0/0 | 7/0/0 | 7/0/0 | 7/0/0 | 7/0/0 | 6/0/0 | 6/0/0 | 7/0/0 |
| 7 | 12/0/0 | 12/0/0 | 6/3/940 | 15/0/0 | 15/0/0 | 15/0/0 | 15/0/0 | 15/0/0 | 15/0/0 | 13/0/0 | 13/0/0 | 15/0/0 |
| 9 | 29/1/75 | 29/1/75 | 8/5/21259 | 46/0/0 | 46/0/0 | 46/0/0 | 46/0/0 | 46/0/0 | 46/0/0 | 42/0/0 | 40/0/0 | 46/0/0 |
| 11 | 45/7/38092 | 45/7/38092 | 10/7/476573 | 318/1/90 | 387/7/1680 | 424/0/0 | 424/0/0 | 424/0/0 | 424/0/0 | 419/0/0 | 382/0/0 | 424/0/0 |

(cone_size 57/993/21353/476720, max_g 2/2/3/3, cone_maximal_counts も出版値一致)

### q=13 事前登録値 (クラス数/混合クラス数/混合位置数)

| key | classes | mixed_cls | mixed_pos |
|---|---:|---:|---:|
| kM | 93 | 33 | 1,589,600 |
| E_kM_sechist | 93 | 33 | 1,589,600 |
| F_k_sechist | 12 | 9 | 10,845,078 |
| G_kM_sechist_childM | 1,599 | 94 | 115,020 |
| H_kM_sechist_profile | 2,539 | 264 | 886,852 |
| I_kM_childProfile | 5,134 | 0 | 0 |
| J_kM_childM_childProfile | 5,134 | 0 | 0 |
| K1_k_childProfile | 5,134 | 0 | 0 |
| K2_M_childProfile | 5,132 | 2 | 904,344 |
| K3_childProfile | 5,126 | 2 | 904,344 |
| K4_kM_childProfileSet | 4,908 | 0 | 0 |
| K5_kM_childMP | 5,134 | 0 | 0 |

補助値: cone_size 10,845,290 / max_g 5 / distinct_profiles 2,508 /
distinct_M 46 / submask_work 139,215,232 /
signature_g (93クラス)・positions_by_k_g・mixed_signatures (33) は
出版 `cone_ag2q13_node2.json` と完全一致すること。

### 事前登録される主張 (fresh一致後に確定)

- **K3 (子profile多重集合のみ) は q=13 で決定性が崩壊**: 混合2クラス
  (計 904,344 位置, G∈{0,1})。q≤11 では混合0だった K1405 addendum の
  「子profile多重集合のみで決定」は q=13 に拡張できない。
- **I=(k,M,子profile多重集合) と K4=(k,M,子profile集合) は q=13 でも混合0**:
  (k,M) があれば子profileの決定力は q=13 でも完全。
- 混合2クラスの構造: 子のprofile IDが全て同一 (多重集合 "6,6" と "6,6,6,6")
  という縮退ケースで、同じ子profile集合でも (k,M) が異なり G が分岐する
  (K1=(k,·) は混合0・K2=(M,·) は混合2 のまま → 分岐の本質は k 側)。

## 検証ゲート (fresh実行後に全PASSが必須)

1. V1 q=5,7,9,11 の12キーが出版 shallow/node 値と完全一致。
2. V2 q=5,7,9,11 の cone 基礎統計が出版スペクトラム kit と一致。
3. V3 q=13 の cone_size/max_g/maximal_counts/positions_by_k_g/signature_g/
   mixed_signatures/parity が出版 q13 node2 kit と完全一致。
4. V4/V6 q=13 キー結果・補助値が本宣言の事前登録値と完全一致。
5. V5 全q: profile_bruteforce_violations=0・profile_divisibility_violations=0・
   profile_bruteforce_missing=0・sechist_formula_mismatches=0・
   uniform_parity_violations=0。
6. V7 決定性: 同一バイナリでの2連続実行が全出力 byte-identical。
7. V8 セカント閉形式: q≤11 全位置で直線掃引 sechist == 閉形式
   (hist[2]=C(k,2), hist[1]=k(q+1)−2C(k,2))。

標準 11×11 盤の verdict は消費しない (全時点 UNKNOWN)。
有限錐計算の主張であり、一般 q への外挿はしない。
