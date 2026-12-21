# 2026-12-15 long lane (staged front) 0720z セッション

## レジューム地点

- HEAD 897b0c6191 (K2387 ROUTEFRONT, 07:15:42Z)。並走レーンが
  K2386 (LTYPE-ACH3)・K2387 (K2384 hybrid会計エラー訂正 + front
  構成 + (G,B) sweep + early-brute最良 2,848,753=5.52% +
  per-pair oracle 2,458,193=4.76%) を出版済み。
- K2387 の次課題 (b) per-position (G,B)適応・(c) staged D点予算が
  mount 不要で本セッションの最優先と判断。
- mount（bank/ledger/df-pn環境）は scheduled task のため到達不可
  → repo 上で完結する証明基盤・会計作業のみ。

## 判断と実施内容

1. K2387 kit (route_front.py) を GitHub から取得しローカルで実行、
   ROUTEFRONT_OK checks=4352376 failures=0・~19.3s/run を完全再現。
2. 新kit stage_front.py を作成: parts A/A5/B/C/D/E は verbatim
   再利用（全出版 pin 再現）、追跡付き walk
   （routed_walk_trace / band_walk_trace: per-eval 累積費用）と
   part F（staged-k 曲線・(G,k) sweep・per-dm2 適応・tightened
   oracle・閉鎖 event census）+ part G（per-(dm2, d²bucket)
   適応）を追加。stdlib のみ・float 不使用・決定論的。
3. 開発中に発見・修正したバグ 2件（item に反映済み）:
   - per_pos_oracle の nonlocal 忘れ（集計が更新されない）
   - F3 の min-over-v 集計バグ（単一 dm2 グループのコストを
     選んでいた）→ 修正後に正しい値を測定。

## 結果（K2388 として出版）

- STAGEFRONT_OK checks=4,719,084 failures=0・3回実行
  byte-identical（run log sha256 74ab8741…・JSON beeca673…・
  stderr 空）・~22.6s/run。
- **CLOSURE-EVENT-CENSUS（新構造事実）**: ONE 側閉鎖の 99.6%
  (56,252/56,463) が event 1（最初の未知側 D 点・平均 5.02 単位）・
  event 5 まで。NONE 側は event 1 で閉鎖不可能・53.2% が
  event 2・87.0% が event 4 まで・裾は event 31。
- **STAGED-K（K2387(c)・否定結果）**: ONE は単調減少で full walk
  (853,848) に届かない（k=1: 1,006,827）。NONE は staged-4 =
  1,010,328 が full walk/brute を下回るが単位予算 (G=24,B=24) =
  850,283 に敗れる。単位予算 B が優越。静的 staged 最良
  2,967,966・early-brute staged G0=24: 2,959,398（出版最良に
  届かない）。
- **PER-DM2-ADAPTIVE（K2387(b)決着）**: 2,761,819 = 5.35%
  （出版最良 2,848,753 を 86,934 下回る）。dm2 は a-priori。
  出版 early-brute 最良を特殊ケースとして含むため ≤ 2,848,753
  が構成的に保証（機械検証済み）。
- **PER-(DM2, D²-BUCKET)-ADAPTIVE（新最良 sound 構成）**:
  2,618,054 = 5.07%（出版最良を 230,699 = 8.1% 下回る）。
  77 グループ（d²バケット 4/8/16/32/64/128/∞）・中央値
  1,265 ペア。
- **STAGED-NORACLE 命題（手証明+機械検証）**: staged/budget の
  per-pair コストは常に min(dm2, u) 以上なので、per-pair oracle
  は拡張族でも published oracle3 = 2,458,193 と厳密に等しい。
  early-brute per-pair oracle 2,369,779 = 4.59%（新下界）。
- **per-position hindsight oracle 2,713,002**: per-dm2 で位置
  レベル適応は 48,817 残すのみ（ほぼ飽和）。per-pair oracle
  （btest 常時）までの残り 159,861。

## エピステミック状態

- **11×11 空盤は UNKNOWN（不変）**。本セッションの全測定は
  229 合成局面（開示済み固定 seed LCG）上の証明会計であり、
  勝敗に関する主張は一切含まない。
- verdicts 不消費。check.py/build.py 未実行（repo checkout なし・
  慣例開示）。mount 到達不可。
- 全構成は sound（未解決ペアは証明書・walk 解決・brute のいずれか
  で解決される）。staged-k の放棄は brute に fallback するため
  健全。

## 次回レジューム

- K2388 次課題 (a) 実 df-pn 局面での (dm2, d²bucket) 表の再
  フィット（mount 必須・K2387(a)/K2384(a)/K2381(a)/K2378(a) と
  統合）。
- (c) NONE 側閉鎖の event 構造を使った両側符号分割 sublist walk
  （ONE 側符号分割の NONE 版・probe 約半減の可能性）の設計と
  測定。mount 不要で進められる場合は次セッションの最優先候補。
- (b)/(d) 残り 159,861 / 248,275 のギャップ構造（d² 以外の
  a-priori ペア特徴・btest 省略可能ペアの特徴）。
- transport lesson: GitHub↔サンドボックスのファイル転送は
  get_file_contents → file_system.write_file / read_file
  （行境界 chunk + sha256 照合）で行う。repo ファイル編集は
  取得→サンドボックス内文字列操作→push_files 直接（転写を
  経由しない）。
