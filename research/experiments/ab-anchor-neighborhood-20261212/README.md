# ab-anchor-neighborhood-20261212 — (2,7)@23 アンカー近傍排除: 予算前置完全列挙器とテンプレート補完ラダー

## 位置づけ

m_sat(2,7) ∈ {23, 24}（K2151・下限23は紙証明・上限は@24証人）の残り半分、
**@23 側の hunt** に対する2つの新しい道具と、それが確定した有限結果のキット。

1. **テンプレート補完（template completion）**: 出版済み (2,7)@24 witness の
   14列のうち 11列は高さ23を含まず m=23 でも合法。これらを固定し
   残り位置を自由にした空間「@24 witness の近傍」を**完全に**尽くす。
   もし @23 witness が @24 witness の近傍にあれば、この小空間で発見できる。
2. **予算前置完全列挙器（tmpl_enum.js）**: ペア和予算（K2150 定理A +
   K2151 組分類補題・slack-1 パリティ定理）を**前置フィルタ**として先に解き、
   和が成立する候補だけを幾何検査にかける。DFS エンジン（absearch_t.js・
   分オーダー〜600s不完全）に対し**完全性つきで桁違いに速い**。
3. **z 反転アンカー（anchor-F）**: @24 witness の h→23−h 反転も正当 witness
   （w24_flip.json・全文検査 ok: true）で、合法列が10列とオリジナル（11列）と
   **相補的**。2本のラダーで近傍被覆をほぼ倍に広げた。

## 主結果（すべて有限完全列挙・両述語・タイムアウト0）

**アンカー近傍排除（有限完全列挙の定理）**:

- **anchor-A（published @24 witness・合法11列）**: どの (2,7)@23 witness も
  11合法列のうち **最大8列** しか共有しない。
  - rung-1（固定11・自由{1,10,12}）: UNSAT・**二重独立検証**:
    エンジン完走 2,621 nodes / 5.9s（timeout なし）+ 独立列挙。
    かつ**和側全場合解析**で補完はただ1族
    {{3,11,22},{17,18,21},{20,21,22}}（u=8・slack-1 パリティ適合）と判明、
    6割り当てすべて幾何拒絶（badP=badR=9〜20・述語不一致0）。手検証可能。
  - rung-2（固定10・自由{1,10,12,p}・11変種）: 全 UNSAT。
    和成立候補 1〜43/変種・合計約12秒。
  - rung-3（固定9・自由{1,10,12,p,q}・55変種）: 全 UNSAT。
    和成立候補 7769（最大1091/変種）・割り当て検査 932,280 回・合計約29分。
- **anchor-F（z 反転 witness・合法10列・位置{0,1,3,4,6,7,9,10,12,13}）**:
  どの @23 witness も **最大8列** しか共有しない。
  - rung-1F（固定10・自由{2,5,8,11}）: UNSAT（12候補・288割り当て・0.8s）。
  - rung-2F（固定9・自由{2,5,8,11,p}・10変種）: 全 UNSAT（最大264候補/変種）。

**含意の限定**: これは2アンカー相対の有限結果であり @23 全域 UNSAT ではない。
m_sat(2,7)=24 予想への経験的支持（@23 witness は published witness とその
z 反転の双方の近傍にいない）にとどまる。m_sat(2,7) は未確定のまま。

**陽性対照（必須）**: 同じテンプレート機構を m=24 に向けると
**909 nodes で published witness を正確に再発見**（pc_r24_t.json・
verify_ab.js 全文再検査 ok: true）。UNSAT が機構の欠陥でないことの実証。
エンジンの同 p=0 テンプレート（m=23）は 600s・1.7M nodes・timeout——
列挙器の完全性優位の実測（timeout は証拠に使わない）。

## 方法: なぜ予算前置は強いのか

@23 の和窓は 1..43（W=43）で 3ab=42 本のペア和がすべて distinct 必須
（組分類補題: 2+2 ⟺ ペア和一致）。slack=1 で未使用値 u はただ1つ、偶数
（slack-1 パリティ: u ≡ (3ab+1)(3ab+2)/2 = 946 ≡ 0 mod 2）。
固定列が消費する和を差し引くと、自由列の各三元組の3和は**残り値集合から
しか選べない**。和三元組 ↔ 高さ三元組は全単射（z1=(s1+s2−s3)/2 等）なので、
自由列の和成立候補は「残り値の実現可能3組合せで互いに素・最後に u が1つ
余る」ものに限られ、rung-3 実測で全候補 7769
（素の組合せ C(1771,5)≈10^15 から）——**約11桁の削減**。

幾何検査は各割り当てについて、固定列のみの4点組は @24 witness 検証済みで
自動クリーン、自由列を含む4点組のみ早期退出付きで両述語
（Number Ptolemy + BigInt 有理外心）で検査。全試行で述語不一致0。

## ファイル

- `scripts/absearch_t.js` — absearch3 + ABSEARCH_TEMPLATE（テンプレート対応
  エンジン。テンプレート下の3調整: maskToOpt 初期化順・LAST 固定時
  lookahead の固定列対応・列0 flip WLOG 無効化）。
- `scripts/tmpl_sumcase.js` — rung-1 の和側全場合解析+幾何検査。
- `scripts/tmpl_enum.js` — 汎用テンプレート完全列挙器（和前置+全割り当て
  幾何検査・早期退出・survivor 即停止）。
- `scripts/tmpl_ladder.sh`, `scripts/enum_rung2.sh`, `scripts/enum_rung3.sh`,
  `scripts/enum_rungF2.sh` — 変種掃引ドライバ（rung3/F2 は再開可能:
  既存出力ファイルをスキップ）。
- `scripts/ablib.js`, `scripts/verify_ab.js` — 共有ライブラリ・検証器
  （ab-search-engine-fix キットと同一・self-contained 用に同梱）。
- `output/w24_flip.json` — z 反転 anchor witness（全文検査 ok）。
- `output/pc_r24_t.json` — 陽性対照（m=24・909 nodes で published witness 再発見）。
- `output/tmpl_r27_23.json` — rung-1 エンジン完走 UNSAT（2,621 nodes）。
- `output/tmpl_sumcase.json`, `output/enum_r1.json` — rung-1 独立列挙。
- `output/enum_p*.json`（11）, `output/enum_rung2.log` — rung-2 全変種。
- `output/enum3_*.json`（55）, `output/enum_rung3.log` — rung-3 全変種。
- `output/enumF_r1.json`, `output/enumF2_p*.json`（10）, `output/enum_rungF2.log`
  — anchor-F rung-1F/2F 全変種。
- `output/tmpl_ladder.log` — エンジンラダー記録（p=0 600s timeout で
  列挙器へ置き換えた経緯）。

## 制限と次の一手

- rung-4（自由6・165変種・720割り当て/候補）・rung-3F（自由6・45変種）は
  候補がさらに~10倍増え、本キットの逐次実装では時間超過の見込み。
  次の一手は absearch_t.js に和前置を実装し枝刈りを強化してから、
  または割り当て毎の幾何検査を incremental にして rung-4 を回すこと。
- 別 anchor の発掘（absearch3 seed>0 @ m=24・slack=3）→ 各 anchor に
  同じラダーで被覆を広げる。
- @23 全域 UNSAT（= m_sat(2,7)=24 の確定）には別手段が必要
  （長期レーン・11×11 級の重い探索か、和側の新しい全称構造定理）。
