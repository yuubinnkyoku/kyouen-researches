---
id: K2520
title: "P(85)=34 の完全決定（level 18 全滅掃引・2,151,446,559 nodes・2独立実行 byte-identical）— level 18 復活点は w > 85・M(135)=135・M(136)=136・M(n)=n 全称範囲 [17,136]・奇数 open [137,4911] に縮小・P(n) ≤ 2n−136 (n ≥ 85)・(A) 会計の L=18 版は w=85..87 で有効（機械検証）"
kind: proposition
status: proved
topics:
- geometry
- rectangles
- fixed-width-transfer
- universal-theorem
aliases:
- P(85) exact value 34
- width 85 circle point maximum
- level 18 extermination width 85
- M(135) M(136) universal determination
- g0 accounting L=18 frontier w=87
scope: "幅 w 固定・長さ m 可変（全 m ≥ 1）の標準整数格子の単一円の格子点数 P(w)。P(85)=34（等号付き）。上界は点行証明書枠組み（mod 9×11 候補生成・REST6 bitset DFS）による level 18 全滅で、K0802/K0804/K2497 と同一の証明構造と (A)/(B)/(C) 継承前提（K2496 で明示化）を持つ。下界は 11050 円 witness で無条件。帰結の行剥ぎ帰納・M(n) 転移は全称。副成果として (A) 会計（K0797 convention B classMax）の L=18 要求に対する w=85..87 有効性の機械検証を含む。"
evidence: "数学的証明（REST6 掃引の L=18 適用・width84 出版版 width_sweep_L.mjs と意味的に同一の治具〔本キットのものは末尾LF修復版 sha256 88e198c7 が width84 MANIFEST と一致・main の width84 コピーの LF 欠落は erratum〕）。全 3,300 maximal mask（uniqueMasks 3,427・L=17 の 3,465 から |T|=17 の 48 集合が脱落・maximal 不変）を完走し leaves=0・生残0（totalNodes 2,151,446,559・442 chunks・capEsc 66）。level 18 全滅⟹行数 ≤ 17⟹点数 ≤ 34（各行 ≤ 2 点）。survivors(REST6) ⊇ survivors(REST16)（K0802/K0804 と同一の 2フェーズ論法）。g0 ≥ 2 形は K0797 convention B classMax 会計の L=18 版を本セッションで直接機械検証（g0_accounting_L18.mjs・出版版のパラメータ化派生・33法のまま w=85..87 で g2 cm=10(43)/10(43)/10(44)・g3 cm=17(29)<18・g4 cm=6(22)・g5 trivial(17)/cm=11(18)/cm=11(18)・K0788/K0792/K0794 base18 制御値と g3 size29 失敗 witness (0,1) mod 31 を完全再現・3回 byte-identical）。下界: 11050 円 (2x−105)²+(2y−105)²=11050 の行 0..82 内 34 点（17 二重行・v-span 83 ≤ 85・cert_coverage_audit.mjs WITNESS-11050 で再検証・sha256 は width84 kit の manifest 値 df1e33b9 と一致）。2 独立実行: run1/run2 同一環境で state byte-identical（elapsedMs 除く・run_compare_w85.json）。制御: w=26 L=12 で S* ちょうど1生残（totalNodes 1270・uniqueMasks 90/86 masks 出版値完全一致 + S* の6法 witness 直接検証・13行目の追加は常に殺される）・w=69 L=17 で出版値 totalNodes 122,980,751/52 chunks/esc 0 まで完全一致。上界の被覆は (A) 2α∈ℤ（classMax 会計 L=18）と (B) 99-coprime all-single（係数4マスク）で無条件・(C) 残類は 85 行窓に 35 単点行の密集が必要という K0802/K0804/K2497 と同一の継承前提（K2496）。"
relations:
- type: depends_on
  target: K2497
  note: 治具（L パラメータ化掃引機）と (A)/(B)/(C) 継承前提の直接の親。K2497 が残した「level 18 復活点は w > 84」を w=85 で前進
- type: depends_on
  target: K0797
  note: g0 会計（convention B classMax）。K0797 の「w=85..87 で不成立」は L=17 要求（classMax<17）に対するもので、g3 classMax=17 は L=18 要求（classMax<18）を満たすことを本項が機械検証した（会計表の直接計算・出版制御値完全再現）
- type: depends_on
  target: K0791
  note: 11050 円 witness（P(85) ≥ 34 の下界・34 点の再検証・83 行窓 ⊆ 85 行窓）
- type: related
  target: K2482
  note: 行剥ぎ帰納 P(n) ≤ P(w₀)+2(n−w₀) への w₀=85 供給。M(135)=135・M(136)=136・M(n)=n 全称範囲 [17,136]・奇数 open [137,4911] の帰結の正本は K2482 追記・依存辺は K2482 側に置き循環を回避
- type: related
  target: K2496
  note: 上界の (A)/(B)/(C) 被覆前提の明示化（本項の上界は K0802/K0804/K2497 と同一の継承前提を持つ）
artifacts:
- path: research/experiments/width85-p34-level18-20261216/scripts/width_sweep_L.mjs
  role: verifier
  note: 掃引機（width84 出版版の末尾LF修復・sha256 88e198c7 が width84 MANIFEST と一致）
- path: research/experiments/width85-p34-level18-20261216/scripts/g0_accounting_L18.mjs
  role: verifier
  note: K0797 出版版 g0_accounting_extended.ts の L/WMIN/WMAX パラメータ化派生（差分開示つき）。(A) 会計の L=18 w=85..87 有効性の機械検証
- path: research/experiments/width85-p34-level18-20261216/scripts/cert_coverage_audit.mjs
  role: verifier
  note: 11050 円下界 witness 再検証（WITNESS-11050）を含む被覆監査（width84 出版版の末尾LF修復）
- path: research/experiments/width85-p34-level18-20261216/scripts/ctrlA_survivor_check.mjs
  role: verifier
  note: CTRL-A S*={0,1,3,4,7,10,15,18,21,22,24,25} の6法 witness 直接検証（独立実装・S* は全法を通過し13行目の追加は常に殺される）
- path: research/experiments/width85-p34-level18-20261216/output/state_w85_L18.json
  role: data
  note: w=85 L=18 完走状態（totalNodes 2,151,446,559・442 chunks・capEsc 66・leaves=0・生残0・done=true）
- path: research/experiments/width85-p34-level18-20261216/output/acct_L18.json
  role: data
  note: L=18 会計 w=85..87 完走出力（3回 byte-identical・frontier=87・出版制御値完全再現）
- path: research/experiments/width85-p34-level18-20261216/output/run_compare_w85.json
  role: data
  note: run1/run2 byte-identity 記録（elapsedMs 除く）
- path: research/experiments/width85-p34-level18-20261216/output/width84_lf_erratum.json
  role: data
  note: width84 出版キットの末尾LF欠落 erratum（main 上の 5 ファイルが MANIFEST と不一致だが差は LF 1 バイトのみ・append で全ハッシュ一致・意味論的影響ゼロ・K2496/K2497 の結論は不変）
- path: research/experiments/width85-p34-level18-20261216/output/controls.json
  role: data
  note: 制御（CTRL-A/CTRL-B/ACCT-L18）と主実行の記録
- path: research/log/2026-12-16-width85-p34-claim-1045z.md
  role: log
  note: claim（1045z）・並走確認・計画
---

## 命題（証明済み・等号付き）

1. **P(85) = 34**（幅 85・連続整数行・全 m ≥ 1・標準整数格子・単一円の格子点数の最大）。
   - 下界（無条件）: 11050 円 (2x−105)²+(2y−105)²=11050 は行 0..82 の 83 行窓に
     17 二重行・34 点（K0791 の witness・機械再検証済み）。85 行窓はこれを含むので
     P(85) ≥ 34。
   - 上界: w=85 の全 3,300 maximal mask について level 18 の bitset DFS が
     leaves=0・生残 0（run1/run2 で state byte-identical・elapsedMs 除く）。
     行数 ≥ 18 の候補行集合は存在しない。各行 ≤ 2 点より P(85) ≤ 2·17 = 34。
2. **level 18 の復活点は w > 85**（K2497 の「w > 84 のどこか」を前進）。
3. **帰結（K2482 行剥ぎ帰納・全称）**: P(n) ≤ P(85) + 2(n−85) = **2n−136（n ≥ 85）**。
   2n−136 ≤ n ⟺ n ≤ 136 より **M(n) = n は 85 ≤ n ≤ 136 の全 n（奇数を含む）で
   全称確定**。特に **M(135) = 135・M(136) = 136**（K2482/K2486 の奇数 open の
   最初の2値が確定）。K2486 と合わせた奇数 open は [135,4911] →
   **[137,4911]（2388 個）** に縮小。n = 137 で行剥ぎ上界 138 = n+1 は K0776 と
   同値（次の前進は P(86)）。
4. **(A) 会計の L=18 版は w=85..87 で有効**（機械検証・本項の副成果）:
   K0797 の「w = 85..87 では不成立」は level 17 の要求（classMax < 17）に対する
   もので、g3 classMax = 17 は **L=18 の要求（classMax < 18）を満たす**。
   w=86 で新たに類サイズ 18 に達する g5 類は cm=11（bestM=19）・w=87 で
   類サイズ 44 に達する g2 類は cm=10（bestM=64）でkillされる。
   **level 17 会計フロンティア（w ≤ 84）と level 18 会計フロンティア（w ≤ 87）は
   分離する**。w ≥ 88 は g3 類サイズ 30..38 で単一法では L=18 要求を満たせるか
   未検証（K0800 joint 会計の L=18 版が次の課題）。

## 上界の証明構造と継承前提

- 掃引は K0802/K0804/K2497 と同一の枠組み: mod 9×11 候補生成（K0797 convention B）→
  maximal mask 3,300（K0803 支配補題と整合・uniqueMasks 3,427 は L=17 の
  3,465 から |T|=17 の 48 集合が脱落したもの・maximal 不変）→ REST6 bitset DFS
  （cap 2.4M・停滞時 dynCap 8倍・冪等再開）→ level 18 全滅。
- REST6 生残 0 ⟹ REST16 生残 0（REST6 は弱い枝刈りで生残を過大評価する側・
  K0802/K0804 と同一の 2フェーズ論法）。
- g0 ≥ 2 形の行数上限は K0797 classMax 会計の L=18 版（本項で w=85..87 を直接
  機械検証・上記 4.）。
- **被覆の前提（K2496 で明示化）**: 上界は (A) 2α ∈ ℤ 円（classMax 会計）と
  (B) 99-coprime all-single 円（係数4マスク）で無条件に成立する。(C) 残る未被覆類
  （2α ∉ ℤ かつ d_α·d_β が 3,7,11,19,23,29,43,47 のいずれかで割れる円）は
  all-single で P = 行数のため、P(85) > 34 には 85 行窓への 35 単点行の密集が
  必要。これは K0784/K0788/K0802/K0804/K2497 の全固定幅値が共有する継承前提
  であり、本項は新しい前提を導入しない（既知 all-single 円の最密は 9 行/45 行スパン）。

## 検証（2 独立実行 + 3 制御・全PASS）

- 主実行 2 回: run1/run2（同一環境・state byte-identical・elapsedMs 除く）。
  totalNodes 2,151,446,559・442 chunks・capEsc 66・leaves=0・生残0・done=true。
  呼び出しは nodeBudget 1e9 で冪等切断（from=941/2640 → 完走）。
  中断実験（外側タイムアウトで呼び出し途中切断）は chunk 境界再計上
  +800,000 の既知 artifact を示したが verdict 不変・破棄して clean に再実行した。
- CTRL-A w=26 L=12: 生残ちょうど 1 件・totalNodes 1270・uniqueMasks 90/86 masks
  が出版値と完全一致。S*={0,1,3,4,7,10,15,18,21,22,24,25} の 6 法 witness 直接
  検証（独立実装・S* は全法を通過し、13 行目の追加は常に殺される）。
- CTRL-B w=69 L=17: totalNodes 122,980,751・52 chunks・esc 0 まで出版
  state_w69.json と完全一致。
- ACCT-L18: K0797 会計の w=85..87 L=18 有効性（上記 4.・出版制御値完全再現・
  3回 byte-identical）。
- 11050 円 witness の 34 点・17 二重行・v-span 83 を整数演算で再検証
  （cert_coverage_audit.mjs WITNESS-11050・出力 sha256 は width84 kit manifest 値
  df1e33b9 と一致）。

## 副成果: width84 出版キットの末尾LF欠落 erratum

main 上の width84-p34-level18-20261216 のハッシュ対象 7 ファイルのうち
5 ファイル（README・両 scripts・audit_log.json・controls.json）がその MANIFEST-sha256
と不一致だが、**差は各ファイル末尾の LF 1 バイト欠落のみ**（LF を append すると
全 5 ハッシュが MANIFEST と完全一致・バイト単位で cmp 検証）。git blob SHA 照合
により本セッションの取得コピーは main と byte-identical。main 上の width84
スクリプトをそのまま実行して CTRL-A/CTRL-B 出版値を完全再現し、監査スクリプトは
manifest 値の出力を再現した（= manifest が正・main 側が 1 バイト欠落）。
意味論的影響ゼロ・K2496/K2497 の結論は不変。詳細は
width85 キット output/width84_lf_erratum.json。

## 第三者xcheck（1430z セッション・2026-12-16・全PASS）

claim（1045z）とは別セッション（1430z 高速レーン）による独立検証。キット:
research/experiments/width85-p34-xcheck-1430z-20261216/（28 ファイル・全点
git blob SHA fetch-back 検証済み）。

- **X0 fetch整合**: 出版キット 14 ファイルの sha256 が MANIFEST と完全一致
  （治具 width_sweep_L.mjs sha256 88e198c7 を含む）。
- **X1 主掃引完全再実行**: 1 コア CPU クォータ環境で出版プロトコル
  （node width_sweep_L.mjs 85 1000000000 3600 18・budget 支配）を 3 呼び出しで
  再実行。出版カット点 from=941/2640 を完全再現し、最終 state が出版
  state_w85_L18.json と elapsedMs を除き byte-identical（compare_state.py 11/11・
  chunks 配列は要素単位で完全一致・totalNodes 2,151,446,559・442 chunks・
  capEsc 66・leaves=0・生残0）。比較 3 回は log ごと byte-identical。
- **X2 制御群 12/12**: CTRL-A（w=26 L=12・生残1・totalNodes 1270）・CTRL-B
  （w=69 L=17・totalNodes 122,980,751・52 chunks）・ACCT-L18・AUDIT・SURV の
  各 3 回実行が byte-identical かつ出版出力と完全一致。
- **X3 claim 順序**: claim 551470cd（10:43:35Z）が出版 7da42006（11:16:36Z）に
  先行（get_commit committer date の機械比較・33m01s 差）。
- **MUT 変異試験 5/5**: totalNodes 桁・survivors・chunk nodes・chunk lastDone・
  done フラグの 5 変異を compare_state.py がすべて検知。
- **開示**: x1_state の初回 push はツールチェーンの 64KB 読み取り上限で
  63,995 バイトに切断された。出版 state（X1 で elapsedMs 以外の完全一致が
  確定済み）の elapsedMs 40725→160195（再実行最終呼び出し値・x1_call3.log）
  置換でバイト再構成し、git blob SHA 47d02572 が sandbox 喪失前のローカル
  実測値と一致することで原本性を機械検証して修復した（erratum コミット
  8c763750）。他 27 ファイルは初回から byte-exact。

## 限界

- 標準整数格子限定。任意間隔平行行には主張しない。
- w ≥ 86 は open（level 18 の復活点は w > 85 のどこか・(A) 会計 L=18 版は
  w=86/87 まで機械検証済みなので掃引の実行が残る）。
- (C) 類の行数上限は継承前提（証明なし・K2496 参照）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
