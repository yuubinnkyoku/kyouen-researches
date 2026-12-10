# e2-quartet-unitorbit-second-host-reexec-0510z-20261210 — K1953 quartet導出キットの第二ホスト完全再実行

s11長期レーン・2026-12-10 (0510z)。`e2-quartet-unitorbit-20261209`（K1953、定理A quartet構造定理・補題L1/L2・定理C単位軌道無限族・プルバックquartet・K1952独立第二実装クロスチェック）を別ホストで入力から出力まで完全再実行したキット。

## 結果（要約）

- run1 == run2 == 出版ログ、sha256 **52144600a6a133dba4b801168af1a494f71de1bda5a522324c637e7fe45fed29**、byte-identical（正規化なし）。
- この値は原本 `MANIFEST-sha256.txt` の `output/quartet_derive.log` ピンそのもの（直接一致）。**本キットは+LF則不適用**: 原本repoの script・出力log は末尾LF込みでピンに直接一致する（e2-quartet-masterキットと同じ扱い）。
- SUMMARY: OK=1003 BAD=0、TOTAL_BAD=0、exit 0 ×2、即時実行（決定論的・外部依存なし）。
- 再現された主要数値は原本READMEの全主張と一致: S0 provenance FNV-1a64=aec548e3ef2e41a9・110分岐（49 neg）、S3の49 neg分岐1176ペアQ走査は**ちょうど7組**（K1952 S6の独立第二実装と一致）、Pell(10)族 k=0..6（k=5 span 128900318・k=6 span 4894817618はK1952出版予測と厳密一致）、S4c mod 9軌道証明（Q1周期2・Q2周期1）、S5プルバック neg(548,325)×neg(221425,141121) が w=8953896 pos-pos衝突を説明、S6b min行=quartet点は**20/110**（Q1:4・Q2:4・退化:2・族:8・プルバックpos:2）。

## 入力（原本MANIFESTピンに直接一致）

- scripts/quartet_derive.js — sha256 05009c6bb63eac1387b650731f864af3ee94bc00ebb001781f5fd60e469b2550
- scripts/branches_110.txt — sha256 e9935149076205fe3ac390981f2d36e322cb132bd823133522a23b19808dcbc6（K1947正本・他のe2キットと同一bytes）

## 手法とprovenance

- ゼロ転写fetch: GitHubコネクタで原本2入力を取得しsandboxに直接書き込み、sha256ピン照合 + git blob SHA-1 gate（`sha1("blob <size>\x00" + bytes)`）の二重検証。branches_110.txtは本セッションで既に検証済みの同一バイト（e9935149…）を再利用。
- 実行は `node scripts/quartet_derive.js > output/runN.log`（stdoutのみ・stderr分離）。出版ログにnode起動警告行は含まれない（stderrはrunN.stderrに別々に捕捉・ログ本体に影響なし）。
- 出力は決定論的（タイムスタンプなし・BigIntのみ）で、2回実行はbyte-identical。

## ファイル

- README.md — 本ファイル
- MANIFEST-sha256.txt — 本キット全ファイルのsha256（出版時点。fetch-back記録のfixupでrepin）
- session-log.md — S1-S5プロトコル実行記録
- scripts/quartet_derive.js, scripts/branches_110.txt — 入力（原本ピン一致）
- output/run1.log, output/run2.log — 2回実行（byte-identical、52144600…）

## 主張の位置づけ

- 本キットはK1953の**再現性確認**であり、新たな数学的主張は追加しない。定理A/B/C・補題L1/L2（紙証明+機械検証）・有限計算結果の地位は不変。
- 11x11空盤はUNKNOWNのまま。verdicts不消費。WIN/LOSS裁定はchain ownerのみ。check.py/build.py未実行（repo checkoutなし）。
