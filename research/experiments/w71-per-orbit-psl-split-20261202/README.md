# w71 — PGL(2,q) の P¹ k-部分集合軌道の per-orbit PSL 分裂判定

高速レーン w71（2026-12-02）。K1542 が数として閉じた PGL 軌道の PSL 分裂数
G_split(k,q) について、「**どの軌道が割れるか**」を per-orbit に決定する
普遍判定（定理1–3・系1–2、proof.md）と、その有限機械検証（w71.js）。

## 主結果（proof.md で全称証明）

1. **定理1（判定）**: 軌道が割れる ⟺ Stab_PGL(S) ⊆ PSL(2,q)。
2. **補題B**: 奇数位数元はすべて PSL に属す（det-類準同型の位数論法）。
3. **補題C**: 半単純元の所属 = split 型は 2·ord | q−1、nonsplit 型は 2·ord | q+1。
4. **補題D**: 対合は split 型（不動点 2・q ≡ 1 mod 4）と nonsplit 型
   （不動点 0・q ≡ 3 mod 4）に二分し、PSL 側をちょうど覆う。
5. **定理3（subfield 補題）**: q = q₀^f で f 偶なら PGL(2,q₀) ⊆ PSL(2,q)
   （S₄ ⊂ A₆ 型）、f 奇なら交わりは PSL(2,q₀)。
6. **系1（奇数 k）**: stab の偶数位数元はすべて split 型に強制され、
   q ≡ 3 (mod 4) では |Stab| が奇数のときに限り分裂。
7. **系2（k ≥ 5）**: 自明安定化群の軌道は常に分裂。非分裂軌道は非自明
   安定化群型に限られ、各型は合同条件で決まる。

## 手法（w71.js）

- 軌道分解は**正準形の直接計算**（順序付き三つ組ごとに x→∞, y→0, z→1 へ
  正規化し、残り k−3 点の像を base-64 打ち込み、全順序付き三つ組で最小値）。
  Burnside・orbit walking に依らない独立系。
- 各軌道代表について PGL 全要素で stab を掃引し、定理1 の基準
  （stab 全要素の PSL 所属）で分裂を決定。
- 閉形式との照合: 軌道数 = K1541、軌道数+分裂数 = K1542、分裂数 = GsplitCF。
- PSL 所属フラグとは独立に SL(2,q) 生成元の置換閉包でも PSL を構成
  （GF(p^e), e>1 では素部分体の 2 生成元だけでは真部分群になるため
  原始元の並進 x ↦ x+ω を追加 — q=9 で ⟨x+1, −1/x⟩ = A₄ (12 元) に
  なるという自前バグを捕捉済み）。

## 本セッションの検証範囲

q ∈ {4,5,7,8,9,11,13,16,17,19,23}、k ∈ {3..8}（q に応じる）。
以下すべて ALL OK（63 検査・FAIL 0）:

| 検査 | 内容 |
|---|---|
| COUNTS | 軌道数 = NkPGL・軌道数+分裂数 = NkPSL・分裂数 = GsplitCF（BigInt） |
| orbitstab | per-orbit で \|stab\|·\|orbit\| = \|PGL\|（軌道-安定化群の強検査） |
| hom | \|stab∩PSL\| ∈ {\|stab\|, \|stab\|/2}（χ' 準同型） |
| oddlaw | stab 内の奇数位数元はすべて PSL（補題B） |
| involaw | 対合の所属 = 補題D の q mod 4 gating（stab 全対合） |
| typelaw | 半単純元の所属 = 補題C の 2n\|q∓1 則（stab 全偶数位数元） |
| PSLWALK | q ≤ 17・k ≤ 6 で PSL のみの BFS が各軌道で count または count/2 に到達 |
| closure | PSL 生成元閉包位数 = q(q²−1)/2（e>1 は原始元並進込み） |

### 観測された非自明軌道（出力断片から）

- q=9 k=4: 単一軌道・stab 24（char-3 S₄ 類）・stab∩PSL = 24・**分裂**
  （定理3 f 偶: PGL(2,3) = S₄ ⊂ PSL(2,9) ≅ A₆ と整合）。
- q=9 k=5: 2 軌道とも**分裂**（stab C₄〔stab∩PSL=4〕と stab D₅〔10〕）。
- q=9 k=6: stab 24〔分裂〕と V₄〔stab∩PSL=2・非分裂〕。
- q=7 k=4: equianharmonic 軌道 stab A₄（12）が**分裂** — K1538 P4 の
  「equianharmonic は常に分裂」を per-orbit で再現（q ≡ 3 mod 4 側は
  nonsplit 型対合の補題D gating で説明）。
- q=7 k=5: stab S₃（6）は非分裂（q ≡ 3 mod 4 で系1 どおり）。
- q=7 k=6: stab D₆（12・nonsplit 対合 3 本を含む fp 分布）非分裂。
- q=5 k=5: アフィン直線 F₅ = P¹∖{∞} の軌道・stab = AGL(1,5) = F₂₀・非分裂。
- q=5 k=6: S = P¹(F₅) 全体・stab = PGL(2,5)・非分裂。
- q=4/8/16（char 2）: 分裂ゼロ・PSL = PGL を確認。

## 未実施の延長脚（計算環境障害）

本セッションは計算実行環境の長時間障害により、q ∈ {25,27,29,31,37,41,49}
（k=5、k≤6 は 25/27、k=4 は 29–31）の脚と生ログ file の保存が未完了
（到達済みの q ≤ 23 脚は 63 検査 ALL OK・FAIL 0 で完了）。
同じコードで次で再現・延長できる（q=49 は数分程度）:

```
mkdir -p outputs
for a in "25 4,5,6 100" "27 4,5,6 100" "29 4,5 100" "31 4,5 100" "37 4,5 100" "41 4,5 100" "49 4,5 100"; do
  node w71.js $a >> outputs/w71_output.txt
done
```

定理1–3・系は有限検証に依らない全称記述（proof.md）であり、
延長脚は追加確認であって主張の必要条件ではない。

## 成果物

- proof.md — 定理1–3・補題A–D・系1–2 の全称証明と k=4/k=3 との整合
- w71.js — 検証器（実行: node w71.js <q> <k1,...> [pslWalkQ]）

標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108} の
closure class は全時点 UNKNOWN・verdict 不消費・本実験は 11×11 に触れない。
check.py/build.py は計算環境障害により sandbox に repo 全体が無く未実行（慣例的開示）。
