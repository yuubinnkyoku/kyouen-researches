# evenq-singer-spectrum-1212z (2026-12-23)

偶数 q の Coxeter トーラス C_{q²+1} ⊂ Sp(4,q) 不変 m-ovoid / m-cover
スペクトルの完全決定 (q = 4, 8, 16、両側、全 m)。K1822 (奇数 q) の
偶数版にあたり、q=8 は K1688 の未決スコープ (m=2..7) を解決、
q=8 と q=16 で K1732 の完成予想の 7 番目・8 番目の値を構成的に埋める。

## 主結果

1. **[PROVED] 自由作用と軌道数** (q 偶数の一般論): 位数 q²+1 の
   companion 行列 σ の射影位数は q²+1 (gcd(q²+1, q−1) = 1)、
   PG(3,q) の点への作用は自由で、点・直線とも (q+1) 軌道 × q²+1。
   実測: q=4 で 5 軌道、q=8 で 9 軌道、q=16 で 17 軌道。
2. **[COMPUTED] 両側スペクトル完成** (全 2^(q+1) 軌道合併の完全列挙):
   W(3,8) は全 m = 0..9 で σ 不変点側 m-ovoid と σ 不変直線側 m-cover
   を持ち、個数は両側とも C(4, ⌊m/2⌋) = 1,1,4,4,6,6,4,4,1,1
   (32 解/側、全解を 585 直線和・585 点被覆数で検算)。
   W(3,16) は全 m = 0..17 で個数 C(8, ⌊m/2⌋) (512 解/側)。
   W(3,4) は C(2, ⌊m/2⌋) = 1,1,2,2,1,1 で K1688 の公刊 census と整合。
   双対辞書により Q(4,8) と Q(4,16) の m-ovoid スペクトルが完成。
3. **[COMPUTED] 構造**: q/2 個の軌道対 (対和 = 2-ovoid / 2-cover) +
   1 つの特殊軌道 (点側: ovoid、直線側: spread)。対は互いに素で
   q(q²+1) 点/本を覆い、特殊軌道が残りの q²+1 を占める。
   m-ovoid は「k 個の対 (+特殊軌道)」でちょうど C(q/2, k) 個。
4. **[COMPUTED] 特殊軌道の同定**: 点側特殊軌道は 3 値とも
   2 次形式の零点集合として一意に決まり (rank 9 / 自由度 1)、
   射影的零点 = 軌道 (q²+1 点)、極形式はシンプレクティック形式と比例。
   つまり**楕円 2 次曲面 ovoid Q⁻(3,q)**。奇数 q では不変 ovoid が
   存在しない (W(3,q), q 奇数 は ovoid を持たない) ので、これが
   偶数 q で奇数 m の σ 不変解が存在する機構。
5. **[PROVED at q=4,8,16] P = Lm 補題**: 軌道サイズが等しければ点軌道×
   直線軌道の 2 つの接続行列は一致するが、行と列は異なる集合を
   ラベル付けし P は対称でない (方法論のバグと修正は notes §7)。

一般偶数 q への拡張 (同じ構造・個数 C(q/2, ⌊m/2⌋)) は予想として
notes §10 に明示的に分離 (根拠 3 値、証明なし)。

## 構成

- scripts/stage1_singer.py — q=8: x⁶⁵−1 の F_8 上の位数 65 の
  4 次因子 (12 個、位数 5/13 の根は正しく除外) と companion C、
  C^T A C = A なる不変交代形式 A を線形解法で構成。
- scripts/stage2_orbits.py — A 上の W(3,8) (585 点 585 直線、全自己検査)、
  σ の軌道 (9+9 × 65)、接続行列 P/Lm、**修正済みの両側軌道合併探索**
  (点側 = 行マスク、直線側 = 列マスク)。stage2.json を出力。
- scripts/stage3_verify.py — 全 64 σ 不変解の要素レベル検算、
  シンプレクティック基底による kit (geom_even.build_W(8)) 座標への
  輸送 (G^T M_kit G = A、点・直線全単射) と kit 直線集合に対する
  再検証 (= 独立検証)、q=4 回帰 (K1688 公刊結果との照合) と
  q=4 kit 輸送検証。transport-q8-kit-coords.json に出力。
- scripts/quadric_test.py — 特殊 ovoid 軌道の 2 次曲面検定 (q=8, q=4)。
- scripts/stage4a_q16.py — 自作 GF(16) (x⁴+x+1、表実装)、x²⁵⁷−1 の
  4 次因子 64 個、位数 257 の σ を標準シンプレクティック形式に輸送、
  W(3,16) (4369 点 4369 直線) の perp 法による構成、17+17 軌道、
  Gray code による 2¹⁷ 両側探索。stage4a.json を出力。
- scripts/stage4b_q16_verify.py — q=16 の構造検証 (特殊軌道 = ovoid/spread、
  8 対 = 2-ovoid/2-cover、非交差性、全 m の代表 witness 検算)、
  個数公式 C(8, ⌊m/2⌋) の照合、2 次曲面検定。
- outputs/ — stage1/2/3/4a の中間データ (スクリプトが scripts/ に同じ
  ファイル名で書くので、再実行して byte 比較できる)、検証ログ、
  q8 の kit 座標輸送写像、MANIFEST-sha256。
- notes/even-q-singer-structure.md — 構造・証明・対比・予想・限界。

## 再現

geom_even.py は K1688 の公刊キット
research/experiments/w37-even-q-census-20261205/ から import する
(本キットには再録しない。KYOUEN_ROOT 環境変数で repo root を指定可能)。

```
cd scripts
python3 stage1_singer.py     # stage1.json
python3 stage2_orbits.py     # stage2.json
python3 stage3_verify.py     # 検証ログ + stage3.json + transport-q8-kit-coords.json
python3 quadric_test.py      # q=8/q=4 の2次曲面検定
python3 stage4a_q16.py       # stage4a.json (所要 ~1 分)
python3 stage4b_q16_verify.py
diff stage2.json ../outputs/stage2.json   # byte 一致
```

所要時間: stage4a が最長で ~1 分、他は数秒〜数十秒。すべて決定的
(因子は辞書式走査の最初の一致、乱数なし)。

## 関連

- K1822: 奇数 q の Singer 不変閉形式 (対比表は notes §8)。
- K1688: q=8 m=2..7 未決の解決、q=4 census との照合。
- K1732: 完成予想の q=8 (7 番目) と q=16 (8 番目) の値。
- K1663: q 偶数の両側一致の q=8/q=16 での構造的確認。
