# w140 — CFG13 欠落 conflict の初発火 13 行を全部測定: 12 行は修正で完全クリーン・f=96 (k=193) は修正後も refined form に 4 違反が残存（必要だが不十分・初の部分反例）

## 位置づけ

K1635（w137）は CFG 全 78 エントリ監査で、公表 w132.js CFG の conflicts 欠落を
13 件（f→p=2f+1: 63→127, 65→131, 69→139, 74→149, 75→151, 78→157, 81→163,
83→167, 86→173, 89→179, 90→181, 95→191, 96→193）に体系化した。ただし直接実証は
1 実例（f=90, k=181, w137）のみだった。本実験は残り 12 件を含む全 13 件の
**初発火行 k=p** を、公表ハーネス（unpatched）と修正ハーネス（conflicts に p を
追加した patched）の両方で直接測定し、K1635 修正則の必要十分性を検定した。

- patched ハーネスは w140patch.js が機械生成（各エントリで
  completeConflicts(f) == 公表+[p] を self-check した patch report 同梱）。
  f=90 の生成物は公表 w137-d90-patched.js と byte-identical
  （本セッションで FNV-1a 4e813aaa・len 67,839 の一致を再検証）。
- 実行: `node <harness> dF p p`（単一行・決定性・全 26 出力同梱）。

## 結果 1: 修正は 13/13 で必要（unpatched は全行で過少帰属）

全 13 行で unpatched（公表 CFG）は refined pattern form と witness の両方で
違反を出し、違反 witness はすべて欠落素数 p を含む:

| f | p=k | unpatched form違反 | witness違反 | pを含むwitness数 | patched collisions p:N |
|---|---|---|---|---|---|
| 63 | 127 | 48 | 72 | 72 | 127:72 |
| 65 | 131 | 48 | 48 | 48 | 131:48 |
| 69 | 139 | 24 | 24 | 24 | 139:24 |
| 74 | 149 | 12 | 60 | 60 | 149:60 |
| 75 | 151 | 24 | 36 | 36 | 151:36 |
| 78 | 157 | 16 | 80 | 80 | 157:80 |
| 81 | 163 | 24 | 60 | 60 | 163:60 |
| 83 | 167 | 48 | 48 | 48 | 167:48 |
| 86 | 173 | 16 | 60 | 60 | 173:60 |
| 89 | 179 | 24 | 24 | 24 | 179:24 |
| 90 | 181 | 8 | 60 | 60 | 181:60 |
| 95 | 191 | 96 | 96 | 96 | 191:96 |
| 96 | 193 | 10 | 52 | 52 | 193:52 |

w137 の単一実例（f=90: form 8・witness 60）も含め、欠落 C_p は各行で
「form 違反 + witness 違反（witness に p）」の同一署名で現れる。

## 結果 2: 12/13 は修正で完全クリーン

f=63,65,69,74,75,78,81,83,86,89,90,95 の 12 行では、patched は全検査で違反ゼロ:

- refined pattern form / witnesses / D_F predicate / W_F / blocking rules /
  construction / monotonicity / killer-structure すべて 0 違反。
- collisions が C_p 死を p:N で正しく帰属（N = unpatched witness 違反数に一致）。
- **truth 不変**: realized patterns と dead_f は unpatched/patched で全行同一
  （conflict 集合は帰属を変えるだけで brute-force 真値を変えない・13/13 で確認）。

## 結果 3 (新発見): f=96, k=193 は修正後も不十分 — 2-adic 円筒の残存機構

f=96 では patched で witness は完全クリーン（193:52 collisions・許容集合拡張）・
D96 predicate は 156/156 OK だが、**refined pattern form に 4 違反が残存**し
**6 件の KILLER-STRUCT-FAIL** が発生する:

- 残存 4 違反パターン: `111111111010010`, `111111111010002`, `111111111011002`,
  `111111111011010`（いずれも truth=true だが flag・tw2・全 block 項・tw193c
  すべて false）。
- 構造失敗 6 件（上記 4 + `111111111010000`, `111111111011000`）はすべて
  **m=64=2^6, sigma=1**（d=2^5=32 円筒・k=193 ≡ 1 mod 2^6）。
  ソースは 2-slack（s2）だが現在の tw2 窓条件では tw2=false のまま。
- つまり **K1635 の完全 conflict 集合は必要だが、f=96 の refined form には
  不十分**: C_193 初発火と同時に d=2^v2(f) 円筒（k ≡ 1 mod 2^(v2(f)+1) 行）の
  残存 killer 機構が発火する。w137 の f=90（v2=1, k=181 ≡ 1 mod 4）では
  同署名の残存は出なかった（クリーン）ので、v2(f)=5 特有と疑われる。

### 反証可能な予測（次実験）

- (a) f=224 = 2^5·7（2f+1=449 素数）の k=449 で同種の m=64, sigma=1 残存クラス
  が現れる。
- (b) f=96 の k=386 = 2·193（C_193 第2発火）でも同クラスが再発火する。
- (c) f=288 = 2^5·3^2（2f+1=577 素数）の k=577 も m=64 クラスを継承する。
- (d) v2(f) ≤ 4 の CFG13 エントリ（実測 12 件はすべて v2(f) ≤ 1）では
  残存クラスが出ない（今回の f=63..95 のクリーン結果がすでに部分的裏付け）。

## 実行内容

- 生成: `node w140patch.js`（w132-repaired.js blob 0b6f04a3 を基に 13 個の
  patched ハーネスを生成・patch report `outputs/w140-patch-report.json`）。
- 実行: `node runw140.js`（13×2 行・計 783 秒）。
- 集計: `node w140check.js` → `outputs/w140-check.txt`
  （PASS-CLEAN / PASS-PARTIAL / FAIL の判定基準はスクリプト冒頭に明記）。
- patched ハーネス 13 本（各 68KB）は w140patch.js で再生可能なため同梱しない
  （生成コマンド: `node w140patch.js`・f=90 のみ公表 w137-d90-patched.js と同一）。

## エピステミック状態

- 測定は単一行 k=p の有限完全列挙（d-mode ハーネス・決定性）。13 初発火行に
  おける K1635 修正則の必要条件は全称（13/13）・十分条件は 12/13 で機械検証済み。
- f=96 残存機構の一般則（v2 依存・頻度）は予測段階であり、(a)〜(d) の測定で
  検証されるまで全称主張しない。
- 11×11 空盤・19 roots・二石 root・第三手・全 closure class は全時点 UNKNOWN・
  verdict 不消費・WIN 行の裁定は chain owner 待ち。
- check.py/build.py は sandbox に repo 全体がなく未実行（慣例的開示）。
