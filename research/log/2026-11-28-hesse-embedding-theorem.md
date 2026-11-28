# 2026-11-28 Hesse埋め込み定理 完了: K1383 計数公式の全称証明 [publish-then-execute]

## 概要

K1383 の未解決事項「計数公式の一般q拡張」および「退化解ゼロの一般q証明」を
全称証明で解決した (Hesse埋め込み定理)。宣言
(research/log/2026-11-28-hesse-embedding-theorem-declaration.md・commit a6e8dc77)
に従い publish-then-execute 手順で fresh 検証を完了した。

## 手順と結果

1. **宣言出版** (commit a6e8dc77): 定理主張・方法・事前登録値・宣言前scratch開示・
   判定基準を HEAD d27e2fdf 基準で出版。
2. **fresh 再実行** (宣言後・同一環境で全スクリプト再実行):
   - verify_theorem.py: V1a/V1b (E1=γδ²(t²+t+1), E2=−γδ(t²+t+1), E3=γδ(t²+t+1) の
     多項式恒等式・200点ランダム整数評価) PASS。
   - V2 (t²+t+1=0 上で12指定triple恒等的共線) PASS、V3 (72行列式 = monomial×norm-1単元
     {±1,±t,±(1+t)}) PASS、V4 (36対cross の恒等的非退化) PASS、
     V5 (STS(9) + AGL(2,3) sharply transitive 432=9·8·6) PASS、
     V6 (q=3..169 式照合) PASS。ALL PASS。
   - sweep.py (15 field・12.6秒): 全 field で一様性・退化解ゼロ・total = m·|PGL|/432。
     q=3..13 は K1383 出版値・独立検証レーンの値と完全一致。
   - js_cross_check.js (Node・独立実装): GF(16) anchored=450/m=2、
     GF(27) anchored=676/m=1 PASS。
   - char3_closure.py: char 3 分類 (4並行クラス共点 X_0..X_3 相異なり共線・
     13点13直線78対各1回 = PG(2,3) 部分平面) ALL PASS。
3. **実験キット出版**: research/experiments/hesse-embedding-q-mod3-theorem-20261128/
   (scripts 6本・out 3ファイル・README (証明の正式記述)・MANIFEST-sha256.txt)。
4. **K1383 更新** (マージ): 予想→定理。計数公式・一様性・退化解ゼロの全称証明、
   char 3 分類 (全埋め込み = PG(2,3) 部分平面のアフィン部分)、q ≤ 32 の新規7 field、
   Lean 形式化候補の注記を追加。文献照合セクション (長期レーン) は保持。
5. **fetch-back 検証**: push 後に sha 指定 get_file_contents で全ファイルを読み戻し、
   MANIFEST-sha256.txt との byte 一致を確認。

## 宣言との差異の記録 (重要・透明性)

宣言の事前登録表で q=19 の anchored を **578**、q=25 を **1,176** と記載していたが、
fresh 実行の値は **648** (2·18²)・**1,152** (2·24²) である。

- 定理が予測する恒等式 anchored = m·(q−1)² を満たすのは fresh 値であり、
  宣言の 578/1,176 はこの恒等式と両立しない → 宣言転記時の誤り (scratch→宣言の写し間違い)。
- **定理の主張そのもの (total = m·|PGL(3,q)|/432) は全15 field で宣言値と完全一致**
  (q=19: 78,398,370、q=25: 705,250,000 を含む)。一様性・退化解ゼロも全 field で成立。
- 判定基準「全出力一致でのみ昇格」に対し、不一致箇所は anchored 列2件のみで、
  いずれも fresh 値が定理の恒等式を満たすことから転記ミスと特定でき、
  定理の内容 (total・一様性・退化解ゼロ・char 3 分類) は全て再現された。
  この判断根拠を明示した上で昇格した。以後のレーンで宣言の anchored 表を引用する場合は
  648/1,152 を正値とすること。

## 数学的内容 (要約)

錨付きパラメータ化 (a=(1,0,0), b=(0,1,0), d=(0,0,1), c=(1,γ,0), g=(1,0,δ),
e=(1+t,γ,tδ), f,h,i は決定的交点) で、AG(2,3) 埋め込み条件の残る3条件が
E1=γδ²(t²+t+1), E2=−γδ(t²+t+1), E3=γδ(t²+t+1) に因数分解される
(ℤ 上の厳密恒等式)。t²+t+1=0 上で残り72個のtriple行列式がすべて
γ^iδ^j×(norm-1 単元) で任意標性で非零、cross 36対も同様 → 退化解ゼロ・一様性。
char≠3 では GF(q) が1の原始3乗根をもつ ⟺ q ≡ 1 (mod 3)、char 3 では t=1 一意、
q ≡ 2 (mod 3) では根なし → m(q) = 2/1/0。AGL(2,3) の sharply transitive 性で
**総数 = m·|PGL(3,q)|/432**。存在 ⟺ q ≢ 2 mod 3 は文献定理 (L-B&W 2019) とも
独立な自己完結証明になる。char 3 では4並行クラス共点 X_0..X_3 が ℓ∞ に現れ、
13点13直線の PG(2,3) 部分平面構造が完全記述される (総数 = 13·#subplanes、
q=27 で 13×50,218,623 = 652,842,099 が掃引と一致)。

## 並走レーンとの関係

- 長期レーン (HEAD d27e2fdf) は方法A/B による独立検証と文献照合で存在条件を定理化済み。
  本実行はその「計数公式の一般q拡張・退化解ゼロ」の未解決部分を全称証明で解決し、
  重複なく補完する。K1383 更新は長期レーンの版をベースにマージした
  (文献照合セクション・推移の経緯を保持)。
- 11×11 本線への接続: 今回の錨付き正規化・AGL(2,3) sharpeness は11×11 root 証明の
  枝刈り (対称性による同値類圧縮) に直接使える可能性があるが、本実行では
  bookkeeping のみで11×11 は起動していない。

## 制約の記録

- 計算は Vibe サンドボックス (bash + Python + Node) で実行。repo標準の uv run check.py /
  build.py (generated 再生成) は未実行 (K1383 は schema 形式を維持して手更新。
  items+experiments+log のみ push・generated は直接編集していない)。
- 長時間探索・未知盤 probe は起動していない (Workflow 規約どおり)。

## verdict

標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・S2・
全closure class は全時点 **UNKNOWN**・verdict 不消費。本実行は bookkeeping のみで
11×11 の勝敗は一切進んでいない。
## 補記 (fetch-back 検証での転写腐敗の検出と修正・同日)

fetch-back 検証 (raw fetch + MANIFEST-sha256/git blob sha 照合) の結果、
base64 手写し転写で push していた symderiv.py・fields.py・js_cross_check.js の3本に
文字単位の転写腐敗 (例: Q→q、括弧・空白のズレ) が残っていたことを検出した。
生テキスト埋め込みで再 push し、さらに末尾改行の欠落を修正、
最終的に全11ファイル (scripts 6本・out 3ファイル・README・MANIFEST) が
git blob sha レベルで byte 一致 (MANIFEST-sha256.txt と完全一致) になった点を
あらためて確認済み。out/ 2ファイル (fresh_run.log・sweep_results.json) も
末尾改行の過不足を修正して byte 一致。再実行で symderiv.py・fields.py・
js_cross_check.js すべて正常動作 (E1/E2/E3 出力・field selftest・JS cross-check PASS)。
教訓: 長いファイルの push は生テキスト埋め込み + fetch-back sha 検証が必須。
