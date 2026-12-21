# e2-partner-spectrum-second-host-reexec-0530z-20261210 — K1954 partner掃引キットの第二ホスト完全再実行

s11長期レーン・2026-12-10 (0530z)。`e2-partner-spectrum-20261209`（K1954、quartet partner全数掃引 d₂≤5×10⁷・OO+OO型不存在定理・Pell(10)族完全性）を別ホストで入力から出力まで完全再実行したキット。

## 結果（要約）

- run1 == run2、sha256 **72014c6d0ddc065b823f9bd8bf820739c6d19fc1f2f4eed878f4b51ca3244497**、byte-identical。
- この値は原本 `MANIFEST-sha256.txt` の `output/partner_sweep_5e7_run1.log` / `_run2.log` ピンそのもの（直接一致・正規化なし）。**本キットは+LF則対象**: 原本repoの script・出力log は末尾LFを欠き、ピンは「repo bytes + 末尾LF」（=著者真バイト）で一致する。scriptは `fs.writeFileSync(OUT, lines.join('\n') + '\n')` で書き出すため、本ホストのrun出力は著者真バイトに直接一致する。本キットはLF込みで出版するため**原本ピンに直接ハッシュ一致するrepo正本**となる（e2-collision-census再実行キットと同じ扱い）。
- TOTAL_BAD = 0、S4 verified hits 17/17、exit 0 ×2、実行時間 ~68-69s/run（反復850,000,017回・決定論的・タイムスタンプなし）。
- 再現された主要数値は原本READMEの全主張と一致: ヒット17（順序対）= 既知8対（非順序）×両順序 + 族k=5、新種0（S6機械カウント1は既知の族k=5 neg(51965329,26995669)でbox外既知予測）、OO+OO掃引ヒット0・OO中心33個すべて (a₁−b₁)/8≡7 (mod 8)、neg(5,4)族 k=0..5 再発見（k=5 w=−118441497・span 128,900,318 はK1952/K1953 box外予測の独立検証）、revQ対称性 17/17。

## 入力（原本MANIFESTピンに直接一致）

- scripts/partner_sweep.js — sha256 db25325ec2ce49769a346400ca9e711a3819ce5aa133ec356788a7b544da63e7（LF復元版=ピンそのもの）
- scripts/branches_110.txt — sha256 e9935149076205fe3ac390981f2d36e322cb132bd823133522a23b19808dcbc6（K1947正本・他のe2キットと同一bytes）

## 手法とprovenance

- ゼロ転写fetch: GitHubコネクタで原本2入力を取得しsandboxに直接書き込み、sha256ピン照合（+LF則によりscriptはLF復元版でピン直接一致）+ git blob SHA-1 gate。branches_110.txtは本セッションで既に検証済みの同一バイト（e9935149…）を再利用。
- 実行は `node scripts/partner_sweep.js 50000000 "" output/runN.log`（BOUND=5×10⁷ は出版ログヘッダから復元）。scriptはOUTファイルに末尾LF付きで書き出し、同じ内容をstdoutにもエコーする。出版ログはOUTファイル（末尾LF付き=著者真バイト）。
- 事前タイミング計測: BOUND=10⁶ で ~1.3s（TOTAL_BAD=1・掃引不完備のため想定どおりexit 1・タイミング推定専用）→ 5×10⁷ で ~69sと直線外挿どおり。

## ファイル

- README.md — 本ファイル
- MANIFEST-sha256.txt — 本キット全ファイルのsha256（出版時点。fetch-back記録のfixupでrepin）
- session-log.md — S1-S5プロトコル実行記録
- scripts/partner_sweep.js, scripts/branches_110.txt — 入力（原本ピン一致・scriptはLF復元版）
- output/run1.log, output/run2.log — 2回実行（byte-identical、72014c6d…）

## 主張の位置づけ

- 本キットはK1954の**再現性確認**であり、新たな数学的主張は追加しない。OO+OO不存在定理・Q対称性・OE空系（全称）・17ヒット・新種0（d₂≤5×10⁷有限全数）の地位は不変。
- 11x11空盤はUNKNOWNのまま。verdicts不消費。WIN/LOSS裁定はchain ownerのみ。check.py/build.py未実行（repo checkoutなし）。
