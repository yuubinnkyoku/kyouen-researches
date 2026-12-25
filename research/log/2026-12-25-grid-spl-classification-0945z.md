# 2026-12-25 0945z fastlane: grid-spl-classification（K3249）

## 発見・判断の経緯

1. **開始時の確認**: 最新 main（67aadfa5・自セッション 0845z の K3248 claim CLOSE
   直後）を取得。今日の experiment ディレクトリ 13 個を確認し、K3245 kit README
   と K item の open_questions を直接読んで、残 open「SPL分裂の標準性:
   x同変分裂の選択独立な特徴づけ・全分裂の分類」を標的とした。
   K3246（衝突クラス）・K3247（ORD/PINT）・K3248（GSIDE/MONO/REPAIR）は
   いずれもこの open に触れていないことを確認済み。

2. **紙上の導出**（実装前にほぼ確定）:
   - 補題 HDIV: H | L が常に成立（u_φ = 第二最大値 ≤ 最大値 = v_φ(L)）。
     これで K[L] = K・Hom(G,K) ≅ K が従う。
   - ここから「セクションの well-defined 条件 L·m = 0 がファイバー μ⁻¹(u) 上で
     自動」が導かれ、**全分裂 = ファイバーそのもの・#splittings = 2^{dim K}**
     という大幅な簡略化が得られた。当初想定していた gcd(L,H) 判定式は
     H | L が常に真なため H = 1（K = 0）に退化し、SPL-UNIQ
     「一意 ⟺ cof_r 対ごとに互いに素」に落ち着いた。
   - SPL-SYM2: 対称ケースの swap 不変セクション存在 ⟺ L | lcm(cof_r: r≥3)
     （ideal(gh_r: r≥3) = ideal(XN1/L') と XN1/L ∈ ideal(XN1/L') ⟺ L | L' の
     整除論）。k=2 で L' = 1 とすれば K3245 センサスの示唆していた no-go
     （swap と両立する分裂構成は不可能）が系として回収される。
   - SPL-FLIP: 同点があるとき tie-break の最小/最大添字が常に異なるセクションを
     与えることを v_φ による φ-unit/非unit の対比で証明（実験 1487/1487 の
     事後の紙証明化）。

3. **実装での2つのバグと修正**（記録として残す）:
   - `dim_of` を deg+1 と書く初歩ミス（dim F₂[x]/(f) = deg f が正しい）。
   - **正規化の単元仮定が偽**: 当初 m₀ = (w/u)⁻¹·m_sel としたが、w/u は
     XN1 と素とは限らない。φ ∤ L での項間キャンセルが v_φ(w) を M_φ 超過
     させうる（実例: (3,3,5) g=(3,3,1) で w = 38·u・38 = x·(x⁴+x+1) は
     Φ₁₅ 因子をもち XN1 と非素）。Bézout 経由の c·w ≡ u (mod XN1)
     （pegcd(w, XN1) = (u, s) の s）に修正。この事実は K3245 の
     「gcd(w, XN1) = u」定理と全く矛盾しない（gcd は M_φ で cap される）が、
     単元正規化という自然な誤ったshortcutの罠として独立に記録する価値がある。
   - SPL-SYM2 の整除の向きの実装ミス（L | L' の判定は pmod(L', L) == 0。
     最初 pmod(L, L') と書いて (2,2) g=1 で sym_pred が反例を出し発見）。
     線形代数ルートとの二重検証が即座に捕まえた。

4. **検証結果**: core 3728 + ext 2072 = 5800 ケース ALL PASS・決定的
   （byte-identical 再実行2回）・約3秒・stdlibのみ。
   回帰アンカー完全一致: L=1 core 221（K3245）・dim K=0 core 1511
   （K3245 mg=0 センサス = mg=0 ⟺ K=0 の交叉検証）。
   K3245 argmax selector の gcd/ann は K3245 が行列検証していなかった
   ext 2072ケースにも拡大確認。

5. **K3245 open question の残課題への接続**: swap 不変セクションの個数
   2^{dim(K ∩ Fix)} の直接閉形式、μ⁻¹(u) のファイバー構造の g 側
   （K3248 GSIDE の消費 u[φ][r]）からの特徴づけ、q点版への移植を
   K item の open_questions に記録した。

## 再採番インシデント（K3249 → K3250）と K3248 重複の観測

- 出版直前の最新 main 再取得で、0910z セッションが **K3249**
  （grid-gen-mg-gside・GEN mg の g 側判定式 GENG と整数表 c_{φ,r} からの
  不変量辞書 TAB・K3245 open「GENのg側特徴づけ」の解決）を出版済みと判明。
  AGENTS.md 規約に従い本キットを **K3250 に再採番**した。
  grid-gen-mg-gside は GEN/加群不変量側であり、本キットの SPL 分裂分類
  （セクション全体 = ファイバー・torsor・一意性判定・対称性判定・tie-break
  分離）とは主張が重複しないことを当該 kit README で確認済み。
- **K3248 番号の重複を観測**: main 上に2つの K3248 item が存在する。
  - K3248-grid-gside-witness-consume（本 0845z セッション・GSIDE/MONO/REPAIR/
    CLASS-INV・出版 13797060 → CLOSE 67aadfa5）
  - K3248-grid-tight-witness-gside（もう一つの 0845z タグセッション・GID/VP/
    W2/WODD/PRUNE/LOSS2・TIGHT witness の g 側特徴づけ）
  私の K3248 出版（13796060・0845z）が先で、相手の kit はそれ以降の main に
  追加されている（本セッション開始時点 09:20Z 頃の experiments 一覧には
  grid-tight-witness-gside が無く、約20分後に現れた）。AGENTS.md の
  「mainに既に存在するK番号は変更しない」に従い、本セッションはどちらの
  K3248 も変更しない。後出版側の grid-tight-witness-gside が再採番するのが
  規約上の整合解だが、相手セッションは恐らく気づいていないため、
  この記録を残して所有者・次回統合時に委ねる。
  なお内容面では両 K3248 は別の主張（GSIDE/MONO/REPAIR/CLASS-INV vs
  GID/VP/W2/WODD/PRUNE/LOSS2）で、数学的な重複は無い。
- 本キットの K item から K3248 を参照する箇所は
  「K3248（grid-gside-witness-consume）」と明示して曖昧性を排除した。

## 環境・運用

- アップグレード済み実行環境。repo checkout なし（11×11 空盤 UNKNOWN 不変・
  verdicts 不消費・check.py/build.py 未実施・慣例開示）。
- push 前に最新 main を再取得して K3250 の空きとパス衝突を確認する。
- 並走セッション（毎時）との競合があれば無理せず記録して次回へ回す。
