# oddq-zkill-oddcase-2210z-20261223 — C'(z-kill) 奇数サイズ全称証明・単一行 kill 完全特徴付け

奇素数 q ノルム模型（W(3,q)、σ = Coxeter トーラス）の高速レーン成果キット。

## 主結果（全称・証明つき）

1. **Theorem OK（奇数サイズの全称 kill）**: 任意の奇素数 q と、空でない
   混合ペア集合 S で |S| が奇数かつ S ≠ 全ペアのとき、任意の
   P* ∉ S に対して行 j* = τ^{−1}(P*) が S を単独で kill する。
   よって **C'(z-kill) は |S| 奇数のすべての真の S で全称的に成立**。
   kill する行はちょうど h − |S| 本（{j : τ_j ∉ S}）。
2. **Theorem SK（単一行 kill の完全特徴付け）**: 非対称行 j が
   単独で S を kill する ⟺ |S| 奇数かつ τ_j ∉ S。裏を返せば、
   偶数 |S| の S は単一行では絶対に kill されない。
3. **d 奇数の一行証明**: χ_{GF(q²)}(τ²) = τ^{q²−1} = −1（τ ∈ K⁻）。
   類対 {i, d−i} は Z_{q+1} を分割（ペア構造の整合）。
4. **K3078 の single/multi 帰属の訂正**: 2015z/2115z の
   「単一行 kill 2^h − 2 / multi は全ペアのみ」は vset 基準の
   誤解釈。正しくは single = 2^{h−1} − [h 奇数]、
   multi = 偶数サイズの S と全ペア。killed_all 判定には影響しない
   （DFS 本体は正しく、census 交差検証とも一致）。

C' はこれにより「偶数サイズの S（真の S と全ペア）」= C'_even に
帰着された。|S| = 2 の 2 行 kill のケース分類（SS/ST/TS/TT、
q = 7, 11, 13 全列挙）は付録的に同梱（even_kill_analysis.py）。

証明: `notes/odd-kill-proof.md`（既証明成分のみで組み立て:
K3071 Lem 2.1/2.2/Cor 2.4/Thm 2.3、K3077 Theorem S/SZ、K3052 Thm B）。

## 再現コマンド

```sh
cd scripts
python3 verify_odd_kill.py 3 5 7 11 13 17 19 23 29 31   # K1-K6 全 PASS（約2.5分）
python3 even_kill_analysis.py                            # |S|=2 の 2 行 kill 分類
```

- `verify_odd_kill.py`: K1（d 奇数・類対分割・τ^{q²} = −τ）、
  K2（τ 全単射・接線類 = τ_j の類対）、K3（Lemma R 行形式）、
  K4（奇数 kill 機構、q=31 で 262144 検査）、K5（Theorem SK の
  総当たり照合、|S| ≤ 4 全 q + q ≤ 13 全 S + サンプル）、
  K6（single/multi 訂正カウント、q ≤ 23 全列挙・29/31 導出+サンプル）。
- 結果: `outputs/odd_kill.json`、ログ: `outputs/odd_kill_run.log`。
- 依存（同梱）: oddq_norm_model.py、oddq_norm_model_fast.py、
  oddq_census_q19.py（2015z キットと同一の模型構築コード）。
