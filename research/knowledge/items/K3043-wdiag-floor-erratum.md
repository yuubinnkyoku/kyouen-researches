---
id: K3043
title: "Wdiag 1.555e-15残差はrf floorだった [COMPUTED・erratum]: パート1 P1′の「rf floor以上の本物の閉形式残差（定理A値公式の高次項）」という解釈を訂正 — Wdiag/m比が最大偏差レコード（tscan-big t=64902・k=203896..203906）では2.179e-5と小さく rf floor = 2⁻⁶⁴/2.179e-5 = 2.488e-15 で観測1.555e-15は自分のfloor以下（dev/floor=0.625）。T1 bound試験 dev ≤ 2.3e-16+2⁻⁶⁴/ratio は604/604で超過0件・T2 sharp試験 max (dev−2.3e-16)·ratio = 2.887e-20 ≤ 2⁻⁶⁴ = 5.421e-20・T3 符号試験違反0件（残差担い12件 t=64902/t=31687 のオフセット (model−recorded)/2⁻⁶⁴ はちょうど+0.6250/+0.3750のfloor切り捨て）・T4 窓タイプ固定（4 coset窓値のbest-to-2nd-bestギャップ ≥ 1.364e-8 で誤タイプ勝者は残差の7桁上にずれる）すべてPASS。定理A値公式は出版float自身の量化floorまで604/604で確認（minTT/Lemma B と同status・範囲外40件も精密s*で再確認 max dev 1.732e-16）。1e-15レベルの高次窓構造は存在せずレジューム(a)は負の答えでクローズ。パート1の数値は不変・解釈のみ訂正"
kind: computation
status: computed
topics:
- k-ladder
- resonance-rays
- theorem-tt
- eps1
aliases: []
relations:
- type: verifies
  target: K3039
  note: 定理A値公式 Wdiag/m = 2 sin(φ) sin(π/4+2φμ) を60桁精密s*で全604レコード再検証し、残差が出版量子化器rf(a,b)=(a<<64)//b/2^64のfloor（相対誤差2⁻⁶⁴/(a/b)）で全件説明されることを確認。K3039の命題は不変・検証が強化された（0652z P1・0853zパート1 P1′の数値はそのまま）。
- type: related
  target: K3041
  note: パート1 P1′の解釈「Wdiag 2.177e-15 → 1.555e-15 は rf floor 以上の本物の閉形式残差」を訂正するerratum。数値は不変。パート1はfloor分析をminTTにのみ適用し、Wdiagの比（~2e-5）に対するfloor（~2.5e-15）を評価していなかった。
- type: related
  target: K3042
  note: K3042次候補「Wdiag 1.555e-15残差の正体」のクローズ（負の答え: 高次項は存在しない）。
artifacts:
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/notes/wdiag-floor-erratum.md
  role: note
  note: erratum本文（訂正対象の引用・機序・T1-T4検証・エピステミック状態・lesson）。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/scripts/wdiag_floor_check.py
  role: verifier
  note: 60桁固定小数点s*で全604レコードのWdiagモデル値を再計算しT1-T4を実行。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/outputs/wdiag-floor-check.txt
  role: certificate
  note: 604/604検証表・残差担い12件のfloor対比表。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/outputs/MANIFEST-sha256.txt
  role: manifest
  note: キット全ファイルsha256（パート1・2含む26ファイル）。
---

## 概要

0853zセッション パート3。パート1で出版したWdiag残差の解釈を訂正するerratum。
出版ノート（bprime-n2-analysis.md §4 P1′）は「1.555e-15残差は rf floor より上の
本物の閉形式残差（定理A値公式の高次項）」と記したが、これは誤りだった。
残差は出版float自身の rf 量化floorで、定理A値公式は minTT/Lemma B（パート1 P4）
と同じく出版値自身のfloorまで厳密に成立する。

## 内容

1. **誤りの機序**: パート1のP4 floor分析はminTTにのみ適用し、Wdiagは
   「floorより上」と文章で断定した（Wdiagの比に対するfloorの数値確認なし）。
   rf(a,b)=(a<<64)//b/2^64 の相対誤差は 2⁻⁶⁴/(a/b)。Wdiag/m の比は
   最大偏差レコード（tscan-big t=64902・6件・比2.179e-5）で小さく、
   floor = 2.488e-15 > 観測1.555e-15。
2. **[COMPUTED] 検証（wdiag_floor_check.py・604/604）**:
   T1 bound（超過0件）・T2 sharp（2.887e-20 ≤ 2⁻⁶⁴）・T3 符号（違反0件・
   残差担い12件のオフセットは2⁻⁶⁴単位でちょうど+0.6250/+0.3750）・
   T4 窓タイプ固定（coset間ギャップ ≥ 1.364e-8）すべてPASS。
3. **帰結**: 定理A値公式（K3039）は出版float自身の量化floorまで604/604で確認。
   1e-15レベルの高次窓構造は存在しない。レジューム(a)クローズ（負の答え）。
   パート1の数値（2.177e-15/1.555e-15）は測定値として不変。

## エピステミック状態

- 本項目は有限計算 [COMPUTED]（604レコード・60桁固定小数点）。全称主張なし。
- K3039/K3041/K3042の命題はすべて不変。訂正されるのはK3041内の
  残差「解釈」の文言のみ（数値は不変）。
- 11×11空盤UNKNOWN不変・verdicts不消費・adoption-pending scratch不変。

## 次の候補

- h側の対称定理（|h|最小値のレジーム構造・tp窓への影響）。
- σ=1/2近傍（s半整数）の境界構造。
- 不一致レイの t>10⁵ 延長（期待O(1)本）。
