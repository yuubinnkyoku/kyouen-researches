# 2026-12-15 s0 fast-lane: diag-ach-parity-1703z (K2406)

## 概要

K2400次課題(b)「diagonal族m-parity 3分類の一般m定理化」に着手し、
fiber/phase構造による積分解を確立してK2405 Theorem Bの第2証明・
A3*≅BCC同定・rho²(BCC)=5/16・L_2≅D4/√2 を得た。**並走レーンとの
競合を2件反映前に検出**（同一課題がK2405 LAT4-DIAG-ALLMとして
17:02に先に決着・K2404番号がTSMI-MENUレーンに17:13に取得され
たためK2406へ再採番）し、重複部分を削除した補完item
（K2406 DIAG-ACH-PARITY）として出版した。

## 経緯と競合の処理

1. 前回セッション（compaction前）でK2400次課題(b)を同定し、
   diag_ach_parity.js kit（census+構造検証S-*）を完成・3回
   byte-identical・checks=170212 failures=0 まで済んでいた。
   K2404番号は当時FREE（K2404/K2405のitem 404・HEAD caf78f5b）。後にK2404はTSMI-MENUレーンに取得され再採番。
2. 今回、push直前の再取得で **HEAD が fba7579c に進み、コミット
   「K2405 LAT4-DIAG-ALLM 決着: K2400次課題(b)決着——対角cyclic族
   Z4d_m を guard 上限の26値…」を発見**。同一課題・同一族が
   17:02（kitタイムスタンプ1703zの1分前）に出版されていた。
3. K2405 item本文を全文読み、差分を精査:
   - 重複: 4|m定理 ach={2,3,4,6,8}（K2405 Theorem B・relevant set
     経由の手証明）、census拡張（K2405は26値・本kit 22値で上回る）、
     rho2閉形式、m=2例外値、guard境界解析（本kitのm=19,21,23 skipの
     原因特定まで彼らが済ませていた）。
   - 残る新規: fiber/phase構造（K2405に存在しない分解）・
     A3*≅BCC同定・ach(A3*)={2,3,4}の独立導出（S-UNIQ）・
     Theorem Bの積構造による第2証明（f・胞・relevant・rho2の
     signatureが全て積から導出される「なぜ」）・
     L_2≅D4/√2≅D4*の明示等長・rho²(BCC)=5/16の証明。
4. 方針決定: census拡張を主張から外し、K2405の22共有点での
   独立再現検証（rho2閉形式4本の第3計算経路を含む）として位置付け、
   構造定理中心の補完itemとして出版。 Relations に
   alternative_proof_of/verifies K2405 を明記。

## 数学的成果（K2406 item本文参照）

- 補題1: mL_m = C'_{4,m}（S-CRAIG）。
- 補題2: L_m → A3* fiber分解、fiber = o(λ)+(2/m)Z。
- 補題3: phase崩壊。4|m → L_m = A3* ⊕ (2/m)Z·u 直交直和。
  m≡2(4) → 2相（b-座標で積格子のdouble-stack）。奇数 → 4相。
  phase数1/2/4がK2405の3分類signatureと正確に対応。
- 補題4: A3* ≅ BCC（b-basis正規直交・window集合恒等式・S-BCC）。
- 定理: 4|m ⟹ ach={2,3,4,6,8}（PRODUCT-ACH×ach(BCC)）。
  K2405 Theorem Bの第2証明。f=(48,96,64,16)=切頭八面体×区間・
  胞48=BCC四面体24のprism・relevant 16=14+2 も積から導出。
- 系1: L_2 ≅ D4/√2 ≅ D4*（β基底の明示等長・S-D4ROOT）。
  K2405の「D4*型」signatureの同定。
- 系2: rho²(A3*) = rho²(BCC) = 5/16（直交積の加法+K2405 Th.B）。
- 系3: ach(A3*)={2,3,4} の3方向一致（K2386直接・同型・S-UNIQ
  独立導出: A∪2A={2,3,4,6,8} の解は32768列挙で一意）。

## 失敗・教訓

- **並走競合の検出が功を奏した（2件）**:
  (1) push前の最新main再取得でK2405（同一課題の先決着・17:02）を
  発見。反映済みなら二重出版になっていた。kit完成→pushの間に
  並走レーンが同じ課題を決着させる可能性は実際に起きる
  （今回は1分差）。教訓: kit完成後は速やかにpushし、push前に
  必ずコミットログの直近数件のタイトルだけでも掃見する。
  (2) 第1回push試行の直前チェックで「K2404 TSMI-MENU」コミット
  （17:12/17:13）を検出してABORT。K2406へ再採番した。
  **注意: GitHub code search（"id: K2404"→total 0）は17:13の
  コミットをインデックスしておらず、番号確認にはコミットログの
  メッセージ掃見が最も速く効く。** search_codeだけで番号の空きを
  判断してはいけない。
- m=19,21,23 SKIPPED: 全積2^52ガード（奇数mは頂点分母がm^8
  オーダー）。K2405のguard境界解析（onset R2d は基底非依存に
  odd≤17）が原因を特定済みだったため、本kitのskip説明はそれを
  引用する形に修正。
- 開発中のバグ修正（前セッション）: S-BCCのparity検証は mod 4
  ではなく mod 2 でなければならない。sD4Root の Gram ターゲットは
  明示整数行列 [[2,0,0,1],[0,2,0,1],[0,0,2,1],[1,1,1,2]] が必要。
- census機械部品の境界: census() は superlat_census.js の
  1025行目で閉じる（1024ではない）。

## kit検証状況

- 3回実行 byte-identical（stdout sha256 175c6709…・stderr空・
  JSON sha256 11541307…・27441 bytes）。
- DIAGPARITY_OK checks=170212 failures=0。OPEN13 none。
- K2405のrho2閉形式4本を22点で分数厳密一致（第3計算経路）。
  例: m=7 769/2401・m=13 8989/28561・m=22 9181/29282・m=28 123/392。
- check.py/build.py 未実行（repo checkoutなし・fast-lane慣例・開示）。

## 次回への引き継ぎ

- K2406次課題(a)-(d): m≡2(4)クラスの定理化（double-stack干渉解析・
  5のwitness構造）、奇数mクラス（4相の層別on-set解析）、
  K2405次課題(b)（odd/≡2(4)のrho2頂点構造）へのfiber/phase適用、
  D4d族への同型手法。
- 4|m iso-vertexパターン（2x_i = c+(m/2)j_i）は積構造で説明可能:
  頂点 = BCC Voronoi頂点24個（norm²=5/16）×u方向±1/(2m)。
  K2405次課題(b)の4|m側は実質決着可能な見込み。
- 並走注意: K2405が17:02出版・K2404はTSMI-MENUが17:13取得。K2407以降の番号取得状況は
  push直前に要確認。
