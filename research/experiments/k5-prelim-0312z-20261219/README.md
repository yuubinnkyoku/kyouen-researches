# k5-prelim-0312z-20261219

共円ゲーム研究・高速レーン 0312z セッション第 2 成果のキット。
k=5 族（m = p⁵u）の rung パラメータ化の陽多項式（定理 T5a）と
failure 領域の完全記述（予想 C5）。詳細は proof.md。

## 構成

- `proof.md` — 主張・証明・検証プロトコル・開示。
- `scripts/` — 実行したスクリプト（byte 保存・MANIFEST 参照）。
  - `poly.py` — Fraction による厳密一変数多項式 machinery
    （Sturm 根分離・k3-prelim キットから不変）。
  - `k5core.py` — k=5 モデル（z_j = (t−i)^{10−j}(t+i)^j・22 点）・
    厳密 brute（Fraction・整数）・Z[i] 類整数点生成・calibration。
  - `k5map.py` — float failure 地図（発見専用・認証は k5bounds）。
  - `k5bounds.py` — 4 境界 + σ₁/σ₂ の交差多項式機械導出と
    Sturm 厳密認証・zone JSON 書き出し。
  - `k5farey.py` — Farey 掃引（zone ベース区間判定 vs 厳密 brute）。
  - `k5roots.py` — 4 交差多項式の大域実根目録（Sturm・(1,30] の
    全根を zone 化・t > 30 の根なし認証・追加根の非拘束チェック）。
  - `k5mod8.py` — k=5 failure の mod 8 / mod 16 集計（閉形式整数点の
    厳密 brute・偶奇逆 18 点はすべて W ≡ 0 mod 8）。
- `outputs/` — 実行ログ・zone JSON（byte 保存）。
  - `k5calibrate-log.txt` — CALIBRATE OK (8/8)。
  - `k5map-log.txt` — float 地図の遷移（発見用）。
  - `k5bounds-log.txt` — K5BOUNDS OK（2 回実行で byte 一致・
    比較ログは出版対象外）。
  - `k5bounds-zones.json` — 4 zone の Fraction 端点
    （k5farey.py が読む）。
  - `k5farey-log.txt` — K5FAREY OK（2272 点・0 不一致）。
  - `k5roots-log.txt` — K5ROOTS OK（7 根・うち 4 つ BINDING・
    追加 3 根は非拘束・2 回実行で byte 一致）。
  - `k5roots-zones.json` — 7 根の zone（Fraction 端点・拘束性タグ）。
  - `k5mod8-log.txt` — K5MOD8 OK（27 failure を偶奇で分類・
    偶奇逆 18 点の W mod 8 = 0・mod 16 は 0/8 混在）。

## 再現手順

スクリプトは flat な作業ディレクトリで実行された
（k5bounds.py と k5farey.py は `__file__` の同ディレクトリに
zone JSON を書く/読む）。再現は scripts/ を 1 ディレクトリに
コピーして:

```
python3 k5core.py     > k5calibrate-log.txt   # CALIBRATE OK (8/8)
python3 k5map.py      > k5map-log.txt          # 発現専用
python3 k5bounds.py   > k5bounds-log.txt       # K5BOUNDS OK + zones JSON
python3 k5farey.py    > k5farey-log.txt        # K5FAREY OK (約100秒)
python3 k5roots.py    > k5roots-log.txt        # K5ROOTS OK
python3 k5mod8.py    > k5mod8-log.txt        # K5MOD8 OK
```

依存: Python 3 標準ライブラリのみ（fractions・itertools）。
全演算 整数/Fraction・決定的。

## 関連

- K2649 — 系 Tka（構造の全称定理）・k=4（T4a/C4）・記号。
- K2650 — C4 全称機械証明（対照: k=4 は 2 区間で区間 1 が
  t = 1 に接する。k=5 は 2 区間のまま t = 1 に接さない）。
- K2651 — 本キットの知識項目（T5a + 予想 C5）。
