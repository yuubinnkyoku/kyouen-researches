# W(3,9) = GF(9) pencil族の軌道別目標 n_i（高速レーン w40）

K1499（w39 kit）の次課題「GF(9) 全目標表」を実施した。K1490 pencil族（root r、平面 Π_r、
k≤q−1 本の除去直線 T_i、B=(Π_r\∪T_i\{r})∪∪T_i^⊥）について、q=9（GF(9), x²+1 over F_3,
多項式基底）で全インスタンス 37,638,000 件を列挙・blocking 全件検証（bad=0）し、
0含有 distinct 族集合 X=1,977,669 の G0 ペア軌道別目標 n_i を確定した。

## 結果サマリ（q=9 新規行）

| q | 体 | インスタンス | 0含有 X | 軌道数 | 空軌道 | 恒等式 EXACT |
|---|---|---|---|---|---|---|
| 9 | GF(9) | 37,638,000 | 1,977,669 | 13 | (1,10),(1,91) のみ | 7,570,516,932 = 1,977,669·C(88,2) |

- 空軌道 (1,10),(1,91) は idx_e1=10・idx_e0=91（w39gf.js 正規化ラベリング）より
  **ちょうど定理の2ペア {e2,e1}・{e2,e0}**（K1499 空軌道定理）。
  → 「q≥4 では空軌道は定理の2つちょうど」が q=4,5,7,8 に加え **q=9 でも成立**。
- n_i 表: (1,2):43029, (1,10):0, (1,91):0, (1,172):11826, (10,11):78507, (10,13):78507,
  (10,14):78507, (10,15):78507, (10,19):11826, (10,20):26970, (10,22):26970,
  (10,23):26970, (10,24):26970。
- 付随: 小qの追加空軌道の正体を特定（q=3 の追加空軌道は {e2, e2+e3}、
  q=2 の非空軌道は (3,6) = {e1, e1+e2+e3}）。outputs/smallq_orbit_identity.txt。

## 手法・検証

- 族列挙・blocking検証・盤構成・軌道BFSは w39 kit の `w39gf.js` をそのまま使用
  （R0/R1 分割で 820 root を 7 チャンク、チャンクごとに 45,900 インスタンス/root
  = (q²+q)(2^q−2) = 90·510 と一致）。盤 board_q9.txt (NP=820, NL=820,
  sha256 e1666b29…) は初回構成と sandbox リセット後の再構成で byte 一致。
- n_i 計数は**メモリ節約ストリーミング実装 targets_stream.js**（1行ずつ読み、
  13 代表ペアの bit test を数える。元 targets.js は 1.98M 集合を全ロードし
  3GB 環境で OOM/kill されるため新規実装）。
- **独立チャネル検証**: targets_stream.js + w40_constcheck_stream.js を q=7 に適用し、
  出版済み値（X=175,175、n_i 全11値、恒等式、軌道 reps/sizes、constcheck 66件）と
  **完全一致**（outputs/targets_check_q7.txt・constcheck_check_q7.txt）。
  q=7 の族列挙も自ホストで再実行（2,822,400 インスタンス・blocking bad=0・
  sort-u 後 X 一致）。
- 軌道内 n 恒常性（q=9）: ストリーミング版で 89 ペア一括計数・78 検査 0 不一致 ALL_CONST
  （outputs/constcheck_w40_q9.txt）。
- 恒等式 Σ|O_i|·n_i = X·C(K−1,2) が EXACT（K=89, C(88,2)=3,828、
  1,977,669·3,828=7,570,516,932）。
- セルフチェック: keys0_unique 全行が長さ Wn·8・サイズ K=89・bit0 含有（badLen=badSize=bad0=0）。

## 再現手順（Node.js ≥ 18、依存なし、メモリ ~3GB 環境を想定）

```sh
# w39 kit の w39gf.js を同一ディレクトリに置くこと。
node w39gf.js 9 board board_q9.txt                       # 盤 (sha256 e1666b29…)
node w39gf.js 9 orbits > orbits_w40_q9.txt               # 13 pair-orbits
mkdir -p fam9 && rm -f fam9/keys0.txt
for r in "0 120" "120 240" "240 360" "360 480" "480 600" "600 720" "720 820"; do
  set -- $r; R0=$1 R1=$2 SKIPALL=1 node w39gf.js 9 family fam9
done
sort -u fam9/keys0.txt > keys0_unique_q9.txt            # 1,977,669 行 (sha256 04631788…)
node targets_stream.js 9 keys0_unique_q9.txt orbits_w40_q9.txt
node w40_constcheck_stream.js 9 streamconst keys0_unique_q9.txt orbits_w40_q9.txt
```

注意: 単一プロセスで 820 root 一括は約 16 分かかるが問題なく動く。R0/R1 分割は
Bash セッションの 120s/300s 制限対策。w40_constcheck_stream.js は w39gf.js に
streamconst モードを注入したコピー（本 kit に同梱、単体で動作）。

## ファイル

- `targets_stream.js` — ストリーミング n_i 計数器（独立実装、w39 targets.js の置換）
- `w40_constcheck_stream.js` — ストリーミング軌道内恒常性検査（w39gf.js + streamconst）
- `board_q9.txt` — W(3,9) 盤（NP=820, NL=820、初構成）
- `outputs/family_run_log_q9.txt` — チャンク別族列挙ログ（instances/blocking/perK/with0）
- `outputs/orbits_w40_q9.txt` — 13 ペア軌道 reps/sizes・推移性
- `outputs/targets_w40_q9.txt` — n_i 表・恒等式・空軌道
- `outputs/constcheck_w40_q9.txt` — 恒常性 78 検査 ALL_CONST
- `outputs/targets_check_q7.txt` — q=7 出版値との完全一致（検証チャネル）
- `outputs/constcheck_check_q7.txt` — 同（恒常性 66 検査）
- `outputs/orbits_w40_q7.txt` — q=7 軌道表（出版 orbits_w39_q7.txt と一致）
- `outputs/smallq_orbit_identity.txt` — 小q空軌道のベクトル正体
- `outputs/sha256_w40.txt` — sha256 一覧

## 既知の限界・注意

- 主張は族（pencil構成の全インスタンス）に関するもの。「W(3,9) 全最小 blocking set = 族」
  という分類予想は前提としない（q=9 では族レベルの主張）。
- keys0_unique_q9.txt（500MB）は kit に同梱せず、sha256 (04631788…) と再現コマンドで照合。
- keys_all（0を含まない族集合を含む全 distinct）は SKIPALL=1 で書いておらず、
  q=9 の族 distinct 総数は未計測（q=8 と同じ "—" 扱い）。
- 「q≥4 で空軌道はちょうど2つ」は q=4,5,7,8,9 での計算事実の積み重ねであって全称証明ではない
  （定理が保証するのは {e2,e1},{e2,e0} の2つが空であることのみ）。
- q=11 (素体) の同検証は約 1,464 root × 270,072 インスタンス/root ≈ 395M インスタンス
  （単純外挿で約 3〜4 時間）で長期レーン向き。
- check.py / build.py は sandbox に repo 全体が無いため未実行（K1474/K1489/K1492/K1499 と同じ開示。
  frontmatter は SCHEMA.md の既存項目に倣い記載）。
