---
id: K3151
title: "P(88)=36・P(89)=36 の完全決定（level 19 全滅掃引・2,278,639,595/2,818,639,595 nodes）— level 19 復活点は w > 89・(A) 会計の単一法フロンティア確定（L=19 は 99・L=18 は 93）・K0800 joint 証明書との合成で L=18/L=19 とも w ≤ 114 で有効・level 19 掃引キャンペーン w=90..99 は会計前提済み"
kind: proposition
status: proved
topics:
- geometry
- rectangles
- fixed-width-transfer
aliases:
- P(88) exact value 36
- P(89) exact value 36
- level 19 accounting frontier 99
- g3 single-modulus classMax sizes 30-38
scope: "幅 w 固定・長さ m 可変（全 m ≥ 1）の標準整数格子の単一円の格子点数 P(w)。P(88)=36・P(89)=36（等号付き）。上界は level 19 全滅掃引（K0802/K0804/K2497/K2520/K3147 と同一の証明構造と (A)/(B)/(C) 継承前提）。副成果として (A) 会計（K0797 convention B classMax）の単一法フロンティアの確定（L=19 は w ≤ 99・L=18 は w ≤ 93）と、g3 s34..38 の K0800 joint 証明書による w=100..114 への延伸確認を含む。"
evidence: "数学的証明（REST6 掃引の L=19 適用・width86-87 キット出版版 width_sweep_L.mjs sha256 88e198c7 を byte-unmodified で使用）。w=88 L=19: 全 3,300 maximal mask 完走・leaves=0・生残0（totalNodes 2,278,639,595・443 chunks・capEsc 74・uniqueMasks 3,398）→ 行数 ≤ 18 → P(88) ≤ 36。w=89 L=19: 同（totalNodes 2,818,639,595・546 chunks・capEsc 92・uniqueMasks 3,412・leaves=0・生残0）→ P(89) ≤ 36。下界は P(87)=36（K3147）と単調性 P(w) ≥ P(w−1)。w=88 の chunk-1 は環境リセットまたぎで完全再現（1e9 nodes・from=920・154 chunks・capEsc 39・uniqueMasks 3,398・leaves=0 が一致・決定的掃引の独立再現）。会計: 出版 g0_accounting_L18.mjs / g0_accounting_L19.mjs で L=18/L=19・w=88..114 を走査（L=19 フロンティア 99・L=18 フロンティア 93・出版制御値完全再現）。g3 単一法 classMax: s30=17(m31)・s31=17(m31)・s32=18(m31)・s33=18(m121)・s34=19(m121)・s35=20(m49)・s36=21(m49)・s37=22(m19)・s38=22(m19)。L=19 要求（<19）は s30..33 で単一法成立・s34..38 は不成立だが K0800 joint 証明書 {19,23,29,31}（J ≤ 16・3経路検証済み）でカバー → L=18/L=19 とも (A) は w ≤ 114 で正当化（g3 s39..44 = w=115..132 は K0800 open のまま）。survivors(REST6) ⊇ survivors(REST16)（K0802/K0804 と同一の 2フェーズ論法）。上界の被覆は (A) 2α∈ℤ（classMax 会計・w=88/89 は単一法で機械検証）と (B) 99-coprime all-single（係数4マスク）で無条件・(C) 残類は行数上限という K2496 と同一の継承前提。"
relations:
- type: depends_on
  target: K3147
  note: 治具・(A)/(B)/(C) 継承前提・P(87)=36 下界の直接の親。level 19 掃引キャンペーンの最初の 2 幅
- type: depends_on
  target: K0797
  note: g0 会計（convention B classMax）。単一法フロンティアの L=18/L=19 版を本項が機械検証
- type: related
  target: K0800
  note: g3 s34..38（w=100..114）の joint 合同証明書 {19,23,29,31}（J ≤ 16）。本項は単一法が落ちる s34..38 を K0800 の既証 joint 証明書でカバーし、L=18/L=19 の (A) 有効範囲を w ≤ 114 に確定。K0800 の「g3壁は level 17 要求のアーティファクト」の見立てを L=18/19 でも再確認
- type: related
  target: K2496
  note: 上界の (A)/(B)/(C) 被覆前提の明示化
artifacts:
- path: research/experiments/width88-89-p36-level19-20261224/scripts/width_sweep_L.mjs
  role: verifier
  note: 掃引機（width86-87 キット出版版そのもの・sha256 88e198c7）
- path: research/experiments/width88-89-p36-level19-20261224/scripts/g0_accounting_L18.mjs
  role: verifier
  note: 会計 L パラメータ化版（同・sha256 757101306）
- path: research/experiments/width88-89-p36-level19-20261224/scripts/g0_accounting_L19.mjs
  role: verifier
  note: 会計 L=19 最小パッチ版（同・sha256 37023c5c）
- path: research/experiments/width88-89-p36-level19-20261224/output/state_w88_L19.json
  role: data
  note: w=88 L=19 完走状態（全滅・totalNodes 2,278,639,595・443 chunks・capEsc 74）
- path: research/experiments/width88-89-p36-level19-20261224/output/state_w89_L19.json
  role: data
  note: w=89 L=19 完走状態（全滅・totalNodes 2,818,639,595・546 chunks・capEsc 92）
- path: research/experiments/width88-89-p36-level19-20261224/output/acct_L19_w88_114.json
  role: data
  note: L=19 会計 w=88..114 走查出力（単一法フロンティア 99・g3 s30..38 単一法表・出版制御値完全再現）
- path: research/experiments/width88-89-p36-level19-20261224/output/acct_L18_w88_114.json
  role: data
  note: L=18 会計 w=88..114 走查出力（単一法フロンティア 93）
- path: results/fixed-width/pw_circle_point_max.csv
  role: data
  note: P(w) 表への w=88（36）・w=89（36）行追加
- path: research/log/2026-12-24-width88-89-p36-done-0400z.md
  role: log
  note: 完了ログ（K3147 続編・環境リセットまたぎ再現・次回候補）
---

## 命題（証明済み・等号付き）

1. **P(88) = 36**（幅 88・連続整数行・全 m ≥ 1・標準整数格子・単一円の格子点数の最大）。
   - 下界: P(87)=36（K3147）と単調性。
   - 上界: w=88 の全 3,300 maximal mask について level 19 bitset DFS が leaves=0・生残 0
     （totalNodes 2,278,639,595・443 chunks・capEsc 74・uniqueMasks 3,398）。
     行数 ≥ 19 の候補行集合なし ⟹ 行数 ≤ 18 ⟹ 各行 ≤ 2 点より P(88) ≤ 36。
2. **P(89) = 36**（同構造・totalNodes 2,818,639,595・546 chunks・capEsc 92・
   uniqueMasks 3,412・leaves=0・生残0）。
3. **level 19 の復活点は w > 89**（w=87/88/89 は level 19 全滅）。
4. **(A) 会計の単一法フロンティア（機械検証・本項の副成果）**:
   - **L=19 は w ≤ 99**: g3 単一法 classMax は s30=17(m31)・s31=17(m31)・
     s32=18(m31)・s33=18(m121) で全て 19 未満。g2 s44..50 cm=10/11・g4 s22..25 cm=6/7。
   - **L=18 は w ≤ 93**: w=94 で g3 s32 cm=18 ≥ 18 が初の単一法不成立。
   - **w=100..114 は K0800 joint で有効**: g3 s34..38 の単一法 classMax は
     19/20/21/22/22 で L=19 要求を満たさないが、K0800 の joint 合同証明書
     {19,23,29,31}（全 (a,u) で joint 通過数 J ≤ 16・DFS/BFS/ブルートフォース
     3 経路一致・2026-11-13 出版）が J ≤ 16 < 18, 19 を与える。
     よって **(A) は L=18/L=19 とも w ≤ 114 で正当化される**。
   - g3 s39..44（w=115..132）は K0800 の open のまま（深い素数冪・meet-in-the-middle が延伸候補）。
5. claim 1120z/1145z の「w ≥ 88 は g3 類サイズ 30..38 の L=18 会計が未検証
   （K0800 joint 会計の L=18 版が別課題）」は本項で解消:
   - L=19 キャンペーン（P(w)=36 の上限判定）は w=88..99 まで単一法のみで会計前提が揃い、
     w=100..114 は K0800 の既証 joint 証明書を引用すればよい（J ≤ 16 は L 非依存）。
   - L=18 の会計は w=93 まで単一法・w=94..114 は joint（J ≤ 16 < 18）。

## 上界の証明構造と継承前提

- 掃引は K0802/K0804/K2497/K2520/K3147 と同一の枠組み: mod 9×11 候補生成
  （K0797 convention B）→ maximal mask 3,300 → REST6 bitset DFS
  （cap 2.4M・停滞時 dynCap 8倍・冪等再開）→ level 19 全滅。
- REST6 生残 0 ⟹ REST16 生残 0（同一の 2フェーズ論法）。
- g0 ≥ 2 形の行数上限は classMax 会計: w=88/89 の全形式（g2 s44/45・g3 s30・
  g4 s22/23・g5 s18 は L=19 で自明）を本項で単一法により機械検証
  （acct_L19_w88_114.json・acct_L18_w88_114.json・出版制御値完全再現）。
- **被覆の前提（K2496）**: (A) 2α ∈ ℤ 円（classMax 会計）と (B) 99-coprime all-single 円
  （係数4マスク）で無条件。(C) 残る未被覆類は P = 行数のため P(88)/P(89) > 36 には
  88/89 行窓への 37 単点行の密集が必要。既存の全固定幅値が共有する継承前提で
  本項は新しい前提を導入しない。

## 検証

- w=88: 3 冪等呼び出しで完走。chunk-1（1e9 nodes・from=920・154 chunks・capEsc 39・
  uniqueMasks 3,398・leaves=0）は環境リセット（Koyeb リモートコマンド障害）をまたいで
  完全再現（出版済みキットから治具再取得・sha256 全一致・決定的掃引の独立再現）。
- w=89: 3 冪等呼び出しで完走・全滅（run2 は次回候補）。
- 会計走査: L=18/L=19・w=88..114（出版制御値完全再現・frontier 99/93）。

## 限界

- 標準整数格子限定。任意間隔平行行には主張しない。
- w=90..99 の掃引は未実施（会計前提は本項で済み・level 19 掃引キャンペーンの継続課題）。
- w ≥ 115 は g3 s39..44 の joint 会計が open（K0800 resume）。
- (C) 類の行数上限は継承前提（証明なし・K2496 参照）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
