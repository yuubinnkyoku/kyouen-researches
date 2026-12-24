# 高速レーン 1605z (2026-12-24): HALF-NEG の反駁と ξ=1 分岐の閉包

1550z セッション（K3197）の残課題1「HALF-NEG の証明（χ(c*/2) = −1、
k の構造決定）」に直接攻撃した記録。まず前セッションの fetch-back
検証（K3197 コミット 0a8c7342、全23ファイル）を完了した後、本戦に移行。

## ステップ 1: 等価変形の発見

c* の定義（c* = m2·g2^{−d}、m2 = τ²·tau_K²）から tau_K² = g2^{q+1} =: η
に注目すると c* = η^{k+1}（k = (dlog_{g2}(τ²)−d)/(q+1)）と書け、η が
GF(q)* の生成元で χ(η) = −1 なので χ(c*/2) = (−1)^{k+1}χ(2)。よって
**HALF-NEG ⟺ (−1)^k = χ(2)** と変形でき、k は O(q²) の軽量計算で
素数ごとに確定できることに気づいた（K-STRUCT）。

## ステップ 2: 軽量正確複製と反駁

GF(q⁴) の対数表（O(q⁴)）も幾何も不要な複製（halfneg_light.py）で
k を計算すると、q ≤ 23 は全て成立（出版済み模型と完全一致で複製の
正確性を確認）したものの、**q=29 で k = 22 偶・χ(2) = −1 で破綻**。
q ≤ 250 を走査すると 18/50 が失敗。HALF-NEG は全称主張として反駁。
q ≤ 23 の 7 連続成功は偶然（1/128）だった。

## ステップ 3: フル幾何による決定的確認

軽量複製だけでは不安なので、フル模型（1445z/1550z と同一コード経路、
GF4._pow を検証済み対数表版に class patch）で q=29, 31, 37 を実行:
- 証明済みセット（R1 COMP-RANK・P1・M1・XICF・B2・UC・DODD）は全 0 失敗
  （検証範囲が q ≤ 37 に拡大）。
- G1（HALF-NEG 分岐）は q=29 で 4/4・q=31 で 14/14 失敗、q=37 で 0/14。
- CC（K3196 COMP-CF）は 56/210・210/240 失敗、**全て ξ=1 対エントリ**。
- CCFIX（(−χ(c*/2))^{ξ(P)} 因子つき）は 3 素数で 0 失敗。
- U-CF は 3 素数で 0 失敗（符号適応的に生存）。
- TC（K3196 TAN-CF）も q=29 で 4/15・q=31 で 14/16 失敗。probe で
  失敗行が ξ(P)=1 の接線対のみと特定、同一因子で修復（TCFIX 0 失敗）。
- 軽量複製との直接一致（lw_match）も 3 素数で True。

## ステップ 4: XI1-IDENT の証明

反駁で終わらせず、ξ=1 分岐を定数明示形で証明: PAIR-EQ + XIMATCH +
C_q（CPP-SEC）の合成で **ξ=1 対で g(P) = −χ(c*/2)·X(P)**（χ(c*/2) の
値に依らず成立）。これと COMP-RANK を合わせると sec 列の普遍形
S = (−1)^{[crossed]}·(−χ(c*/2))^{ξ(P)}·g(P) が得られ（ξ=1 因子 proved、
ξ=0 因子 ⟺ U-CF）、K3196 COMP-CF は χ(c*/2) = −1 のときかつそのとき
に限り成立することが確定した。

## 出版

- キット: research/experiments/oddq-halfneg-1605z-20261224/
  （15ファイル: 軽量複製・走査・フル検証器・TC プローブ + vendored
  5件（1550z キットと sha256 一致）+ outputs 2件 + notes + MANIFEST×2）
- K3200（新規）: HALF-NEG-REFUTED / K-STRUCT / XI1-IDENT /
  COMP-CF-UNIV / TCFIX
- K3197（更新）: HALF-NEG 反駁の記録・残負担の更新
- K3196（更新）: COMP-CF・TAN-CF の成立条件の確定
- claim: research/claims/2026-12-24-1605z-oddq-halfneg.md

## 残課題（次回）

1. **U-CF の証明**（sec 列の唯一の pair-level スカラー。q=5..37 で
   computed。接線機構と χ(c*/2)-チャート機構を共有する可能性大）。
2. **TCFIX の証明**（接線列。TC 失敗が ξ=1 接線対に限定される機構）。
3. **RHO-TRANSFER 本体の書き下ろし**（原料 proved）。
4. χ(c*/2) が必要な場面では K-STRUCT により O(q²) で計算（q ≤ 250 表
   を outputs/halfneg_scan.json に同梱済み）。
5. 並走への注意: 同日 1550z ラベルの並走が K3198（q=71 抽出）・
   K3199（SECTOR-ZEROSUM）を取得済み。本項目は K3200。

## エラータ（push 時のエンコーディング事故、同日修復済み）

- 初回 push（7e5ddc30）は payload を base64→atob 復元で組み立てた
  結果、非 ASCII を含む 9 ファイル（K3200・K3196・K3197・claims・log・
  kit の README/notes/oddq_norm_model.py/verify_halfneg.py）が
  UTF-8 二重エンコードで mojibake 化した（ASCII 11 ファイルは無被害、
  blob SHA 一致）。fetch-back 検証が即座に検出し、cat 読み出し
  （UTF-8 文字列）+ 末尾改行補正による差し替え push で全 20 ファイル
  blob SHA 一致を確認して修復。
- 教訓: 日本語を含むファイルの push は base64/atob 経由で組み立てて
  はならない（latin1 文字列を connector が UTF-8 再エンコードする）。
  bash の cat で UTF-8 文字列として読み、末尾改行は cat が落とすので
  手動補正する。push 後の blob SHA 照合は必須。
