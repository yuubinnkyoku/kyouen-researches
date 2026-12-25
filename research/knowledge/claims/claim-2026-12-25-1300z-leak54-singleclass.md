# claim 2026-12-25 1300z: leak54-singleclass

- **status: CLOSED**
- session: 2026-12-25 1300z fastlane
- kit: research/experiments/leak54-singleclass-1300z-20261225/
- K item: K3259-fullcyc-class（更新）・K3260-regcyc-class（更新）

## claim

K3259 の明示的ギャップ「leak 例外 (5,4) の単一類は導出のみ
（DFS 等号 36864 = 737280/20 + 補題 (3)・機械直接列挙は |Aut| 大で
実施せず）」を解消し、**直接認証へ昇格**する。あわせて K3260
REG-CYC-CLASS の APP-LEAK 認証テンプレート（(i) R 単一軌道 +
(ii) im μ 全射の 2 検査だけで単一類を構造認証）の (5,4) 適用を
完了する。

主要な結果（すべて computed・有限完全・決定的）:

1. **Aut(E_5×E_4) 全要素取得**: K3258 の完了法 DFS に要素収集を加え、
   737280 元（重複なし）を取得。全要素が basis を C に写すことを
   直接走査（collected ⊆ Aut）し、|collected| = 737280 = K3258 の
   |Aut| と合わせて collected = Aut。単位元・逆元閉も確認。
2. **(5,4) 単一類の直接認証**: full 20-cycle c の共役閉包 =
   36864 個の full cycle 全体（集合完全一致）。#full = 36864 =
   737280/20（K3258/K3259 DFS 値の回帰）。**K3259 の導出を
   機械直接確認で置き換え**。
3. **EQUAL-CHAR ルート（K3260 テンプレートの (5,4) 実証）**:
   (i) R = 36864/φ(20) = 4608 個の正則巡回部分群が ⟨c⟩ の共役軌道で
   全被覆（単一軌道）・(ii) im μ = U(20) = {1,3,7,9,11,13,17,19}
   全射。この 2 検査だけから THM-EQUAL-CHAR により単一類・
   #full = |Aut|/N が従い、直接計算と一致。**36864 個の full cycle
   を 1 個も列挙せずに等号認証できることの実証**
   （大きな Aut への認証テンプレート）。
4. **(3,4) 回帰・相互検証**: 同一パイプラインで (3,4) は
   2304 元・収集集合が stab_e34 構成と集合一致（DFS 完了法と
   構成ルートの相互検証）・192 full・単一類・R 48 単一軌道・
   im μ = U(12)（K3259/K3260 の値と全一致）。

検証: 単一ファイル検証器 scripts/leak54_singleclass_verify.py
（stdlib のみ・決定的・約 31 秒・別 cwd 再実行で log byte-identical・
JSON は meta.elapsed_sec 以外 byte-identical）が **5 checks ALL PASS**:
dfs34_collect・dfs54_collect・class54_direct・equal_char54・regression34。

## 反映

- kit 4 ファイル（README・scripts/leak54_singleclass_verify.py・
  outputs/leak54_singleclass_verify.json・outputs/leak54_singleclass_verify.log）。
- K3259 item: (5,4) bullet を導出から直接認証へ昇格・artifacts に
  kit 4 ファイル追加・検証セクションに 1300z 追試行・open_questions に
  解決注記（単一類特徴づけ・φ(N) 冪の一般論は K3260 で解決・
  (5,4) は直接認証済み）。
- K3260 item: エピステミック状態の (5,4) 行を直接認証済みへ更新・
  open_questions の「APP-LEAK の (5,4) 直接適用」を完了扱いに更新
  （残るは m≥7 leak 家族と Aut(E_4×E_6)）。
- log: research/log/2026-12-25-leak54-singleclass-1300z.md。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo 方針）。
- 本 claim は同一セッションの K3260 出版（2af143c3・CLOSE 871373f6）に
  続く第2キット。K番号の新規取得なし（既存 K3259/K3260 の更新のみ）。
- 新規パス（claim・log・kit 4 ファイル）は出版時点の最新 main で
  404 確認後に push。

## CLOSE

- 出版コミット: c85ed666（8ファイル・1コミット・main）。
- fetch-back 照合: 8/8 byte-exact（remote 取得内容 == local 生テキスト・
  git blob SHA-1 全一致: kit README 0743919e・verify.py b6791a56・
  verify.json b6b2340e・verify.log 8adcbcf9・K3259 item 55dcdd8d・
  K3260 item 157dd89a・claim 0a6229dc・log 4f15e5bc）。
- 検証: ALL PASS・5 checks・決定的（別 cwd 再実行で log byte-identical・
  JSON は meta.elapsed_sec 以外 byte-identical）・stdlibのみ・約31秒。
- 新規パス 6 件（kit 4・claim・log）は出版時点の最新 main で
  取得 404 を確認後に push。K3259/K3260 は最新 main から取得した
  現行テキストに最小差分編集を適用（構造検査: relations 3・
  artifacts 8・主張番号すべて保持）。
- 出版前 HEAD は c04ee9a7（n11 長期レーンの push を含む・
  K3259/K3260 の同時更新なし・パス衝突なし）。
