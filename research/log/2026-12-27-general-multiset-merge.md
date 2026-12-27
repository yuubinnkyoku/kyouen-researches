# 2026-12-27 0445z 高速レーン: 一般マルチセットmerge予想 (K3510)

## 選定

0345zセッションがK3509残余閉形式を型機械でPROVED昇格し、次課題として
「一般X (混合トークン|X|>=3) の残余閉形式」を残した。本セッションはこれに着手した。
K1312 (T-CSUM: k>=z+n-1でH=S mod 2・proved) により任意Xのtailは既知であり、
残るのは merge領域 z>=sum(X)+1 の値が単一トークン v(sum,z,R) に崩壊するか
(2トークンx<=z-y-1→single_token(x+y) (K3502) と全1族z>=k+1 (K3509) の一般化)、
およびその前段 z<=s 行の構造である。

## 成果

### 1. MERGE-GENERAL (予想・有限範囲proved)

すべてのマルチセットX (|X|>=2・s=sum(X)) で z>=s+1 ⟹ H(R;X;z)=v(s,z,R)。
値が分解に依存しないsum不変性を含む。|X|=1・2トークン・全1族は既provedの特殊例。
鋭さ: z=s行は(1,1)を除き全Xでdiverge (1577/1578) で、閾値はちょうどs+1。

### 2. 全称還元: pre-merge行の明示的制約 (手証明)

- **Theorem A**: pre-merge行 h(t)=H(t;X;s) の弱い明示的制約
  (s偶数: 偶数t∈[0,s-2]でh=0・全tでh≠1。s奇数: O1-O4 (report.mdに明示)) +
  sum s-1 のmerge ⟹ merge行 z=s+1。範囲は有限 (t<=2s+n-2、超過はT-CSUM自動充足)。
- **Lemma T**: merge行 z0 (全R・z0>=s+1) + sum s-1 merge ⟹ merge行 z0+1 (全R)。
- **Scope Theorem**: s<=18全マルチセット + (1^a,x) a<=14 x<=12 + (2^n) n<=12 +
  2トークン s<=24 で全 z>=s+1・全R に成立 (行 z=s+1..s+3 各X完全機械検証 +
  Theorem A/Lemma T + s強帰納・K0832基底)。

### 3. pre-merge行の構造二分法 (予想・有限範囲各X完全検証)

- **PM-EXACT-IF-1**: 1∈X ⟹ h=PM(s,·) ちょうど。
- **far-2二分法**: 1∉X ⟹ h=PM+遠方の2 (R=M+2k・値2) のみ逸脱。
  far-2個数規則は未解決 (2トークンではK3502公刊bodyに個数が含まれる:
  y=2でx mod 2個・y=3で1個・y=4で1+(x mod 2)個・y=5,6で2個・y=7で3個・
  (9,8),(9,9)で4個。抽出は次回課題)。
- 全称還元: PM-EXACT-IF-1 + far-2形式全称 ⟹ 制約成立 ⟹ MERGE-GENERAL全称。
  残るギャップは正確にpre-merge行 z=s の構造。

## 検証 (verify.js・ALL-PASS)

- D0: エンジン交差 (vs v 148,830点・vs K3509 CF 99,220点・H vs Hraw混合 10,013点) bad 0。
- D1: merge行 z=s+1..s+3 を s<=18 全分割1578族で各X完全検証 177,699点 bad 0。
- D1b: z=s+4..s+6 (s<=12) 22,113点 bad 0。
- D2: PM-EXACT has-1分割1211族 43,933点 bad 0。
- D3: far-2形式 1-free 367族 12,144点・census 231族をaudit.jsonに収録。
- D4: 鋭さ 1577/1578 diverge。
- D5: 制約 (E1/E2/O1-O4) 63,095点 bad 0。
- D6: 追加族 42,812点 bad 0。
- D7: 手証明の子値前提の直接列挙 98,686点 bad 0。
- 合計 719,545点 bad 0。TAMPER 4種全検知 (275/2422/89/730違反)・fail-closed。
- 決定性: audit.json 2回実行でbyte-identical
  (sha256 fe699c3bfd97b2e3a011ef5d6d937d50bea2e774d9ad9da662a9dfab4a686000)。
- engine.js/vtoken.js/cf.js はGitHubから取得し git blob SHA 照合
  (engine 563e361f...・cf 1e15a6bd...・全1族キットとbyte一致)。

## 出版

- 実験: research/experiments/vertical-fiber-general-merge-20261227/
  (verify.js, report.md, engine.js, vtoken.js, cf.js, MANIFEST-sha256, output/audit.json)
- 知識: research/knowledge/items/K3510-general-multiset-merge.md
  (status: conjectured。proved成分はScope Theoremとして本文に明記)
- 1コミットでmainへ直接反映 (branch/PRなし・repo方針どおり)。

## 教訓・備考

- s偶数の場合分けの「全tでh≠1」は最初の見落としで、D5の制約検証がこれを発見した
  (検証器を書いた後に制約を正確に書き直す流れが有効)。
- 決定的検証 (Math.random排除・辞書順) によりaudit.jsonのbyte再現性を確保。
- 標準11×11の空盤UNKNOWN不変・verdicts不消費 (adoption-pending)。
- check.py/build.py 未実行 (慣例開示)。
- 実行環境はスケジュール実行でユーザーPCに到達不可 (KnowledgeのKNOWLEDGE.mdは
  file_system経由で更新済み)。

## 次の一手

1. far-2個数規則のK3502公刊bodyからの抽出 (cand25.js/cand26.js・Y固定実装)。
2. (1^a,x) 混合族の行 z<s 構造 (PM-EXACTが崩れる境目の一般則)。
3. pre-merge行 z=s の全称証明 (PM-EXACT-IF-1 + far-2形式の証明が本線)。
4. K1311 (T-DB境界行) との接続 (pre-merge行 R=2s+n-2点)。
