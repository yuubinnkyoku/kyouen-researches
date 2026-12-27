#!/usr/bin/env node
// verify_z13_y2.js - K3485 (2トークン残余ゲーム z=13・y=2境界切片) 独立検証器
//
// すべて決定的。node verify_z13_y2.js で output/audit.json を書き出す。
//
// コンポーネント:
//  1. 正準化直接再帰 vs 閉形式        : x in [2,60], R in [0,x+40]
//  2. 順序保持直接再帰 vs 閉形式      : x in [2,40], R in [0,x+25]
//  2b. 入れ替え開始 (2,x) の対称性    : x in [2,20], R in [0,x+25]
//  3. B/C子アンカー vs K1017/K1019   : x in [2,40], R in [0,x+38]
//  4. A/B/C署名帯 (被覆・実値・mex・Theorem T): x in [2,1500], R in [1,x+15]
//  5. 高さのみ縮約                   : x in [2,1000], R in [0,14]
//  6. 一般tail                       : x in [2,10000], R in [x+16,x+19]
//  7. Theorem T 偶奇上界グリッド      : x in [2,2500], R in [0,x+24]
//  8. 固定seed散点                   : 25,000点, x in [2,3000], R in [1,x+100]
//
// 由来: 2026-12-26 セッションは lightweight 実行環境でネイティブ実行が不能だったため、
// 本ロジックと同一の計算をサンドボックスTSランタイムで2秒/ブロックのチャンクに分割実行した
// (合計 4,428,403 照合・不一致0、署名帯 x in [2,500] は二重実行で同一結果 132,734)。
// 出版 audit.json はその集計。本スクリプトは同一ロジックの単一ファイル再構成であり、
// ネイティブ再実行は決定的で同一の計数を返す (散点LCGは IEEE-754 倍精度演算をそのまま
// 用い、JSランタイム間で再現する)。
'use strict';
var fs = require('fs');
var path = require('path');

function inSet(r, s) { return s.indexOf(r) >= 0; }

// ===== K1017 (z=13, y=1): B子の全称公式 =====
function T13(x, r) {
  if (x === 1) return r === 1;
  if (x === 15) return r >= 1 && r <= 29 && r % 2 === 1;
  if (x <= 14) { var top = x % 2 === 0 ? x + 1 : x; return r >= 1 && r <= top && r % 2 === 1; }
  return inSet(r, [1, 3, 5, 7, 9, 11, 13, 15]);
}
function P13(x, r) {
  if (x % 2 === 0) {
    if (x <= 12) return r >= x + 2;
    if (x === 14) return r === 14 || r >= 16;
    return r === 14 || (r % 2 === 1 && 17 <= r && r <= x + 14) || r >= x + 15;
  }
  if (x <= 11) return false;
  if (x === 13 || x === 15) return r === 14;
  return r === 14 || (r % 2 === 1 && 17 <= r && r <= x + 14);
}
function z13y1(x, r) { if (r === 0) return 0; if (T13(x, r)) return 2; return P13(x, r) ? 1 : 0; }

// ===== K1019 (z=12, y=2): C子の全称公式 =====
function T122(x, r) {
  if (x === 2) return r === 1 || r === 3;
  if (x <= 4) return inSet(r, [1, 3, 5]);
  if (x <= 6) return inSet(r, [1, 3, 5, 7]);
  if (x <= 8) return inSet(r, [1, 3, 5, 7, 9]);
  if (x === 9) return inSet(r, [1, 3, 5, 7, 9, 11]);
  if (x === 10) return inSet(r, [1, 3, 5, 7, 9, 11, 13]);
  if (x === 11 || x === 13 || x === 14) return inSet(r, [1, 3, 5, 7, 9, 11]);
  if (x === 12) return inSet(r, [1, 3, 5, 7, 9, 11, 15]);
  if (x === 15) return inSet(r, [1, 3, 5, 7, 9, 11]) || (17 <= r && r <= 29 && r % 2 === 1);
  return inSet(r, [1, 3, 5, 7, 9, 11, 17]);
}
function P122(x, r) {
  if (x % 2 === 0 && x <= 10) return false;
  if (x === 3 || x === 5 || x === 7 || x === 9) return r >= x + 3;
  if (x === 11) return r === 13 || r >= 15;
  if (x === 12) return r === 13;
  if (x === 13) return r === 13 || r >= 15;
  if (x === 14) return r === 13 || r === 15;
  if (x >= 15 && x % 2 === 1) return (r === 13 || r === 15) || (r % 2 === 0 && 18 <= r && r <= x + 13) || r >= x + 15;
  return r === 13 || r === 15 || (r % 2 === 0 && 18 <= r && r <= x + 14);
}
function z12y2(x, r) { if (r === 0) return 0; if (T122(x, r)) return 2; return P122(x, r) ? 1 : 0; }

// ===== K3485 候補 (z=13, y=2) =====
function candT(x, r) {
  if (x === 2) return r === 1 || r === 3;
  if (x <= 4) return inSet(r, [1, 3, 5]);
  if (x <= 6) return inSet(r, [1, 3, 5, 7]);
  if (x <= 8) return inSet(r, [1, 3, 5, 7, 9]);
  if (x <= 10) return inSet(r, [1, 3, 5, 7, 9, 11]);
  if (x === 11) return inSet(r, [1, 3, 5, 7, 9, 11, 13, 15]);
  if (x <= 14) return inSet(r, [1, 3, 5, 7, 9, 11, 13]);
  if (x === 15) return inSet(r, [1, 3, 5, 7, 9, 11, 13, 17]);
  if (x === 16) return (1 <= r && r <= 13 && r % 2 === 1) || (17 <= r && r <= 31 && r % 2 === 1);
  return inSet(r, [1, 3, 5, 7, 9, 11, 13, 17]);
}
function candP(x, r) {
  if (x % 2 === 0 && x <= 10) return false;
  if (x === 3 || x === 5 || x === 7 || x === 9) return r >= x + 3;
  if (x === 11) return r === 14 || r === 16 || r >= 17;
  if (x === 12) return r === 14;
  if (x === 13) return r === 14 || r === 16 || r >= 17;
  if (x === 14) return r === 14 || r === 16;
  if (x === 15) return r === 14 || r === 16 || r >= 18;
  if (x === 16) return r === 14 || r === 16;
  if (x % 2 === 1) return (r === 14 || r === 16) || (r % 2 === 1 && 19 <= r && r <= x + 16) || r >= x + 17;
  return r === 14 || r === 16 || (r % 2 === 1 && 19 <= r && r <= x + 16);
}
function cand(x, R) { if (R === 0) return 0; if (candT(x, R)) return 2; return candP(x, R) ? 1 : 0; }

// ===== 単一トークンゲーム S(v,z,R) (K0832 高さのみ縮約の被験体) =====
// R=0 -> 0; v>1: 選択肢 S(v-1,z,R-1); v==1: 除去の選択肢値0 (空状態は値0); z>=1: 選択肢 1 ^ S(v,z-1,R-1)
var sMemo = new Int8Array(260000).fill(-1);
function S(v, z, R) {
  if (R === 0) return 0;
  var k = (v * 16 + z) * 16 + R;
  if (sMemo[k] >= 0) return sMemo[k];
  var opts = [false, false, false, false];
  if (v > 1) opts[S(v - 1, z, R - 1)] = true; else opts[0] = true;
  if (z >= 1) opts[1 ^ S(v, z - 1, R - 1)] = true;
  var m = 0; while (opts[m]) m++;
  sMemo[k] = m; return m;
}

// ===== 正準化直接再帰: トークン多重集合を降順に正準化 =====
// 状態 (a,b;z): a>=b>=1 は2トークン、(a,0) は1トークン、(0,0) は空。
// トークン手は toggle なし、z手の選択肢は 1^子。
var cMemo = new Int8Array(500000).fill(-1);
function Hc(a, b, z, R) {
  if (R === 0) return 0;
  var k = ((a * 4 + b) * 16 + z) * 128 + R;
  if (cMemo[k] >= 0) return cMemo[k];
  var opts = [false, false, false, false];
  if (b >= 1) {
    if (a > 1) { var c = a - 1; if (c >= b) opts[Hc(c, b, z, R - 1)] = true; else opts[Hc(b, c, z, R - 1)] = true; }
    else opts[Hc(1, 0, z + 1, R - 1)] = true; // (1,1): 1つ除去して残り1
    if (b > 1) opts[Hc(a, b - 1, z, R - 1)] = true;
    else if (a > 1) opts[Hc(a, 0, z + 1, R - 1)] = true; // b==1 を除去
  } else if (a >= 1) {
    if (a > 1) opts[Hc(a - 1, 0, z, R - 1)] = true;
    else opts[Hc(0, 0, z + 1, R - 1)] = true;
  }
  if (z >= 1) opts[1 ^ Hc(a, b, z - 1, R - 1)] = true;
  var m = 0; while (opts[m]) m++;
  cMemo[k] = m; return m;
}

// ===== 順序保持直接再帰: トークン順序を保持し正準化しない =====
var oMemo = new Int8Array(5600000).fill(-1);
function Ho(a, b, z, R) {
  if (R === 0) return 0;
  var k = ((a * 64 + b) * 16 + z) * 128 + R;
  if (oMemo[k] >= 0) return oMemo[k];
  var opts = [false, false, false, false];
  if (a > 0 && b > 0) {
    if (a > 1) opts[Ho(a - 1, b, z, R - 1)] = true; else opts[Ho(0, b, z + 1, R - 1)] = true;
    if (b > 1) opts[Ho(a, b - 1, z, R - 1)] = true; else opts[Ho(a, 0, z + 1, R - 1)] = true;
  } else if (a > 0 || b > 0) {
    var v = a > 0 ? a : b;
    if (v > 1) opts[Ho(v - 1, 0, z, R - 1)] = true; else opts[Ho(0, 0, z + 1, R - 1)] = true;
  }
  if (z >= 1) opts[1 ^ Ho(a, b, z - 1, R - 1)] = true;
  var m = 0; while (opts[m]) m++;
  oMemo[k] = m; return m;
}

// ===== A/B/C署名 =====
function abcSig(x, R) {
  var r = R - 1;
  var s = new Set();
  if (x === 2) s.add(z13y1(2, r));
  else { s.add(cand(x - 1, r)); s.add(z13y1(x, r)); }
  s.add(1 ^ z12y2(x, r));
  return Array.from(s).sort(function (p, q) { return p - q; }).join('');
}
function mexSig(sig) { var m = 0; while (sig.indexOf(String(m)) >= 0) m++; return m; }

// ===== 監査 =====
function auditCanonical() {
  var checks = 0, fails = 0, first = [];
  for (var x = 2; x <= 60; x++) for (var R = 0; R <= x + 40; R++) {
    var v = Hc(x, 2, 13, R), w = cand(x, R);
    checks++; if (v !== w) { fails++; if (first.length < 8) first.push(x + ',' + R + ':' + v + '/' + w); }
  }
  return { name: 'canonical_direct_recursion_vs_closed_form', scope: 'x in [2,60], R in [0,x+40]', checks: checks, fails: fails, first_failures: first };
}
function auditOrdered() {
  var checks = 0, fails = 0, first = [];
  for (var x = 2; x <= 40; x++) for (var R = 0; R <= x + 25; R++) {
    var v = Ho(x, 2, 13, R), w = cand(x, R);
    checks++; if (v !== w) { fails++; if (first.length < 8) first.push('ord ' + x + ',' + R + ':' + v + '/' + w); }
  }
  return { name: 'ordered_direct_recursion_vs_closed_form', scope: 'start (x,2): x in [2,40], R in [0,x+25]', checks: checks, fails: fails, first_failures: first };
}
function auditOrderedSwapped() {
  var checks = 0, fails = 0, first = [];
  for (var x = 2; x <= 20; x++) for (var R = 0; R <= x + 25; R++) {
    var v = Ho(2, x, 13, R), w = cand(x, R);
    checks++; if (v !== w) { fails++; if (first.length < 8) first.push('swap ' + x + ',' + R + ':' + v + '/' + w); }
  }
  return { name: 'ordered_swapped_start_symmetry', scope: 'start (2,x): x in [2,20], R in [0,x+25]', checks: checks, fails: fails, first_failures: first };
}
function auditAnchorB() {
  var checks = 0, fails = 0, first = [];
  for (var x = 2; x <= 40; x++) for (var R = 0; R <= x + 38; R++) {
    var v = Hc(x, 1, 13, R), w = z13y1(x, R);
    checks++; if (v !== w) { fails++; if (first.length < 8) first.push('B ' + x + ',' + R + ':' + v + '/' + w); }
  }
  return { name: 'anchor_B_canonical_vs_K1017', scope: 'x in [2,40], R in [0,x+38], slice (x,1);13', checks: checks, fails: fails, first_failures: first };
}
function auditAnchorC() {
  var checks = 0, fails = 0, first = [];
  for (var x = 2; x <= 40; x++) for (var R = 0; R <= x + 38; R++) {
    var v = Hc(x, 2, 12, R), w = z12y2(x, R);
    checks++; if (v !== w) { fails++; if (first.length < 8) first.push('C ' + x + ',' + R + ':' + v + '/' + w); }
  }
  return { name: 'anchor_C_canonical_vs_K1019', scope: 'x in [2,40], R in [0,x+38], slice (x,2);12', checks: checks, fails: fails, first_failures: first };
}
function auditSigBands() {
  var checks = 0, fails = 0, first = [];
  for (var x = 2; x <= 1500; x++) {
    var curSig = '', curPar = -1, lo = 0, hi = 0, parts = [];
    for (var R = 1; R <= x + 15; R++) {
      var sig = abcSig(x, R), p = R % 2, value = mexSig(sig);
      if (value !== cand(x, R)) { fails++; if (first.length < 5) first.push('mex ' + x + ',' + R); }
      if (p === 1 && (sig.indexOf('2') >= 0 || value > 2)) { fails++; if (first.length < 8) first.push('T-odd ' + x + ',' + R); }
      if (p === 0 && value > 1) { fails++; if (first.length < 8) first.push('T-even ' + x + ',' + R); }
      if (sig === curSig && p === curPar) hi = R;
      else { if (curSig !== '') parts.push({ par: curPar, lo: lo, hi: hi, sig: curSig }); curSig = sig; curPar = p; lo = R; hi = R; }
      checks++;
    }
    parts.push({ par: curPar, lo: lo, hi: hi, sig: curSig });
    var prev = 0, ok = true;
    for (var i = 0; i < parts.length; i++) { if (parts[i].lo !== prev + 1) ok = false; prev = parts[i].hi; }
    if (!ok || prev !== x + 15) { fails++; first.push('bandcov ' + x); }
  }
  return { name: 'abc_signature_bands_coverage_value_mex_theoremT', scope: 'x in [2,1500], R in [1,x+15]', checks: checks, fails: fails, first_failures: first };
}
function auditHeightOnly() {
  var checks = 0, fails = 0, first = [];
  for (var x = 2; x <= 1000; x++) for (var R = 0; R <= 14; R++) {
    var a = S(x + 2, 13, R), b = cand(x, R);
    checks++; if (a !== b) { fails++; if (first.length < 8) first.push(x + ',' + R + ':' + a + '/' + b); }
  }
  return { name: 'height_only_reduction_single_token', scope: 'x in [2,1000], R in [0,14]: cand(x,R) == S(x+2,13,R)', checks: checks, fails: fails, first_failures: first };
}
function auditTail() {
  var checks = 0, fails = 0, first = [];
  for (var x = 2; x <= 10000; x++) for (var R = x + 16; R <= x + 19; R++) {
    checks++; if (cand(x, R) !== (x + 2) % 2) { fails++; if (first.length < 5) first.push(x + ',' + R); }
  }
  return { name: 'general_tail', scope: 'x in [2,10000], R in [x+16,x+19]: cand == (x+2) mod 2', checks: checks, fails: fails, first_failures: first };
}
function auditTheoremT() {
  var checks = 0, fails = 0, first = [];
  for (var x = 2; x <= 2500; x++) for (var R = 0; R <= x + 24; R++) {
    var v = cand(x, R); checks++;
    if (R % 2 === 0 && v > 1) { fails++; if (first.length < 5) first.push('even ' + x + ',' + R + ':' + v); }
    if (R % 2 === 1 && v > 2) { fails++; if (first.length < 5) first.push('odd ' + x + ',' + R + ':' + v); }
  }
  return { name: 'theoremT_parity_grid', scope: 'x in [2,2500], R in [0,x+24]: even R value<=1, odd R value<=2', checks: checks, fails: fails, first_failures: first };
}
function auditScatter() {
  var seed = 123456789;
  function rnd() { seed = (seed * 1103515245 + 12345) % 2147483648; return seed; }
  var checks = 0, fails = 0, first = [];
  for (var i = 0; i < 25000; i++) {
    var x = 2 + (rnd() % 2999), R = 1 + (rnd() % (x + 100));
    var m = mexSig(abcSig(x, R));
    checks++; if (m !== cand(x, R)) { fails++; if (first.length < 8) first.push(x + ',' + R + ':' + m + '/' + cand(x, R)); }
  }
  return { name: 'fixed_seed_abc_scatter', scope: '25000 points, x in [2,3000], R in [1,x+100], LCG seed 123456789 (IEEE-754 double arithmetic)', checks: checks, fails: fails, first_failures: first };
}

function main() {
  var components = [auditCanonical(), auditOrdered(), auditOrderedSwapped(), auditAnchorB(), auditAnchorC(), auditSigBands(), auditHeightOnly(), auditTail(), auditTheoremT(), auditScatter()];
  var total = 0, fails = 0;
  for (var i = 0; i < components.length; i++) { total += components[i].checks; fails += components[i].fails; }
  var out = {
    claim: 'K3485 two-token z13 y2 boundary slice',
    date: '2026-12-26',
    session: '2026-12-26 2100Z fastlane',
    environment: 'originating session ran the identical logic chunked in a sandboxed TS runtime (lightweight env, no native Python/Node); this file is the single-file reassembly for native re-run',
    verdict: { all_pass: fails === 0, total_checks: total, total_fails: fails },
    components: components,
    notes: [
      'R=0 is value 0 by definition and outside the signature-mex method; scatter samples R>=1.',
      'Universality rests on outer induction on x plus the full-R signature band table, not on the finite audits.',
      'During the session an interim re-derived check script had two bugs (single-token removal branch; scatter sampling R=0) that produced spurious fails; the corrected implementations in this file give 0 fails. The candidate closed form was never contradicted.',
      'The signature-band x in [2,500] chunk was executed twice in the originating session with identical results (132734 checks, 0 fails each).'
    ]
  };
  var outDir = path.join(__dirname, 'output');
  fs.mkdirSync(outDir, { recursive: true });
  fs.writeFileSync(path.join(outDir, 'audit.json'), JSON.stringify(out, null, 2) + String.fromCharCode(10));
  console.log('all_pass=' + out.verdict.all_pass + ' total_checks=' + total + ' total_fails=' + fails);
}
main();
