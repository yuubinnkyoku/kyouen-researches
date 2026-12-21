---
id: K2370
title: "in-game定義域でのO(1) 2-tie枝刈り実効測定 IGPRUNE: prune(D,q1,q2)→verdict interface（midrow killer・blocker両符号・unit λ=0 witness）・EMPTY-CERT-UNIVERSAL補題（空帯は常にkillerまたはbinder pairのO(1)検証可能証明書を持つ）・K2367 B1/B2・K2368 part C全出版値の第三者完全再現・K2368 kit第三者再実行xcheck完全一致・uniform fill 220局面+構造化3族の測定: reject率92.3%(5% fill)→4.0%(95% fill)・pipeline/naive 0.062→1.565（交叉≈90% fill）・連続空領域では0.022（BBOX-EMPTY予測どおりほぼ完全）・0 false reject/avail。K2368 次課題 (b) 決着・K2367 次課題 (b) 決着"
---

# in-game定義域でのblocker枝刈り実効測定 (IGPRUNE)

K2368 次課題 (b)（in-game 定義域での blocker 枝刈りの実効測定）
と K2367 次課題 (b) の残りの決着。K2368 の O(1) 2-tie 枝刈り
（BBOX-EMPTY・UNIT-BAND）を coordinator 向けの固定 interface に
整理し、11×11 盤の部分集合定義域（部分埋め盤面をモデルした
合成局面）で実効を測定した。加えて K2367 B1/B2・K2368 part C の
全出版値を新規独立実装（整数 cross-mult 比較）で完全再現し、
出版済み K2368 kit を第三者再実行で xcheck した（FINDINGS 0）。

## 命題

1. **PRUNE-INTERFACE（設計・実装）**: prune(D, q1, q2) は
   REJECT_MIDROW（線分中間点 killer の D 所属・B = 0・
   A = (d²/g²)k(k−g) < 0・検査 ≤ g−1）、REJECT_BLOCKER
   （閉形式 bbox blocker 対 p± の D 所属と
   T₊ ≤ f(p₊) ≤ f(p₋) ≤ T₋・検査 ≤ 4）、AVAILABLE_UNIT
   （d² = 1・λ = 0 witness・検査 0）、UNRESOLVED（exact 帯計算へ
   fallback）のいずれかを O(1) 検査で返す。証明書は pruner
   非依存に検証可能: killer は p ∈ D・B = 0・A ≤ 0、
   blocker pair は p± ∈ D・B 符号相反・
   A(p₊)B(p₋) ≥ A(p₋)B(p₊)（整数 cross-mult・float 不使用）、
   unit は d² = 1（UNIT-BAND・点検査不要）。
2. **EMPTY-CERT-UNIVERSAL（補題・帯定義からの1行手証明）**:
   定義域 D 上のペアの帯が空 ⟺ killer が D に存在するか、
   両 B 側が非空かつ binder 対 p−, p₊ が f(p₊) ≤ f(p−) を
   満たす。よって **空帯の検証は常に O(1)**（検出のみ
   O(|D|) になり得る）。全測定局面の全空帯（539,169）で
   機械検証し反例 0。
3. **第三者再現（computed・完全一致）**: K2367 B1/B2 と
   K2368 part C の全出版値を新規実装で再現: nonempty 220・
   λ₀∈band 20・margin>0 5912・law 1364・t_none 110/110・
   det 表 4993/299/1968（λ₀ 0/10/10）・origin 表
   bind_low 2/bind_high 1・by_g 表・pruner census
   midrow 2768/blocker 4272（near2 2776+near4 1496）/unit 220・
   λ₀ ペア 20 件完全一致・unit 分割 110h+110v/180 内部+40 縁。
   盤面では pruner 11,960 検査 vs brute 863,940 点評価（72倍）。
4. **uniform fill 測定（computed・part C; 220 局面**
   **= 11 水準×20 seed、D = 空点）**: reject 率は 92.3%
   （occupied 6/121）から 4.0%（occupied 115/121）まで
   単調減少。pipeline/naive コスト比は 0.062 → 1.565 で
   **交叉は ≈90% fill**（そこでは |D| ≤ 12 で brute も安価）。
   unresolved の 90.4% は実際は空（missed prune・brute binder
   が O(1) 証明書を供給）。残留 non-unit 非空ペアは
   0.30%（5% fill）→ 64%（95% fill）。
5. **構造化3族測定（computed・part D、|D| = 97）**:
   rows（連続空領域）0.0221・checker 0.1887・cluster 0.4507。
   **枝刈り力は定義域幾何で決まる**: 連続空領域は bbox 閉に
   近く、BBOX-EMPTY の予測どおりほぼ完全に reject できる。
6. **全体（computed）**: 229 局面・568,836 ペア・51.6M brute
   評価。reject 74.7%・unresolved 22.2%（うち 90.4% は空）・
   **false reject/avail 0**・424,860 reject 証明書を O(1) 検証・
   539,169 空帯すべてに O(1) 証明書（EMPTY-CERT-UNIVERSAL）・
   2,339,388 witness 点検査全通過・pipeline/naive 19.6%（5.1倍）。
7. **K2368 kit 第三者 xcheck（computed・FINDINGS 0）**:
   出版スクリプトを byte-exact 取得（git blob SHA-1
   898ab070f004e34843f81e853425c70ae6e17c0d 一致・30491B）、
   2 回再実行で rc=0・stdout sha256 が出版 run log
   bbb938190f5a7c7a56f94dae51e12a160709946f3eddd42078a9cdc428755f78
   と一致・再生 binder-log.json sha256
   18471dbd6390f3987695ef53ba1bbbf60faaa3a5a0de1dc85a93f77305a3ad99
   と一致・stderr 空・BINDERCF_OK checks=884177 failures=0 両回。

## gradeと次課題

- grade: 命題2 は手証明補題（帯定義から直接・機械検証で
  補強）。命題1 は interface 設計（実装・全証明書機械検証）。
  命題3-6 は computed・完全列挙（合成局面族は開示済み:
  固定 seed 64-bit LCG（定数開示）と3つの決定的構造化順序）。
  命題7 は第三者再実行検証。float 不使用（int + Fraction）。
- エピステミック状態: 11×11 空盤は UNKNOWN（不変）。verdicts
  不消費。check.py/build.py 未実行（repo checkout なし・慣例
  開示）。パソコン到達不可（scheduled task 実行）のため
  実 df-pn 探索局面での測定は未実施——合成局面での測定は
  interface と証明書形式の実効検証であり、探索中の枝刈り率
  そのものではない。
- kit: research/experiments/n11-ingame-blocker-pruning-0238z-20261215/
  （MANIFEST-sha256 付き、scripts/ingame_blocker_pruning.py +
  output/igprune-log.json + run{1,2,3}.{log,err} +
  xcheck-k2368.json + xcheck-k2368-run{1,2}.{log,err} + README.md）。
  IGPRUNE_OK checks=1117735 failures=0、3回実行 byte-identical
  （log と JSON の sha256 一致・stderr 空）、~14-15s/run。
  開発中バグ1件を開示・出版前修正: empty_cert の T₊ ≤ T₋ 比較が
  逆（hi[0]*lo[1] <= lo[0]*hi[1] → 正しくは
  lo[0]*hi[1] <= hi[0]*lo[1]）。kit 自身の part B が検出。
  誤PASSなし。
- 番号注記: 本 kit は開発中 K2369 番号を仮定していたが、出版時点
  で並走 mirror lane が K2369（MIR-THIGH）を出版済みのため
  K2370 に変更した（docstring・README タイトルのみで、出力は
  変更後に 3 回再実行で byte-identical を確認）。
- 次課題:
  (a) level-2 枝刈り: missed prune 残渣（本 run の
      114,309 unresolved-empty ペア）に対し、線分近傍の
      一般化 blocker pair（任意 p± ∈ D で f(p₊) ≤ f(p₋)）を
      探す fallback の実装と定量化。
      【→ K2378 で決着】114,309/114,309（100%）を O(1) 証明書で
      閉鎖（95.8% は Thales 円盤内対・全例シェル4以内・
      false reject 0）・probe list 実装で pipeline 19.6%→6.67%
      （guarded K=16・naive 比）・定理 DISK-PAIR/BINDER-IN-DISK/
      L2-GUARANTEE は K2378 item 参照。
  (b) 実 df-pn 探索局面での測定（mount 必須）: 候補ペア
      stream・ノードごとの枝刈り率・s5 verdict cache との
      相互作用。
  (c) K2368 次課題 (a)(c) は不変（mirror 側 T₊ は K2369 で
      閉形式化済み・両側挟みと λ₀-MARGIN 一般条件は残り）。
