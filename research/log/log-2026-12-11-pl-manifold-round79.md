# 2026-12-11 — round 79: `M(W(3,3))` is a PL 6-manifold, by collapse

## 何が開いていたか

- K2090 (round 77): 37,084 リンクすべてが整数 homology 球面、`π₁ = 1`（dim ≥ 2）、
  分類定理の連鎖で `M` は閉**位相** 6 多様体。
- K2095 (round 78): `M ≃ CP³`。ただし「三角分割が PL かは分からない。4 次元リンク
  540 個が PL 標準かは 4 次元 PL Poincaré 問題そのもの」と明記してあった。

この 2 つは同じ 1 つの穴を指していた。homotopy 球面は PL 球面とは限らない。

## 何をしたか

リンクの判定を homology ではなく **collapse** で行った。

- `lk(σ)` から facet を 1 枚落とすと、コンパクト PL 多様体（境界つき）になる。
- それが 1 点に collapse すれば PL ball（Whitehead）。よって `lk(σ)` は球面。

37,084 個すべてが通った。`dim 0` は 2 点、`dim 1` は cycle、`dim ≥ 2` は
「pure・連結・頂点リンクが 1 次元下の球面・facet 1 枚を落として collapse」で、
次元の降順 1 パスで帰納が閉じる。collapse は合計 693,320 回。

**結果**: `M(W(3,3))` は combinatorial、したがって PL 6 多様体である（K2096）。
Perelman も Freedman も次元 5 の Poincaré も使っていない。K2095 の留保は閉じた。

## 途中で見つけたこと

1. **双対盤は既にやられていた。** 最初は「line 側（`Q(4,3)`）の最大 cap 複体」を
   第 2 の柱にするつもりで、36 個の spread（最大 partial spread 10、36 個、
   各 line は 9 個の spread に含まれる、任意の 2 つは 3 本以下しか共有しない）と
   f-vector `[40,540,3240,7290,9072,7560,4320,1620,360,36]` まで出したが、
   K2078 が既に `Δ(Q(4,3))` を単一次数の wedge として持っていた。SSoT を先に
   読んで正解だった。probe は捨てた。
2. **リンクの「頂点数」を取り違えた。** 最初 `len(gens)`（= リンクの facet 数）を
   頂点数として書き、多重度の gate が落ちた。K2090 のラベルはリンクの頂点数で、
   5 次元リンクは 27（= 頂点が含まれる辺の数）。gate が効いた例。
3. **collapse の engine は最初 O(n³) で 280 s で終わらなかった。** coface を
   worklist で更新する形に直したら数 ms/link になった。同じ失敗を 2 回やらないため、
   probe の遅い版は削除した。
4. **`frozenset()` の KeyError**: 頂点の facet（空 face）を cof に登録していなかった。

## 検証

- 制御: `Δ³` は collapse（7 step）、`∂Δ³`・`∂Δ⁴`・3×3 grid torus は collapse しない、
  `∂Δ⁵` から facet を 1 枚落とした本物の 4-ball は collapse（30 step）。
- **負の制御**: grid torus に球面証明書を当てると失敗する（18 facet を試して残る）。
  これが無いと「全部通った」は「常に True を返す関数が通った」と区別できない。
- 走り直し: 頂点リンク 1 個（4,950 面）を artifact と独立に組み直して再判定。
- artifact `pl.json` は 2 回の独立実行で sha256 `6e5d37e3…` が一致。
- 17 tests、`check.py` は本項のファイルを名指ししない。

## 残っていること

- **`M` は `CP³` に PL 同相か。** K2095 の homotopy 同値は PL の圏で意味を持つ様に
  なったが、PL 同相は surgery の structure set の問題で、有限計算ではない。
- 三角分割の最小性（40 頂点・2,880 facet は下界ではない）。
- `Δ(W(3,3))` 側は PL か。今回は `M` だけを見た。`Δ` は 1,216 critical cells の
  非多様体（K2094 で `H₃ = Z^89`）なので、同じ問いは立たない。
- 一般の `q` では 1 つも計算していない。今回の結論は `W(3,3)` の 1 点である。

## gate の状態（正直に記録する）

- `check.py`: 1,836 items / 3,229 errors / 66 warnings。**K2096・K2097・本 log・
  実験ディレクトリを名指しする error は 0 件**（grep で確認）。3,229 は他レーンが
  積んだ既存のもので、`build.py` が `generated/` を再生成しない理由も同じ。
- `tools/knowledge/tests`: `test_layout` は 7 tests で通る（0.5 s）。
  `test_knowledge` は `common.checked()` を何度も呼ぶ作りで非常に遅く、15 分では
  終わらなかった。`test_canonical_items_validate` は `checked()` の errors を
  `[]` と比較するので、上の 3,229 件がある限り**現状の corpus では落ちる**。
  今回の変更が原因ではない（自分のファイルを名指しする error が 0 件であることは
  確認済み）。この gate を緑にするには他レーンの item を直す必要があり、本ラウンドの
  範囲外なので触っていない。
