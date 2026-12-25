# claim 2026-12-25 1705z: slack-symmetry-ext

- **status: CLOSED**
- session: 2026-12-25 1705z fastlane
- lane: 円整数論（K2563 次課題2・K2569 対称性強制予想の q0 拡張センサスと c/d 分枝補題の攻撃）

## claim

K2569 の予想する三分枝（非対称 ⟹ slack ≥ 6、slack ≤ 4 ⟹ 対称、c/d ⟹ slack ≥ 4）を拡張センサスで検証する:

1. L4（slack ≥ 0）の拡張帯での確認
2. K2569 の三分枝（非対称 ⟹ slack ≥ 6、slack ≤ 4 ⟹ 対称、c/d ⟹ slack ≥ 4）を拡張センサスで検証
3. slack ≥ 6 の非対称最小の構造（w0 依存性）の記録
4. 反例が見つかった場合の c/d 低 slack 類の構造解析
   （type c/d ⟹ ndiagMin ≤ 2n−8 の証明ルートの候補特定）

並走注意: 自 claim 以降に emxen/grid 系の push があるため、
反映前に最新 main を取り直す。slack レーンは 2026-12-18 の
case3-q46-winner 以降未着手。

## 結果（CLOSE 時点）

- **K2569 奇数側予想は反証確定**（三分枝のうち 1・2 が偽）:
  拡張帯（1e6 < M ≤ 4e6 × q0=3..49）に非対称 slack ≤ 4 が 88 類、
  最小 slack 0。最小反例 M=3265445 = 5·17·41·937・q0=11・w0=(2,5)・
  5 点・ncut5=198・ndiagMin=392・slack 0・非対称（中心 (2/11,5/11) を
  固定する格子鏡映は存在しない）。88 類は 11 個の (M, q0) 完備
  オービットに完全分類。独立検証器（別アルゴリズム）で 632/632 PASS・
  88/88 PASS・決定性 3 回 byte-identical・q0=37 witness 交叉照合一致。
- **分枝 3（c/d ⟹ slack ≥ 4）は拡張帯でも反例なし**（168,324 c/d 類・
  最小 slack 4・M=2679421・q0=5）。有限観測のまま。
- **L4（slack ≥ 0）は 622,388 奇数類で違反 0**（出版支持の 5 倍）。
- **witness との交差 0**: 「最適類 ⟹ slack ≥ 4」（−3 問題の残る経路）
  は無傷。K2563 次課題2 の構造ルート (i) は閉鎖、直接証明のみ残る。
- **K2569 偶数側予想も反証確定**（同セッションの偶数 M 拡張走査・
  M ≤ 4e6・q0=3..49・505,864 類・出版帯 99,136 類は完全再現）:
  非対称偶数 slack ≤ 4 が 32 類（4 完備オービット）。最小反例
  M=3272650 = 2·5²·29·37·61・q0=9・slack 0・size 8・非対称。
  ほか M=3036370（q0=11・slack 0・size 5）・M=1596130・2785450
  （q0=11・slack 4）。独立検証 200/200 PASS（非対称 32/32 PASS）。
  副次: 偶数 L4 違反 12 → 40（すべて a/b 対称のまま）・a/b が
  偶数で初めて slack 0/2 に到達・偶数 c/d 最小 slack 8
  （M=2605114・q0=5）。K2569 は奇数側・偶数側とも反証確定。

## 成果物（反映済み）

- kit: research/experiments/slack-symmetry-ext-1705z-20261225/
  （README・census_slack_ext.js・census_even_ext.js・verify_counter.js・
  selftest_metrics.js・census-summary.json・census-details.jsonl・
  census-cdlow.jsonl・verify-counter.jsonl・census-even-summary.json・
  census-even-details.jsonl・census-even-cdlow.jsonl・
  verify-counter-even.jsonl・MANIFEST-sha256）
- K item: K3270（新規・K2569 反証の記録）
- K2569 status → refuted・K2563 に K3270 relation と次課題2 更新・
  K2567 に K2569 note 更新
- log: research/log/log-2026-12-25-slack-symmetry-ext-1705z.md
