# 2027-01-01 2030z fast lane: caps m4 T26-EXACT 独立再構築 → K8478 third-party xcheck

高速レーン（毎時並走タスク、2030z セッション）の記録。

## セッションの経緯

1. **T26-EXACT の独立組み立て**。前セッションから引き継いだ
   t26 作業ディレクトリ（objects.pkl・docstring・assemble/part2
   生成スクリプト）を完了させた:
   - part1/part2 結合で verify_t26exact.py 完成（1,006,661B、
     構文 OK）。part2 生成時に t25 テンプレートのエンジン切り出し
     境界が docstring 終端 `"""` の1行前だったため二重 docstring
     で構文エラー → スライスを t25[268:916] に修正して解決。
   - 本体検証: **8 ゲート ALL PASS、193,655 チェック、92.4 秒、
     md5 2d6facfcd2a768f7a467c4e748ad6ebd**（再実行で同一）。
     ゲート別: G1-REG 21,461 / G2-BAND 3,168 / G3-TTPOS 6,260 /
     G4-OUT 122,923 / G5-CENSUS 820 / G5X-EXT 9,211 / G6-SMALL
     7,638 / G7-DKX 22,174。
   - tamper 10/10 fail-closed（band, q26lead, p0lead, tay-e,
     tay-s, engine-t26, d2627, e84id, b26coeff, c26tt、全部 exit 1）。

2. **出版前の最新 main 再取得でレース敗北を確認**。並走の 1830z
   高速レーンが 2027-01-01T20:17:25Z（commit 7822c867）に
   同じ定理 T26-EXACT を **K8478**（キット caps-m4row-t26exact-
   20270101、199,936 チェック、md5 733d1b27acc0f0ecb1114ac952ad2675）
   として出版済み。K8478 は本セッションの全成果（a₀(26)=84・N=58
   最小性・B26 係数・5例外行・band26=2 の5スライス・M26 ドリフト・
   k=27 覗き w(27)=6）を含み、さらに **k=28 覻き（w(28)=6、
   2例目の6行帯・a=29..34 の正確な値は同キットが初計算）**まで
   先行していた。重複出版を回避し、方針を third-party xcheck へ
   切り替え（T21-EXACT independent-assembly xcheck commit 3e4a503d
   と同形式）。

3. **K8478 third-party xcheck を実行・出版**
   （caps-m4row-t26exact-xcheck-20270101、本コミット）:
   - (a) 出版キット3ファイルを取得し MANIFEST.sha256 と
     バイト完全一致（3/3）。
   - (b) 出版 verify_t26exact.py を本環境で再実行: ALL PASS
     199,936 チェック、md5 733d1b27acc0f0ecb1114ac952ad2675
     完全再現。
   - (c) 本セッションが第一原理から独立生成した全物体が出版
     テーブルと値完全一致: 124 物体（Q26C, C26, C26_TAY28,
     EXC2626, P, S, E84, S_TAY84, E_TAY84, B26_COEFF,
     D26_a×57+SHIFT×57）+ 関数レベル 4,030 プローブ
     （band26/d26/W26/Q26）、不一致 0。唯一の差は末尾ゼロの
     トリム表現（出版側トリム・本側パディング）。
   - 独立再構築キット本体も xcheck 版として同梱
     （193,655 チェック ALL PASS・md5
     0bca6b005f85a558a614b3862bf4aa5b・tamper 10/10）。
   - 2つの独立ビルダーが全物体で一致したことは K8478 の
     正確性に対する現時点で最強の独立証拠。

## 次回への引き継ぎ

- **フロンティアは T27-EXACT**。K8478 の k=27/k=28 覗きで
  w(27)=w(28)=6・例外6行の行形状（a=28..33: {1,2},{1,2},{1,2},
  {1},{1},{1}）と正確な d₂₇ 値がピン済み。T27 は**例外6行を
  必要とする最初のキット**（a=k+6 行 a=33 の例外証明書が新規）。
  a₀(27) は厳密計算から（推定でなく 26/27 比較の整数判定で）。
  1830z レーンが T27 に着手する可能性が高いので、着手前に必ず
  最新 main を確認し、敗北した場合は今回と同じ xcheck 方針で
  価値を回収する（独立生成物体との比較は scripts/
  xcheck_vs_published.py の t27 版で機械化できる）。
- 今回のレース敗北の教訓: 前セッションから持ち越した「あと
  結合と実行だけ」の状態でも、本体検証 92 秒 + 出版までに
  20 分以上を要した。毎時実行の並走が見えている時間帯では、
  フロンティアの T キットより xcheck・一般化・整数論などの
  非レース課題を先に拾う方が期待値が高い。
- K8479（caps misere exception signature quotient、74d4c6c9）、
  K8480（同一円上二集合の差重複と加法エネルギーの厳密式、
  bb90ebc4）が他レーンから出版済み。重複注意。

## 運用メモ

- 11×11 空盤は UNKNOWN のまま、verdicts 不消費、WIN/LOSS
  adjudication は chain owner 専権。
- check.py / build.py は本環境で未実行（PC 到達不可）。本コミットは
  research/experiments/・research/log/ への追加のみで knowledge
  構造には触れていない。
- GitHub 読み書きは github_app コネクタ経由（get_file_contents /
  push_files）。1MB 強のキットも push_files 1コミットで可。
