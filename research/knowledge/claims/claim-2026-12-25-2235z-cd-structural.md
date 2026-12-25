# claim 2026-12-25 2235z: cd-structural

- **status: OPEN**
- session: 2026-12-25 2235z fastlane
- lane: 円整数論（K2569 残枝 Lemma CD の証明攻撃・1705z セッションの次課題1の直接継承）

## claim

Lemma CD（type c/d ⟹ slack ≥ 4、⟺ ndiagMin ≤ 2·ncut5−8）の全称証明に
使える構造恒等式の確立と、証明経路の両帯での完全測定:

1. **LEM-UV**: 鏡映型別の u/v 値対称性（c: v = −u 多重集合・d: v = u・
   a: u は σ 不変・b: v は σ 不変）の全称証明と U_full = V_full の
   両帯検証（奇数 214,736・偶数 186,952 類）。
2. **LEM-NDINV**: V_T = U_{σ(T)}・nd(T) = max(U_T, U_{σ(T)}) の全称証明
   と独立全列挙検証。
3. **LEM-3PAIR**: 2 フルペア+1 単点の nd が u 端点のみの 1 次元公式
   で書けることの全称証明。系の 3 ペア経路（minTriple ≤ 2n−8 ⟹
   Lemma CD）の到達率を両帯で完全測定（残りハード類の構造特定）。
4. **LEM-DBLSYM**: 倍化写像の下での鏡映型の遷移（c→a・d→b・b→c・
   a→半整数軸で型付け不可）の全称証明と E 類での機械検証
   （wpp 予言・平行移動整合・型付け）。
5. H2（U_full ≤ 2n−8）棄却の確定記録と span-argmin 経路の両帯測定。

並走注意: 反映前に最新 main を取り直す。K 番号は K3317 を使用
（K3316 まで使用済み・K3317+ の空きを search_commits で確認済み）。
Aut レーン（2100z/2145z）・n11 battery・w37・emxen との衝突は
ファイルパスで分離済み。

## 結果（CLOSE 時に追記）