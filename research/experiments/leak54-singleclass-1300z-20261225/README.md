# leak54-singleclass: Aut(E_5×E_4) の full 20-cycle 単一類の直接認証（K3259 evidence upgrade・K3260 テンプレート適用）

- session: 2026-12-25 1300z fastlane（K3260 出版に続く同一実行内第2キット）
- kit: research/experiments/leak54-singleclass-1300z-20261225/
- 更新対象 K item: K3259-fullcyc-class（(5,4) の単一類: 導出 → 直接認証へ昇格）・
  K3260-regcyc-class（APP-LEAK の (5,4) 適用完了・エピステミック状態更新）
- 前提: K3258（|Aut(E_5×E_4)| = 737280・完了法 DFS）・
  K3259（(5,4) は DFS 等号 + 補題 (3) から**導出**・機械直接列挙は |Aut| 大で
  実施せずと明記）・K3260（EQUAL-CHAR: 等号 ⟺ (i) R 推移 + (ii) μ 全射）

## 背景

K3259 は leak 例外 (5,4)（|Aut| = 737280・N = 20・#full = 36864）の
単一類を「DFS 等号 36864 = 737280/20 + 補題 (3)」から導出し、
直接の共役類列挙は実施していなかった。本キットは完了法 DFS に
**要素収集**を加えて Aut の全 737280 元をバイト列で取得し、
(a) 共役閉包の直接計算、(b) EQUAL-CHAR の軽い 2 検査、の両ルートで
単一類を認証する。

## 収集の健全性（完備の論拠）

- 決定集合 basis_words(m,n) は C = E_m×E_n を F₂ 上で張る
  （dim C = m+n−2 = basis サイズ・線形独立）。点置換は F₂^N 上
  線形（π(w₁⊕w₂) = π(w₁)⊕π(w₂)）なので、basis を保つ完備は
  C 全体を保つ。
- 全点が決定集合に覆われる（pt_basis が空の点なし）ので完備は
  Aut とちょうど一致する（オーバーカウントなし）。
- **独立確認**: 収集した 737280 元すべてが basis 語を C に写すことを
  直接走査（collected ⊆ Aut）。|collected| = 737280 = K3258 の
  |Aut| と合わせて collected = Aut が従う。
- (3,4) では収集集合が stab_e34 構成（2304・K3258 E34-RM）と
  **集合一致**することを二重確認（DFS 完了法と構成ルートの相互検証）。

## 主張（computed・有限完全）

Aut(E_5×E_4)（737280 元・N = 20）について:

1. **#full = 36864 = |Aut|/20**（K3258/K3259 DFS 値の回帰）。
2. **単一類（直接）**: full 20-cycle c の Aut 内共役閉包は
   36864 個の full cycle 全体と一致（集合完全一致）。
   **K3259 の導出から直接認証へ昇格**。
3. **EQUAL-CHAR による構造認証（K3260 テンプレートの実証）**:
   (i) R = 36864/φ(20) = **4608 個**の正則巡回部分群は ⟨c⟩ の
   共役軌道で全部覆われる（単一軌道）・
   (ii) 乗数写像の像 **im μ = U(20) = {1,3,7,9,11,13,17,19}** が全射。
   この 2 検査だけから K3260 THM-EQUAL-CHAR により単一類・
   #full = |Aut|/N が従い、直接計算 (2) と一致。
   **36864 個の full cycle を 1 個も列挙せずに等号認証できる**
   ことの実証（大きな Aut への認証テンプレート）。

## 検証（computed・有限完全・決定的）

単一ファイル検証器 scripts/leak54_singleclass_verify.py
（stdlib のみ・決定的・約 31 秒・別 cwd 再実行で log byte-identical・
JSON は meta.elapsed_sec 以外 byte-identical）。**5 checks ALL PASS**:

| check | 内容 |
|---|---|
| dfs34_collect | (3,4) DFS 収集 2304 元・stab_e34 構成と集合一致・192 full・完備の重複なし |
| dfs54_collect | (5,4) DFS 収集 737280 元（重複なし）・全要素が basis を C に写す（⊆ Aut 直接確認）・単位元・逆元閉・36864 full |
| class54_direct | c の共役閉包 = 36864 full 全体（単一類の直接認証・類サイズ = \|G\|/N） |
| equal_char54 | (i) R 4608 が ⟨c⟩ 軌道で全被覆・(ii) im μ = U(20) 全射（EQUAL-CHAR ルート） |
| regression34 | (3,4) を同一パイプラインで: 2304/192・単一類・R 48 単一軌道・im μ = U(12)（K3259/K3260 回帰） |

## エピステミック状態

- (5,4) の Aut 全要素取得は有限完全（DFS 完備 = Aut・上記の健全性
  論拠 + 全要素 code 保持の直接走査）。単一類は**機械直接認証**
  （共役閉包と全 full の集合一致）で、K3259 の導出を置き換える。
- EQUAL-CHAR ルートは K3260 の全称定理の適用（(i)+(ii) の有限検査）。
- (5,4) の |Aut| = 737280 の上界自体は K3258 の DFS に依存
  （本キットは collected ⊆ Aut と |collected| = 737280 を確認し、
  下側から一致を再確認）。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
