# w37-ai-scouting-round3-20261226

Round 3 の opencode Muse 探索記録。確定した K3310–K3312 とは区別する。

## 実行

モデル: `opencode/muse-ember-1.1-free#max`。

- 1回目は `--format default`、300.45秒でタイムアウト。stdout 0。モデルは
  `interview_submit_state` ツール呼び出し中だった。
- 同じセッションを no-tools の deliverable 指示で `--format json` 再開し、
  150.43秒・exit0・3,876 output tokens。生NDJSON `muse_continue1.raw.txt`、
  抽出回答 `muse_continue1.answer.md`、meta、assessment、prompt類を保存。
- 合計 wall 450.88秒、実質1回の brainstorm。スクリプトは評価していない。

## 内容と評価

Muse は7ルートを列挙したが、最上位の具体的提案 **Pilot 1「素数位数対称の
m4拡張 S⊃Y0」** は root が先に独立に実行し、K3311で全14クラス解なしと確定済み。
Pilot 2 の a=8 trade は未実行・低確率。Pilot 3 cyclotomic F49 は創作 ansatz。
Pilot 5 の LN d=3 接断面は q=3 から重い未実行案、Pilot 6/7 は棄却推奨。
Q9.1への採用可能な新経路は今回もなし。

重要な文献整理:
- arXiv:1908.08886 の LN 構成は極大(直線)側 hemisystem。d=2,q=7 で
  Ω3(7)=PSL2(7) 不変32個。root の psl2-hemisystem が独立再現し、点側m4は0と確認。
- arXiv:1509.00550 FMX は q≡3 mod4 の (q−1)/2-ovoid of Q(4,q)。q=7では m=3
  （150点）。Q点m4の存在自体は Cossidente–Penttila/BLT 由来で既知。本roundの
  K3310の新規性は「Singer/GSp軌道外の新射影軌道」であり、初存在ではない。
- q=7のQ点m2は文献表で未決。固定Y0(K2903)はQ点2-ovoidの明示例で、K1717等が
  文脈。FMX 3-ovoid と ovoidの和/差からm2/m4を作る案は線ごとの重なりが
  一定になる場合のみで、Muse自身の評価でも未実行・条件付き。
- orbit計数・level2・Q9.1不変アンサツ等の既知死路は再提案されても不採用。

## 実用的な結論

Muse round3 の提案で新たに実行価値が残ったのは、LN d=3 接断面の小qパイロットと
a=8 tradeの対称性固定程度。本roundの実前進は root の軌道商MILPが偶然見つけた
**新規な対称m4 cover 4軌道**と、その非分割性・Singer3型との厳密分離、Y0包含の
全数否定、および LN構成の独立実装から来た。Museの文章を証拠にしない。
