# 2026-12-25 grid-gside-witness-consume (0845z fastlane)

## セッション概要

- **再採番インシデント**: 仮番号K3247で作業していたが、出版直前の最新main
  再取得で並走0905zセッションがK3247（grid-perphi-order-integrality:
  ORD一様位数公式 + PINT per-φ整除性・08:36Z出版 bcffe515）を出版済みと
  判明。AGENTS.md規約に従い本項をK3248に再採番。内容重複は算術基盤
  B2/B3（予算式・位数公式 = K3247 ORDの帰属・本キットは独立再証明+216
  直接アンカー）のみで、GSIDE/TOPPAIR/MONO/REPAIR/CLASS-INVは重複なし。
  K3247のopenに「PINTのTIGHT witness条件への適用」とあり、本項はまさに
  その方向（g側完全判定式）を独立に実装した形。K3243優先権事件と同一手順
  （着手テーマに近いK itemの本文を出版前に読むべきだった・B3は標準補題
  なので主張の核ではなく基盤扱いで被害なし）。
- 経路: K3246（0840z・C4逆写像）出版後、K3246ログの次候補1位
  「K3244 open『TIGHT witness喪失のg側特徴づけ』とGEN mg≥2条件の統一」と
  3位「衝突クラスでのTIGHT挙動」に同時着手。設計は紙上で先に固まった:
  d_φは常に奇（F_{2^m}^×は奇位数）なので ord(x mod φ^c) = d_φ·2^{⌈log₂c⌉}
  となり、witness条件は「topペア上の保持深さの不等式」に落ちる。
  消費変数 u[φ][r] = v_φ(g_r)・予算 B = 2^{v₂(n_r)}・保持 w = B−u の
  3つ組で書くと、tightnessの判定式は(n, u)だけで完結する。
- 成果物:
  - `research/experiments/grid-gside-witness-consume-0845z-20261225/`
    （検証キット: scripts/grid_gside_witness_consume_verify.py・
    outputs/grid_gside_witness_consume_verify.json+.log・README.md（完全証明書）・
    MANIFEST-sha256・MANIFEST-dependencies.txt）
  - `research/knowledge/items/K3247-grid-gside-witness-consume.md`
  - `research/claims/claim-2026-12-25-0845z-grid-gside-witness-consume.md`
- 検証結果: 5807ケース（core 3728 + ext 2072 + A/B 2 + worked examples 5）
  ALL PASS・fail 0・決定的（byte-identical再実行2回）・stdlibのみ・約0.8秒。
  位数3ルート一致5807・MONO 5326+5327・REPAIR適用2861/2861・位数公式アンカー216。
- 回帰アンカー: K3244センサス完全再現（tight 3193/2607・喪失素数
  2:1632, 3:849, 5:247, 7:78, 11:38, 13:12）・K3246センサス再現
  （191モジュールクラス・6 P_joint衝突）。
- 追加発見:
  - **2-witnessのキャリアは96.8%がφ=x+1**（600 witnessed中553がx+1のみ・
    19が高次φのみ・28が両方）。K3244の「素数2が最も脆く(x+1)-消費に敏感」
    の正体: 2-topペアの第二最大座標はx+1予算ちょうど2^Aなので、
    gが2^{A−1}個消費した時点でx+1 witnessが死ぬ。
  - **全ての素数喪失は消費損失**（構造損失なし・REPAIR定理で候補集合が
    常に非空）。素数2の修復コスト分布 {1:481, 2:544, 3:257, 4:243, ...}・
    奇素数は1-2単位。2856喪失インスタンス全て修復適用確認済み。
  - **tightnessは加群不変量でない**: 192モジュールクラス中103が複数nに
    跨り、52クラスでtightnessがnによって変わる（ordは常に類不変量）。

## 技術メモ（再発防止・次セッション向け）

- **d_φは常に奇**: F_{2^m}^×の位数は2^m−1（奇）なので既約多項式の根の
  位数に2の因子は入らない。これがK3244 TIGHTのp=2条件にd_φ補正項が
  なかった理由の正式な説明。
- **予算式 v_φ(x^n+1) = 2^{v₂(n)}**: Φ_{2e} = Φ_e² (mod 2) から
  x^n+1 = ∏_{e | odd(n)} Φ_e^{2^{v₂(n)}}。factor_xn1のfac値と一致するので
  キットのbudget_anchorとして機能する。
- **位数3ルート**: pairwise cof（POI）・ann閉形式（PAT/K3239）・
  uのみg側予測（φ | gcd(cof_r,cof_s) ⟺ B>0両側 かつ min(w)≥1で
  重複度はmin(w)）。3つが全ケースで一致するとGSIDE実装の独立性が保証される。
- **REPAIR候補の標準候補**: p=2はx+1（d=1は全nで候補）・奇素数pは
  Φ_{p^{E_p}}の既約因数（根は位数ちょうどp^{E_p}）。プール内に必ず存在。
- **K3246 A/Bはペア順位割り当てのデモに最適**: 同一加群類で
  ペア順位ベクトルが(3,1,1) vs (1,3,1)と変わる。P_joint多重13グループ・
  ペア順位多重62グループ（割り当て曖昧性はP_joint超過）。
- K3246 kitの算術コア継承でcore 3728/ext 2072は自動再現される。
  ce/weケースはcoreと重複しうるので、K3244比較可能なセンサスは
  core+extのみで数えること（タグ分離）。

## 次の候補（K3249以降・優先度順）

- 高次φのみが2-witnessを運ぶ19ケースの解剖（x+1消費後の高次φ救済条件）。
- K3246残open: at-riskクラス内P_joint衝突の完全特徴づけ
  （どの(cs, k)なら割り当て替えが実現可能か・n_r制約下の実現可能性）。
- K3245残open: SPL分裂の標準性・全x同変分裂の分類。
- q点版・固定幅へのGSIDE/MONO/REPAIR移植（odd qでは予算式B2が変形）。
- MONOの量子化（消費1単位あたりのord/mg変化の統計）。

## エピステミック状態

- 11×11空盤UNKNOWN不変・verdicts不消費・check.py/build.py未実施
  （repo checkoutなし・慣例開示）。
- 並走セッション（n11長期レーン）は出版直前の最新main再取得で回避確認。
