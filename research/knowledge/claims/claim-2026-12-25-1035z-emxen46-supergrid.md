# claim 2026-12-25 1035z: emxen46-supergrid

- **status: CLOSED**
- session: 2026-12-25 1035z fastlane（第2キット）
- kit: research/experiments/emxen46-supergrid-1035z-20261225/
- K item: K3256-emxen46-supergrid

## claim

K3253/K3254 が残した「E_4×E_6: Aut が S_m×S_n を超えるか」の
候補を、j 依存平行移動 supergroup G_n の構成的発見で確定 YES とし、
所属条件（Σg = 0）と G_6 の位数学（24-cycle 不在）まで決定する。

主要な結果:

1. **G-EMBED（全称）**: 任意 n ≥ 2 で
   π(x,j) = (A(x)⊕g(j), τ(j))（A ∈ GL(2,2)・Σ_j g(j) = 0・τ ∈ S_n）
   は Aut(E_4×E_n) に入る。|G_n| = 6·4^(n−1)·n!。
   機構は E_4 = RM(1,2)（K3254 の n=4 特異性）のアフィン性が
   u 側の g(j) 依存を分離吸収し、v 側は Σg = 0 の偶パリティで
   閉じる点。
2. **G-NEC（全称・n 偶）**: Σg ≠ 0 なら (A,g,τ) は Aut 外。
   (A,g,τ) 族内では Σg = 0 がちょうど所属条件。
3. **Aut(E_4×E_6) ⊋ S_4×S_6**: |G_6| = 4,423,680 ≫ 34,560。
   「Aut が S_m×S_n を超える」最初の確定例。
4. **G-NO24（全称）**: G_6 の最大位数 20・位数 24 の元なし ⟹
   G_6 に 24-cycle なし。共役削減（類代表 11 × A 6 × g 1024 =
   67,584 元の完全位数計算が G_6 全体を尽くす）による。
   full Aut と cyclic 判定は open のまま。

検証: 単一ファイル検証器（stdlibのみ・決定的・約2.0秒・
byte-identical 再実行2回）が 9 checks ALL PASS。
- (4,4): G_4 全 9216 元 Aut 内・AGL(4,2) = 322560（K3254）包含回帰。
- (4,6): τ=id 全 6144 元 Aut 内・必要条件全 18432 組 Aut 外・
  τ≠id サンプル 36,864/36,864 所属・24,576 組不所属・
  類代表完全位数解析（最大 20・24 は 0 個）。
- |G_n| 公式 n=2..8・E_4×E_6 文脈データ
  （dim 7・{0:1,8:15,12:96,16:15,24:1}・最小類 = 列ペア 15）。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo方針）。
- K番号 K3256 は出版時点の最新 main で空き確認
  （search_commits K3256 → 0 件・K3255 は本セッション同時出版）。

## CLOSE

- 出版コミット: 20ebe3f7（8ファイル・1コミット・main）。
- fetch-back 照合: 8/8 byte-exact（remote raw == local raw）。
- 検証: ALL PASS・fail 0・決定的（byte-identical 再実行2回・
  meta.elapsed_sec 以外）・stdlibのみ・約2.0秒。
- K番号 K3256 は出版時点の最新 main で空き確認
  （search_commits K3256 → 0 件・同セッションで K3255 出版直後）。
- Aut(E_4 x E_6) の完全同定と cyclic 判定は open のまま
  （K3256 item の open_questions に記録・次回レジューム課題）。