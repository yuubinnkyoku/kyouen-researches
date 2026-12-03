# w84: k=6 型別 PSL 分解と型別軌道数の全称閉形式（K1557）

高速レーン w84。着手時 HEAD = `c261b012`（n11 78th host、並走レーン）。
K1556（w83, k=5 トリコトミー）が次候補に挙げた
「k=6 型別^PSL」に着手。**K1546（w73, k=6 センサス）・K1553
（w80, nExact^PSL）・K1549/K1552（吸収目録）を組み合わせ、
G_split(6,q) の型別全称分解と N_V4A/N_V4B/N_V4M/N_C2s/N_C2n/N_C2u
の新規閉形式**を確定した。

## 成果

1. **型目録の完成（全称）**: k=6 の exact 安定化群は 13 型
   （T1/C2s/C2n/C2u/C5/S3-regular/V4A/V4B/V4M/D12sp/D12ns/S4/S5）。
   A4・A5・V4N の全称除外を本項で追加（proof.md §0、軌道分割の
   全列挙 + 「1 点を固定する対合は高々 1 つ」補題 L2）。
   V4 フレーバー補題（λ = ±1 の projective 交換と (t1t2)² = λ⁻¹λ1λ2）
   で V4A/B ⟺ q≡1 (4)、V4M/N ⟺ q≡3 (4) をロック。
2. **C2-exact ⟹ part 2+2+2（全称）**: 固定点対 {P,Q} を含む
   τ 不変 6 集合は x↦ab/x 型対合を追加で含み V4 に拡大。
3. **ペア計数恒等式 E1/E2/E3A/B/M/E1c2/E5/E6sp/ns（全称導出）**:
   (対合類, 6 集合) ペア・(V4, 6 集合) ペア・(位数5/6元類, 吸収型)
   を両側から数える。E6 の S5 補正は [char5][6|q∓1]
   （char 5 では PGL(2,5) の位数 6 元は f 偶で split・f 奇で
   nonsplit になる）。
4. **閉形式（新規）**: E3A/B/M を解いて N_V4A/N_V4B/N_V4M、
   E1/E2 を解いて N_C2s/N_C2n、E1c2 で N_C2u
   （= 2C(q/2,3)/q − ΣnExact_c）。nExact_c は K1553 を引用。
   すべて BigInt 有理数で厳密、整数性・非負性を 9700 体で assert。
5. **定理T（型別全称分解）**: 分裂則（T1 常に・C5 常に・C2s ⟺
   q≡1(4)・C2n ⟺ q≡3(4)・V4A ⟺ q≡1(4)・V4B/V4M 不分裂・
   D12sp ⟺ 12|q−1・D12ns 絶不分裂・S4 ⟺ 8|q−1・S5 ⟺ f 偶・
   S3 類は c2 と q mod 4・char 2 は分裂なし）で重み付けした型和が
   G_split(6,q) = N^PSL − N^PGL に一致。**型和 = Burnside 差の
   最終恒等式は 9700 体（q ≤ 100000）の機械照合であり全称証明では
   ない**（proof.md §6 に根拠と限界を明記）。
6. **q=23 の S3 類別 3 系統一致**: w73 表・K1553 公式・w84 census が
   すべて (0,2)×1, (0,0)×2 で一致。過去セッションで疑われた
   「w73 表のラベル逆転」は存在しなかった（誤記訂正）。

## 実行記録

- **levelA**（`outputs/w84_levelA.txt`）: 全素数冪 q ≤ 100000
  （9700 体）を 757ms で PASS（アーティファットは同日の再実行
  741ms、全 assert 再確認済み）。整数性・非負性（N_V4A/B/M,
  N_C2s/n/u, N_T1, S3 類別）・G_split 型和 = Burnside 差・E5・
  E6sp・E6ns・補対称性 N_6 = N_{q−5}。
- **census**（`outputs/w84_census.json`）: 19 体
  （q = 5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,43,47）で
  C(q+1,6) 全数。軌道数・分裂数・型別数が閉形式と全一致、
  E1/E2/E3A/B/M/E1c2 が per-q で成立、未知安定化群サイズは
  発見モード（loud fail）で一度も発火せず。q=47 で 164 軌道
  （C(48,6) = 12,271,512 集合）まで全数確認。
- **witness**（`outputs/w84_witness.json`）: 19 体
  （q = 53,59,61,67,71,73,79,81,83,89,97,101,103,107,109,113,
  121,125,127）で全 517 検査 PASS。各型の構成的生成（C2s は
  固定点を含まない {±x,±y,±z}、V4N は反交換対 t2 = [[a,−βc],[c,−a]]
  から生成し全軌道サイズ 4 を確認）、s/n/v4 ヒストグラム・自由 S3
  個数（D12 = 1, S4 = 4, S5 = 10）・split 対合の V4 partner
  （split (q−1)/2 + nonsplit (q−1)/2、すべて x↦c/x 型）・
  per-subgroup 不変 6 集合数・S3 free orbit 数 = ff_c/6 を検査。

## 数値（census、q ≤ 47）

q : NPGL → NPSL (G_split) 型別
- 5: 1→1 (0) S5×1
- 7: 1→1 (0) D12sp×1
- 8: 1→1 (0) S3(0,1)×1
- 9: 2→3 (1) S4×1, V4B×1
- 11: 4→6 (2) V4M×1, C5×1, D12ns×1, S3(0,0)×1
- 13: 5→7 (2) C2s×1, V4B×1, C2n×1, D12sp×1, S4×1
- 16: 8→8 (0) C2u×5, C5×1, S3(2,1)×2
- 17: 10→15 (5) C2s×2, T1×1, C2n×2, D12ns×1, V4A×1, V4B×1, S4×1, S3(0,0)×1
- 19: 13→19 (6) C2n×3, T1×2, C2s×2, V4M×3, D12sp×1, S3(2,2)×1, S3(2,0)×1
- 23: 22→34 (12) T1×5, C2n×5, C2s×4, V4M×4, D12ns×1, S3(0,2)×1, S3(0,0)×2
- 25: 28→45 (17) T1×7, V4A×2, C2n×6, C2s×6, V4B×3, S5×1, S3(2,2)×1, S3(2,0)×2
- 27: 34→54 (20) T1×10, C2n×10, C2s×4, V4M×6, S3(1,2)×4
- 29: 42→68 (26) C2s×8, T1×13, C2n×11, V4A×3, V4B×2, S4×1, D12ns×1, S3(0,2)×2, S3(0,0)×1
- 31: 51→83 (32) C2s×10, T1×17, C2n×12, V4M×6, C5×1, D12sp×1, S3(2,2)×2, S3(2,0)×2
- 32: 53→53 (0) C2u×30, T1×18, S3(0,1)×5
- 37: 83→140 (57) C2s×17, T1×34, C2n×19, V4A×3, V4B×4, D12sp×1, S4×1, S3(2,2)×2, S3(2,0)×2
- 41: 112→192 (80) C2s×22, T1×50, S4×1, C2n×24, V4A×4, V4B×4, D12ns×1, C5×1, S3(0,2)×2, S3(0,0)×3
- 43: 127→217 (90) C2s×24, T1×60, C2n×27, V4M×9, D12sp×1, S3(2,2)×3, S3(2,0)×3
- 47: 164→284 (120) C2s×30, T1×83, C2n×33, V4M×10, D12ns×1, S3(0,2)×3, S3(0,0)×4

q=25 は K1542 の既刊値（28/45/17）と一致。q=19,23 の S3 類別は
w73 表と一致（§6）。

## 実装（w84.js）

- GF(p^n)（w83 流用 + 修正: n ≥ 4 で既約性判定に二次因子検査を
  追加、n ≥ 6 で三次因子検査を追加、平方元表 SQ を
  ALOG[(2k) mod (q−1)] で構築し char 2 の奇数位数 F_q* に対応、
  構築後に零因子検査で全単射性を保証）。
- NPGLbig/NPSLbig（K1541/K1542 転写）・makeGF・makeAction・
  PSL 生成元 ⟨x↦x+1, x↦g²x, x↦−1/x⟩（w83 lesson③）。
- typeCounts6: 閉形式（BigInt 有理数 Frac）+ 全 assert。
- censusBody6: 全 C(q+1,6) BFS・per-orbit stab 全走査・
  未知型 loud fail・part assert・PSL-BFS 直接分裂照合・E 照合。
- witnessBody6: 構成的型生成・s/n/v4・自由 S3・partner 計数。
  行列の projective 等価（propEq）と正規化キー（normKey）で
  PGL 代表元のスカラー違いを正しく処理。

モード: `node w84.js levelA [QMAX]` / `census q...` /
`witness q...` / `types q...`。

## 限界・開示

- 11×11 標準盤・19 roots・二石 root・第三手・全 closure class は
  すべて UNKNOWN・verdict 不消費。本項は PGL/PSL 計数の理論面のみ。
- check.py / build.py は sandbox に repo 全体がないため未実行
  （慣例的開示）。generated 領域は編集していない。
- D12ns 鏡映の split 分布定数（χ(c) = [12|q+1]）は構造導出+
  機械検証で、初等全称証明は残課題（proof.md §4）。
- N_T1 の独立閉形式は未解決。

## publications

`research/knowledge/items/K1557-k6-psl-split-types.md` +
`research/log/2026-12-03-w84-k6-psl-split-types.md` + 本 experiment。
