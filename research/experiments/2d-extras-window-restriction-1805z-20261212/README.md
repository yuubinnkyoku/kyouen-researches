# extras 証人族の窓制限監査 — 30面の新規下限更新（長期レーン 1805z・2026-12-12）

K2214 未解決③（extras 証人族 a=19..40 の窓制限監査）を実施した成果。
`2d-diagonal-extras-20261212` の extras 証人 22件（a=19..40・計 31..60点）
に対し、K2214 1735zレーンと同じスライディングウィンドウ制限
（dihedral 8 変換 × 全原点・2D累積和・窓を超える軸はタイトボックスでクランプ）
を初めて適用し、**baseline 完全性検証済み範囲（w=19..32, b=28..58）で
30面の新規下限更新**を発見・検証した。

## 主張（30件・すべて構成的証人）

cap(w,b) の下限更新（newLower > baseline・いずれも厳密改善）:

| face | baseline → newLower | 証人 |
| --- | --- | --- |
| (23,31) | 38 → 39 | extras31 窓制限 |
| (24,29) | 38 → 39 | extras29 窓制限 |
| (25,28) | 39 → 40 | extras29 窓制限 |
| (25,29) | 39 → 41 | extras29 窓制限 |
| (25,30) | 40 → 41 | extras29 窓制限 |
| (25,31) | 40 → 41 | extras29 窓制限 |
| (26,28) | 40 → 41 | extras28 窓制限 |
| (26,29) | 40 → 42 | extras29 窓制限 |
| (26,30) | 40 → 42 | extras29 窓制限 |
| (26,31) | 40 → 42 | extras29 窓制限 |
| (26,32) | 41 → 42 | extras29 窓制限 |
| (27,31) | 42 → 44 | extras31 窓制限 |
| (27,32) | 42 → 44 | extras31 窓制限 |
| (27,33) | 43 → 44 | extras31 窓制限 |
| (28,31) | 44 → 45 | extras31 窓制限 |
| (28,32) | 44 → 45 | extras31 窓制限 |
| (28,33) | 44 → 45 | extras31 窓制限 |
| (28,34) | 44 → 45 | extras31 窓制限 |
| (28,35) | 44 → 45 | extras31 窓制限 |
| (29,30) | 45 → 46 | extras30 窓制限 |
| (29,31) | 45 → 46 | extras30 窓制限 |
| (29,32) | 45 → 46 | extras30 窓制限 |
| (29,33) | 45 → 46 | extras30 窓制限 |
| (29,34) | 45 → 46 | extras30 窓制限 |
| (29,35) | 45 → 46 | extras30 窓制限 |
| (32,33) | 49 → 50 | extras33 窓制限 |
| (32,34) | 49 → 50 | extras33 窓制限 |
| (32,35) | 49 → 50 | extras33 窓制限 |
| (32,36) | 49 → 50 | extras33 窓制限 |
| (32,37) | 49 → 50 | extras33 窓制限 |

使用証人は extras28（T=40）・extras29（T=42）・extras30（T=45）・
extras31（T=47）・extras33（T=52）の5件。S₅₈（連鎖）の窓制限は
1735z出版でこの範囲の改善を出し切っているため、これらは
**S₅₈ の窓では到達できない新規下限**である。

## 検証（output/verify_wx.txt・output/wx_results.json）

- baseline は出版ソース全て（1520z 83面・1555z 44面・1645z 218面・
  1710z 28面・1735z 298面の face 表 + extras boxes a=19..40 +
  chain boxes a=29..58）からの独立再計算（K2214 X6 と同一の srcs 構成に
  1735z 298面を追加）。30面すべてで newLower > baseline を機械確認。
- 証人（output/witnesses/wx_*.json・30ファイル）は独立述語
  det[[x²+y²,x,y,1]] = 0（共円または共線・座標 ≤ 58 で float64 厳密）
  で検証: **30/30 WITNESS-OK**（盤面内・重複なし・禁止4点組ゼロ・
  T = 窓最大値・窓最大値 > baseline）。述語の健全性は既知の共円・
  共線4点で発火確認済み。
- 証人は出版 extras 証人の部分集合（窓制限）なので、上位証人の
  妥当性（出版キットの engine 検証済み）から自動的に妥当。
  独立述語による直接検証も PASS。
- 盤面 index 規約: idx = x·b + y（列優先・出版キットと同一）。

## 範囲外の観測（未主張・output/audit_out.json に記録）

- S₅₈ 窓の全範囲チェックで出版298面の外に832面・1520z frontier 証人で
  3502件の「baseline 超過」を観測したが、これらはすべて
  **baseline 完全性が未検証の範囲**（w≤18 は strip 法則等の出版値が
  srcs に含まれず baseline が過小評価される）のため主張しない。
  次回以降の baseline 完全化（K2202 strip 法則の値の組み込み）で
  再評価する。audit_out.json に全件記録済み。
- 11×11 空盤は UNKNOWN のまま。本成果は cap(w,b) 下限の更新であり
  11×11 の勝敗を変えない。verdicts 不消費・UNSAT なし。

## ファイル

- scripts/audit_extras_windows.js（監査本体・baseline 再計算 + S₅₈全範囲
  チェック + extras 22証人 + 1520z frontier 83証人の窓最大値全件計算）
- scripts/verify_wx.js（Tier A 30面の証人生成 + 独立述語検証）
- output/audit_out.json（全監査結果・Tier B 候補全件同梱）
- output/wx_results.json（30面の機械判定）
- output/verify_wx.txt（検証レポート・30 WITNESS-OK）
- output/witnesses/wx_*.json（30証人・idx = x·b + y）
- MANIFEST-sha256.txt（全ファイルの sha256 ピン）
- check.py/build.py 未実行（repo checkout なし・慣例開示）
