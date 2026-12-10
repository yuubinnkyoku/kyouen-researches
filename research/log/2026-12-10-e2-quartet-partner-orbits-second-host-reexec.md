# 2026-12-10 e2-quartet-partner-orbits second-host re-exec (0458z)

長期レーン（n11）。K1957 `e2-quartet-partner-orbits-20261209` の第二ホスト再実行を完了した。
本セッションで4キット目（e2-master-equation-branches → e2-master-validity-criterion →
e2-quartet-master → 本キット）。

## 実行内容

- 原キットのスクリプト `quartet_partner_orbits.js`（sha256 f7898aee…）と入力 `branches_110.txt`
  （sha256 e9935149…）をGitHub正本から再取得し、MANIFEST pin 4/4と一致確認。
- 同一スクリプトを別ホストで2回実行（各 約4分18秒）。
- run1 == run2 == 原出版ログ（72,618 bytes・361行）が**byte-exact一致**。
  sha256 69acc224abbcba4c57de214cc413d2ed447029915f271d08bf91665217ce5a83
  （timing-free出力のため正規化不要。原MANIFEST pinと直接一致、+LF調整不要）。
- TOTAL_OK=1259・TOTAL_BAD=0・RESULT: PASS を両回で再現。

## 意義

- 普遍partner軌道定理（quartet参加全分岐の無限原始partner族、ε^{m_L}クリーン部分軌道議論）の
  機械検証済み構成要素すべてが第二ホスト・第二実装パスで再現された:
  - K1953出版単位U1（67桁）・U2（121桁）のCFからの独立再生成（byte-exact）
  - Q1/Q2中心軌道のk=1..3 partnerとspan桁数アンカーの一致
  - 24新quartet（8中心×k=1..3）の全quartet検証チェーン通過
  - neg(5,4)のpartner集合完全分類（Pell(10)族、4軌道）
  - 8中心のパリティ/3進ウォークbad集合空、4中心のCF超過の正記録
- これでe2系quartet構造系列（K1952 root → K1953 → K1957）の第二ホスト検証が完成。

## 開示

- 11×11空盤の勝敗は **UNKNOWN**。verdicts不消費、WIN/LOSS判定は連鎖所有者専権。
- check.py/build.py未実行（repo checkoutなし・慣例開示）。パソコン到達不可（scheduled task実行）。
- キット: `research/experiments/e2-quartet-partner-orbits-second-host-reexec-0458z-20261210/`
