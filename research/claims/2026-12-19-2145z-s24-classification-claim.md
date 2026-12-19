# Claim: s in {2,4} out-of-domain classification (fast lane s11)

- claim_id: 2026-12-19-2145z-s24-classification-claim
- session: 2026-12-19 ~21:45Z fast lane s11
- status: CLOSED
- opened: 2026-12-19T21:40Z
- scope: K2681 (2040z) s24probe の 130/190 反例 (s=2 全滅 0/67・s=4 は 60/123 のみ
  D = D(T)) の構造分類。K2682 (2130z) の残課題 3「s in {2,4} への拡張」と
  K2681 次回レジューム 2 に該当。SHARP-core の前提 s 偶数 >= 6 の下界を
  「計算的支持」から「s=2 全域失敗の定理化 + s=4 の分割特徴づけ」へ昇格する。
- approach (着手方針):
  (a) s=2 (k=2): K2671 定理 k2map により D(t) = x1+x2-h1+h2 が
      t in (1, sqrt(3)) で既知。s=2 レジームは t in (1, cot(pi/5)) ⊂ (1, sqrt(3))。
      T± 構成の box の閉形式 D(T) = M(1+g2~) (g2~ = cos(beta_2)+sin(beta_2),
      beta_2 = 2phi-e = pi/2-2e) を導出し、D(T) - D = M(1-sin2phi+cos2phi) > 0
      (sin2phi-cos2phi < 1 on 2phi in (2pi/5, pi/2)) を厳密証明する予定。
      s=2 全スポットで SHARP-core が失敗し D 勝者が k2map の集合になることの
      全称定理化 [PROVED] (K2671 に還元)。
  (b) s=4 (k=3): 14 点・C(14,5)=2002 の全列挙は軽量。B <= 60 (または Farey)
      census で D < D(T) の beater 集合を全数抽出し、(type, rung) シグネチャで
      分類。beater 族の box 閉形式を導出し、D = D(T) ⟺ t >= t* 型の分割則の
      交叉点 t* を多項式根として特定 (Sturm 分離) する予定。
  (c) 可能なら s=4 の t >= t* 側で D >= D(T) のケース木証明 (C0/C5a/C5b 型・
      k=3 は rung 0..3 のみで場合数が小さい)。
  (d) 機械検証: BigInt 全列挙 vs WD_core・s=2 恒等式の厳密有理数チェック・
      決定性 2 回バイト一致・既存 s24probe 190 spot との全一致。
- kind: proof (hand, K2671 reduction) + computation (census) + machine verification
- relation: K2681 (s24probe データ・s>=6 緩和の補完), K2682 (残課題 3),
  K2671 (k2map: s=2 側の D(t) 全称既知), K2680 (SHARP-core 本体・T± 構成)
- artifacts (確定時):
  - research/experiments/s24-classify-2145z-20261219/ (kit)
  - research/knowledge/items/K2683-s24-classification.md (仮)
  - research/log/2026-12-19-s24-classify-2145z.md
- constraints: repo checkout なし (check.py/build.py 未実施・慣例開示)。
  PC 到達不可 (scheduled task)。11x11 空盤 UNKNOWN 不変・verdicts 不消費。
  並走検知: push 直前必ず main 再取得。K 番号は push 直前に main で再確認。

- closed: 2026-12-19T22:05Z
- result (closure):
  - 定理 S2-univ [PROVED] (K2684): approach (a) を完了。K2671 k2walk
    certificate 領域 A 第 1 部分区間 (1, t* ≈ 1.4078823098) が s=2
    ドメイン (1, cot(π/5) ≈ 1.3763819205) を包含 (cot²(π/5)·10⁹ ∈
    (1894427190, 1894427191) < t*²·10⁹ = 1982132598 の整数比較)。
    すべての s=2 spot で D = x₁+x₂−h₁+h₂ = 2Mcosφ(sin3φ−cos3φ)、
    達成集合ちょうど 2 つ (q0 族 + y 鏡像、winners_D {0,2,4,6,8}/
    {1,3,5,7,9} の model index 対応を座標符号恒等式で証明)、
    box(T±) = M(1+sin4φ−cos4φ) = D(T) (手証明)、
    D(T)−D = 2A(A−B)·N^(k−1) > 0。SHARP-core の s=2 全域失敗が
    全称定理化され、K2683 の s=2 行が [COMPUTED] → [PROVED] に昇格。
  - approach (d) を B ≤ 600 に拡張実施: 114,680 spot
    (s=2 41,211 / s=4 73,469 = ep>0 36,979 + ep<0 36,490) 全恒等式、
    WD_core vs C(n,5) 全列挙一致、決定性 byte 一致、s24probe 190/190
    (第三実装)。ep>0 ⟺ (A−B)² > 2B² 整数判定。
  - approach (b)(c) (s=4 census + 閉形式) は並走 2135z セッションが
    K2683 として 21:40Z に独立出版済み (本 claim の push 前に検知)。
    3 分類・q0 族閉形式 [PROVED]・第 2 値・minV 不達成を含み、
    本 claim の (b)(c) と実質同一内容。重複を避けるため本セッションの
    出版は s=2 全称化 + B ≤ 600 拡張に絞った。s=4 minimality は
    K2683 と共通の残課題として継続。
  - artifacts: kit research/experiments/s24-s2-universal-2145z-20261219/
    (commits 7b90fc38, 16352bbe)。K 番号は当初仮称 K2683 が
    2135z に使用済みのため K2684 に変更。
  - 開示: 本セッション初期出力の勝者ラベル規約バグ (絶対座標符号 →
    model index 規約) と xcheck 行分解バグは出版前に発見・修正済み
    (kit README・proof §4)。D 値・恒等式・勝者 index 集合は当初から
    正しく、出版済み結果との数値不一致なし。
