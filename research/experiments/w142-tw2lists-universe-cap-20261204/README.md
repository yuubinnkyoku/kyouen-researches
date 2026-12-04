# w142: tw2Lists npgl 宇宙上限（d≤57 遺物）の特定・除去 — f=96 k=193 残存の完全クローズと v2(f)≥4 閾値の測定（2026-12-04）

## 概要

w140（K1638）が残した「必要だが不十分」部分反例 — f=96 k=193 で
K1635 修正（conflicts/witAllow += 193）を施しても refined form に 4 違反 +
6 KILLER-STRUCT-FAIL が残存（すべて m=64, sigma=1）— の**根因を特定し、
1 行の修正で完全クローズした**。

- **根因**: 公表 w132-repaired.js（blob `0b6f04a3`）の `tw2Lists()` npgl 分岐に
  `while (d <= 57 && Math.log2(d) <= cfg.depth2)` というハードコード上限が残存
  （旧 k≤57 宇宙の遺物。npgl リストは d=32 で打ち切られ、d=64 座標が欠落）。
  gsplit 分岐（`while (2 * g <= Math.pow(2, cfg.depth2))`）には上限がないため、
  w140 の残存 6 件がすべて npgl 側だった事実と整合する。
- **正当化（Lemma TW2）**: 偶数 f では、単元 x の f-冪剰余 r = x^f はすべて
  r ≡ 1 (mod 2^(v2(f)+2)) を満たす（LTE: x 奇数のとき
  v2(x^f − 1) = v2(x−1) + v2(x+1) + v2(f) − 1 ≥ 3 + v2(f) − 1 = v2(f)+2。
  x−1, x+1 の一方は 4 の倍数なので v2 の和 ≥ 3）。
  ハーネスの設定はまさに depth2 = v2(f)+2（例: f=16 v2f=4 depth2=6・
  f=96 v2f=5 depth2=7）で、split 座標 d = 2^a (a ≤ depth2) で '0' なら必ず dead。
  よって npgl リストに上限は不要であり、上限除去は定理レベルの正当な一般化
  （ヒューリスティックではない）。

## 修正と生成エンジン（w142patch.js・self-check 込み）

公表 w132-repaired.js に対する 2 つの独立な 1 行編集:

- **P1（w140 再現）**: f=96 設定行の 2 リストパッチ
  （`conflicts: [] → [193]`・`witAllow: … → …, 193]`・w140patch.js 方式）。
- **P2（w142 本体）**: npgl 上限の除去
  （`while (d <= 57 && Math.log2(d) <= cfg.depth2)` → `while (Math.log2(d) <= cfg.depth2)`）。

生成物: `w140-d96-patched.js`（P1）・`w142-d96.js`（P1+P2）・`w142-fixed.js`（P2）。
base blob sha（`0b6f04a3`）を適用前に検証し、パッチ対象行の一意性を機械確認する。

## 結果（全て outputs/ に記録・w142check.js が 102 PASS / 0 FAIL で集計）

1. **f=96 k=193 完全クローズ**: P1+P2 エンジンは
   refined form **156 OK / 0 違反**（旧 152/4）・naive **0 MISS**（旧 4）・
   killer-structure **144 OK / 0 失敗**（旧 138/6）・W96 148 OK/0・witness 148 OK/0。
   **truth 不変**: realized 156・dead 148・per-k 行同一
   （killerA 帰属 60→66・s2 source 24→30 — 旧 6 件の構造失敗は
   s2-killer の正当な帰属に変わっただけ）。
2. **P1 再現の byte 検証**: `repro-d96-193-w140patched.txt` は公表
   `w140-d96-193-patched.txt`（blob `741b169f`）と byte-identical
   （manifest 上で同一 blob sha として機械可視）。
3. **回帰（cap は v2(f) ≤ 3 で不活性）**: 8 モード
   （d16/d32/d48/d64/d80/d96/d11/d34）× k=4..57 で旧 vs 新エンジンは
   **16 ファイル全て byte-identical**（manifest の同一 blob sha が証拠）。
   v2(f) ≤ 3 では 2^depth2 ≤ 32 < 64 で上限が束縛しないことと整合。
4. **閾値測定（12 行・新測定）**: f=16/32/48/80（v2f=4..5・depth2=6..7）×
   k=64/65/66（旧宇宙の外で初めて d=64 が split 座標に入る k）。
   旧エンジンは **12/12 行で m=64 sigma=1 残存**
   （form 違反 d16: 8/8/4・d32: 8/8/4・d48: 2/1/2・d80: 8/8/2。
   非 m=64 署名はゼロ）・新エンジンは **12/12 完全クリーン**・truth 不変。
   **w140 予測 (d)「v2(f) ≤ 4 では残存不出現」は REFUTED**。
   真の閾値は **v2(f) ≥ 4**（depth2 ≥ 6 ⟷ 2^depth2 ≥ 64 で d=64 座標が
   初めて束縛し始める）。
5. **2^7 座標クラス**: k=256 で、旧エンジンの残存は
   f=16（depth2=6）では **m=64 のみ（2 件・m=128 は 0）**、
   f=32（depth2=7）では **m=64（2）+ m=128（2）**。
   m=128 クラスは depth2 ≥ 7（v2(f) ≥ 5）でのみ出現。
   新エンジンは両モード完全クリーン（480 OK / 0）。
   m=64 と m=128 は常に対で発火する
   （k ≡ 0,1,2 mod 128 ⟹ k ≡ 0,1,2 mod 64 のため）。
   **訂正（t3 バッテリーで判明）**: 当初の設計コメント
   「k=256 は d=128 が split 座標に入る最初の k」は不正確。
   m=128 クラスの真の初出現は **k=128**（次項）。
6. **cycle-2 + 負対照（t3 バッテリー・14 行・新測定）**:
   発火則の有限確認を第 2 サイクルと負対照に拡張（予測は runw142c.js
   ヘッダに事前登録）。結果は予測 (i)(ii) どおり、(iii) は REFUTED:
   - **負対照 d16 k=100**（100 mod 64 = 36 ∉ {0,1,2}）:
     旧エンジンは完全クリーンで **旧 vs 新 byte-identical**
     （発火座標がない行では cap は完全不活性）。
   - **cycle-2 d16 k=128/129/130**（k mod 64 ∈ {0,1,2}・depth2=6）:
     旧エンジンは m=64 sigma=1 のみ（8/4/4 件・m=128 は 0）・
     新エンジン完全クリーン・truth 不変。
   - **cycle-2 d32 k=128/129/130**（k mod 64 かつ mod 128 ∈ {0,1,2}・
     depth2=7）: 旧エンジンは **m=64（8/4/4）+ m=128（8/4/4）**・
     新完全クリーン・truth 不変。
     **m=128 クラスは k=128 で既に発火** — 予測 (iii)
     「m=128 の初出現は k=256」は REFUTED。
   - **汎用発火則（有限確認済み）**: 旧エンジンの残存クラス m=2^a は
     **depth2 ≥ a かつ k ≡ 0,1,2 (mod 2^a)** のとき発火する。
   - **a=8 拡張（t4・d64 k=256・予測事前登録）**: f=64（v2f=6・depth2=8）・
     k=256 で旧エンジンは **m=64（2）+ m=128（2）+ m=256（2）がすべて発火**
     （m=2^8 クラスの初観測・初出現は k=256）・新エンジン完全クリーン・
     truth 不変。発火則の有限確認は **a ∈ {6,7,8}** に拡張。
     全測定範囲: f ∈ {16,32,48,64,80,96}・
     k ∈ {64,65,66,100,128,129,130,193,256}（62 行）。
7. **残存クラスの署名（観測的帰納）**: th/t2/t3 全 30 旧エンジン行で、
   残存は form 違反 + naive MISS + killer-struct 失敗のみで、
   **witness 違反・W 違反・predicate 違反はゼロ**。
   残存は形式的帰属の欠落であり真値を変えない（truth 不変と整合）。
7. **OOM 持ち越し（.FAILED マーカー）**: k=257（f=32・φ≈5.3M クラス）と
   k=386（f=96・w140 予測 (b)・φ≈5.9M）は V8 heap OOM abort
   （ホスト cgroup 約 1.04 GiB・exit 134・11〜34 秒で abort）。
   予測 (a) f=224 k=449（φ≈25M）・(c) f=288 k=577（φ≈49M）も同様に
   メモリ余裕のあるホストへの持ち越し（w138 witness battery と同様の lesson）。

## エピステミック状態

- 全測定は (f,k) 行の有限完全列挙（d-mode ハーネス・決定性・旧/新両エンジン）。
- 上限除去は Lemma TW2 による定理レベルの一般化。有限測定はその発火範囲の
  経験的確認（閾値 v2(f)≥4・m=128 クラスの depth2≥7 帰属は有限範囲の測定で
  反証可能予測として登録・検証済み。全称主張は Lemma TW2 が担う）。
- t3 で設計コメントの予測 (iii)「m=128 の初出現は k=256」が反証された
  （真の初出現は k=128）。汎用発火則 m=2^a ⟺ depth2 ≥ a ∧ k ≡ 0,1,2
  (mod 2^a) は有限範囲の構造帰属（62 行・a ∈ {6,7,8}）。
- truth（realized/dead）は全 62 測定行で不変。修正が変えるのは形式的帰属のみ。
- 11×11 空盤・19 roots・二石 root・第三手・全 closure class は全時点 UNKNOWN・
  verdict 不消費・WIN 行の裁定は chain owner 待ち。
- check.py/build.py は sandbox に repo 全体がなく未実行（慣例的開示）。

## ファイル

- `w142patch.js` — 3 エンジン生成（blob sha self-check・パッチ行一意性検証）
- `runw142.js` — 回帰バッテリー（8 モード × 旧/新・crash-safe）
- `runw142b.js` — 閾値 + 2^7 座標バッテリー（28 行・crash-safe・OOM は .FAILED 記録）
- `runw142c.js` — cycle-2 + 負対照バッテリー（14 行・crash-safe・予測事前登録）
- `runw142d.js` — a=8 拡張バッテリー（2 行・crash-safe・予測事前登録）
- `w142check.js` — 集計検証（102 PASS / 0 FAIL → `outputs/w142-check.txt`）
- `makemanifest.js` — 全出力の git blob sha + バイト数 → `outputs/w142-manifest.txt`
- `outputs/` — 出版した主要出力に加え、全出力は上記スクリプトで
  決定性再生成可能（manifest に全 70 ファイルの blob sha を記録）。
  `w140-d96-193-patched.txt` / `w140-d96-193-unpatched.txt` は
  w140 実験（`research/experiments/w140-cfg13-first-firing-20261204/`）の
  公表 bytes の参照コピー（blob sha 一致・再出版ではない）。

## 他レーンへの接続

- **w139（k=301..365 setdiff）・w141（289-窓）**: setdiff 予測は conflicts 側の
  機構で、tw2Lists cap とは独立なコードパス（影響なし）。
- **今後の d-mode 測定**: k ≥ 64 の行では cap 除去エンジン
  （w142-fixed.js 相当の修正を施した公表ハーネス）を使うべき。
  v2(f) ≤ 3 のモード・k ≤ 57 の行は全ての公表結果に影響なし（回帰 16/16 同一）。
- **11×11 長期レーン**: 今回の修正は d-mode ハーネスの形式的完全性に関する
  もので、11×11 探索の枝刈りには直接影響しない。
