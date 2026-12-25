# 2026-12-25 1300z fastlane: leak54-singleclass（(5,4) 単一類の直接認証・K3259 昇格・K3260 テンプレート実証）

## 実行概要

- K3260 出版（regcyc-class・2af143c3 → CLOSE 871373f6）に続く同一実行内の第2キット。
- K3259 の明示的ギャップ「(5,4) の単一類は導出のみ（|Aut| = 737280 が大きく機械直接確認を実施せず）」を解消。
- 手法: K3258 の完了法 DFS（stab 構成の健全性検査のみ）に**要素収集**を加え、Aut(E_5×E_4) 全 737280 元を取得。共役閉包の直接計算と、K3260 EQUAL-CHAR の軽量 2 検査（(i) R 単一軌道・(ii) im μ 全射）の両ルートで単一類を認証。

## 結果

- (5,4): #full = 36864 = 737280/20・**c の共役閉包 = 36864 full 全体（単一類の機械直接認証）**。
- EQUAL-CHAR ルート: R = 4608 が正則巡回部分群の単一共役軌道・im μ = U(20) = {1,3,7,9,11,13,17,19} 全射。**full cycle を 1 個も列挙せずに**等号・単一類が従う（大きな Aut への認証テンプレート実証）。
- (3,4) 回帰: 同一パイプラインで 2304/192・単一類・R 48・im μ = U(12)。収集集合が stab_e34 構成と集合一致（DFS 完了法と構成ルートの相互検証）。
- 検証器 5 checks ALL PASS・約 31 秒・決定的（別 cwd 再実行 log byte-identical・JSON は meta.elapsed_sec 以外一致）。

## 反映

- kit 4 ファイル（README・verify.py・verify.json・verify.log）を research/experiments/leak54-singleclass-1300z-20261225/ に出版。
- K3259: (5,4) bullet を導出から直接認証へ昇格・artifacts に kit 追加・検証セクションに 1300z 追試行・open_questions に解決注記。
- K3260: エピステミック状態の (5,4) 行を直接認証済みへ更新・open_questions の (5,4) 適用を完了扱いに。
- claim: claim-2026-12-25-1300z-leak54-singleclass.md（OPEN → CLOSE）。

## 次の候補（次回以降）

- m≥7 leak 家族（Aut(E_m×E_4)）での #full/|Aut|/N 比・単一類の直接認証（収集 DFS は |Aut| がさらに大きくなるので EQUAL-CHAR ルート主体へ）。
- Aut(E_4×E_6) の完全同定と同様の認証。
- Hol(C_N) N=10..16 の full cycle 目録・#orbits ≥ 3 探索（K3260 open）。
