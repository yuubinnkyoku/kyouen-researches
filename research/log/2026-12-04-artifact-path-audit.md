# K item artifact パス体系監査 — K1500..K1637 全 139 item

2026-12-04・高速レーン・Vibe (scheduled・PC 非到達環境)。

## 手法

1. `research/knowledge/items/` の K1500..K1637 全 139 item を対象に、frontmatter `artifacts:` からパスを抽出し、GitHub API の親ディレクトリ一覧と照合して実在確認。flow 形式 `{path: X, role: ...}` と block 形式 `- path: X` の両方に対応。行末 `-` + 次行継続の改行折りパスは結合ヒューリスティックで検出。
2. ディレクトリ一覧が 1000 件で打ち切られる場合 (`research/experiments/` 直下等) は CAPPED 扱いとし、該当パスはファイル直接取得で確認。末尾 `/` のパスはディレクトリ artifact として直接確認。
3. `artifacts:` を持たない item のうち `experiment:` (単数形) 参照を持つもの (K1595・K1620..K1629) も抽出して対象ディレクトリの実在を確認 (10/10 OK)。`experiment:` も `artifacts:` も持たない item 5 件 (K1501・K1508・K1509・K1510・K1554) はファイル参照なし。
4. 本監査は check.py 未実行環境での API による代替監査であり、check.py 相当の frontmatter 構文検証は含まない。

## 結果

一意パス約 717 件 + `experiment:` 参照 10 件を確認。OK 696・真正欠損 1・修正 4 item・監査コードの誤検出 (false positive) 解消 3 件。

### 修正 (本 commit で反映)

1. **K1506** (q11 closed-form verification): 9 artifact が存在しない `w44-q11-closed-form-verification-20261201/` を参照 → 正は `w45-q11-closed-form-verification-20261201/`。あわせて本文の `w44.js` 2 箇所 → `w45.js`、`outputs/sha256_w44.txt` → `sha256_w45.txt`。修正先 9 ファイルの実在を確認済み。
2. **K1525** (ordered pair stabilizer): frontmatter 内で 1 artifact のパスが改行で折られている (`w52-ordered-stabilizer-` + 改行 + `structure-20261202/outputs/w52_q13.txt`) → 1 行に結合。
3. **K1527** (e1 family stabilizer): 同上 (`w54-e1-family-stabilizer-20261` + 改行 + `202/README.md`) → 1 行に結合。
4. **K1585** (witness calculus): 7 箇所 (artifact 6 + 本文 1) で `w105-witness-calculus-f2table-20261203` → 正は `w105-witness-calculus-fm-f2table-20261203`。

### 報告のみ (修正せず)

5. **K1611** (n11 s5 cross row sharing AB): `research/experiments/n11-s5-cross-row-sharing-ab-20261203/MANIFEST-sha256.txt` がディレクトリ内のどこにも存在しない真正欠損 (root/inputs/outputs/scripts を全確認し manifest 系ファイルなし)。manifest の再生成は所有者の判断とし、監査ではパス修正のみを行わず報告にとどめる。

### 観察 (記録のみ)

- id 重複: `id: K1528` を持つ item が 2 つ (K1528-e2-family-master-classification.md と K1528-relaxation-closure-lp-and-polynomial-hierarchy.md)、`id: K1617` も 2 つ (K1617-f25-f26-f27-death-structure.md と K1617-f25-f26-f27-slack-depth.md)。relations からの参照影響が大きいため再採番は見送り、観察として記録するのみ。
- K1575 は前回監査時点で欠損だったが、現在の main では並走セッションにより既に修正済み (全 18 パス OK)。対応不要。
- w78/w79/w80 の `outputs/` ディレクトリ artifact 3 件は監査コードの末尾 `/` 処理バグによる誤検出だった (実在・非空を確認)。

## 教訓

- item の frontmatter は長いパスでも折り返さない (YAML の plain scalar は改行で別トークンになる)。
- 実験ディレクトリ名の週番号 (w44 と w45 等) は artifact 記入時に原本からコピーする。
