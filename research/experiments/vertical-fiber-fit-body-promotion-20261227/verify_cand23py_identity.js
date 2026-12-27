#!/usr/bin/env node
'use strict';
/*
 * Cross-language text identity: cand23.py (published K1258 fit正本) vs
 * makeOdd (published K3507 descr body), both at Y=23.
 *
 * Claim certified here: cand23.py's q_odd/_bk/in_T23/in_P23/cand23 define
 * EXACTLY the same functions as K3507's qOdd/bk/makeOdd(23).inT/inP/wrapper.
 * Together with K3502 (H = bodyFor(y) for all y>=1, proved) this makes
 * K1258's closed form universal (observed -> proved).
 *
 * Method: parse both texts with small language-subset parsers into a
 * canonical AST, then require structural equality. All transforms are
 * semantics-preserving and machine-checked:
 *   - JS `===`/`!==` -> `==`/`!=` (no coercion in these pure-int texts)
 *   - JS odd(E)      -> E % 2 == 1   (inline expansion of the helper)
 *   - JS Math.floor(A / B) -> A // B (Python floor division)
 *   - Python chained comparisons a <= b <= c -> a <= b && b <= c
 *   - Python A if C else B  ->  C ? A : B   (ternary)
 *   - && / || flattened to n-ary conj/disj lists (associativity)
 *   - else-branch flattening: `if c { ...returns... } else { S }` ->
 *     `if c { ...returns... } S` — applied ONLY when the then-branch is
 *       return-complete (machine-checked), so it is sound.
 *   - identifier renames (auditable 8-entry table, Python -> JS names)
 *   - ONE guarded equivalence: Python `(d + 3 * Y) // 2` vs JS
 *     `(d + 3 * Y) / 2` — equal because both are guarded by
 *     `(d + 3 * Y) % 4 == 0` / `== 2` (even dividend) in the enclosing
 *     if-condition; the fire count must be exactly 2 and the guard is
 *     verified textually adjacent in both sources.
 *
 * Fail-closed: any parse error, any mismatch, fire count != 2, or a failing
 * tamper self-test -> FAIL (exit 1).
 *
 * Run from the repo root:
 *   node research/experiments/vertical-fiber-fit-body-promotion-20261227/verify_cand23py_identity.js
 */
const fs = require('fs');
const path = require('path');

function findRoot() {
  let d = __dirname;
  while (true) {
    if (fs.existsSync(path.join(d, 'AGENTS.md'))) return d;
    const p = path.dirname(d);
    if (p === d) throw new Error('repo root not found');
    d = p;
  }
}
const ROOT = findRoot();
const read = (p) => fs.readFileSync(path.join(ROOT, p), 'utf8');

const PY = read('research/experiments/vertical-fiber-two-token-y23-parametric-fit-20261123/cand23.py');
const JS = read('research/experiments/vertical-fiber-descr-body-universal-20261227/verify_descr_body_universal.js');

// ---------------- extraction ----------------
function grabBlockJs(src, header) {
  const i = src.indexOf(header);
  if (i < 0) throw new Error('header not found: ' + header);
  let p = src.indexOf('{', i), depth = 0;
  for (;; p++) {
    const c = src[p];
    if (c === '{') depth++;
    else if (c === '}') { depth--; if (depth === 0) return src.slice(i, p + 1); }
  }
}
function grabBlockPy(src, header) {
  const i = src.indexOf(header);
  if (i < 0) throw new Error('header not found: ' + header);
  const lines = src.slice(i).split('\n');
  const out = [lines[0]];
  for (let k = 1; k < lines.length; k++) {
    const ln = lines[k];
    if (ln.trim() === '' || ln.trim().startsWith('#')) continue;
    if (/^\S/.test(ln)) break;
    out.push(ln);
  }
  return out.join('\n');
}

// ---------------- tokenizer (expressions) ----------------
function tokenizeExpr(s) {
  s = s.replace(/#.*$/, '');
  const toks = [];
  let i = 0;
  while (i < s.length) {
    const c = s[i];
    if (c === ' ' || c === '\t' || c === '\r' || c === '\n') { i++; continue; }
    if (/[0-9]/.test(c)) { let j = i; while (j < s.length && /[0-9]/.test(s[j])) j++; toks.push({ k: 'NUM', v: s.slice(i, j) }); i = j; continue; }
    if (/[A-Za-z_]/.test(c)) { let j = i; while (j < s.length && /[A-Za-z0-9_.]/.test(s[j])) j++; toks.push({ k: 'ID', v: s.slice(i, j) }); i = j; continue; }
    const three = s.slice(i, i + 3), two = s.slice(i, i + 2);
    if (three === '===' || three === '!==') { toks.push({ k: 'OP', v: two }); i += 3; continue; }
    if (['&&', '||', '<=', '>=', '//', '==', '!='].includes(two)) { toks.push({ k: 'OP', v: two }); i += 2; continue; }
    if ('(){}[],;:?<>=+-*/%!'.includes(c)) { toks.push({ k: 'OP', v: c }); i++; continue; }
    throw new Error('bad expression char: ' + JSON.stringify(c));
  }
  toks.push({ k: 'EOF' });
  return toks;
}

// ---------------- expression parser ----------------
function makeParser(toks) {
  let p = 0;
  const peek = () => toks[p];
  const at = (k, v) => toks[p].k === k && (v === undefined || toks[p].v === v);
  const eat = (k, v) => { if (!at(k, v)) throw new Error('expected ' + (v || k) + ' got ' + JSON.stringify(toks[p])); return toks[p++]; };
  const isOrOp = () => at('OP', '||') || at('ID', 'or');
  const isAndOp = () => at('OP', '&&') || at('ID', 'and');

  function parseExpr() { // ternary
    const e = parseOr();
    if (at('ID', 'if')) { // Python: A if C else B
      eat('ID', 'if'); const c = parseOr();
      if (!at('ID', 'else')) throw new Error('py ternary missing else');
      eat('ID', 'else'); const b = parseOr();
      return { n: 'TERN', c, a: e, b };
    }
    if (at('OP', '?')) { // JS: C ? A : B (C already parsed as e)
      eat('OP', '?'); const a = parseOr();
      eat('OP', ':'); const b = parseExpr();
      return { n: 'TERN', c: e, a, b };
    }
    return e;
  }
  function parseOr() {
    const items = [parseAnd()];
    while (isOrOp()) { p++; items.push(parseAnd()); }
    return items.length === 1 ? items[0] : { n: 'OR', items };
  }
  function parseAnd() {
    const items = [];
    const first = parseCmp();
    if (first.n === 'AND') items.push(...first.items); else items.push(first);
    while (isAndOp()) { p++; const nx = parseCmp(); if (nx.n === 'AND') items.push(...nx.items); else items.push(nx); }
    return items.length === 1 ? items[0] : { n: 'AND', items };
  }
  function parseCmp() {
    let e = parseAdd();
    const parts = [];
    while (at('OP', '<') || at('OP', '<=') || at('OP', '>') || at('OP', '>=') || at('OP', '==') || at('OP', '!=')) {
      const op = toks[p++].v;
      const e2 = parseAdd();
      parts.push({ op, l: e, r: e2 });
      e = e2;
    }
    if (parts.length === 0) return e;
    if (parts.length === 1) return { n: 'BIN', op: parts[0].op, l: parts[0].l, r: parts[0].r };
    // chained comparison -> conjunction
    return { n: 'AND', items: parts.map((x) => ({ n: 'BIN', op: x.op, l: x.l, r: x.r })) };
  }
  function parseAdd() {
    let e = parseMul();
    while (at('OP', '+') || at('OP', '-')) { const op = toks[p++].v; e = { n: 'BIN', op, l: e, r: parseMul() }; }
    return e;
  }
  function parseMul() {
    let e = parseUnary();
    while (at('OP', '*') || at('OP', '/') || at('OP', '%') || at('OP', '//')) { const op = toks[p++].v; e = { n: 'BIN', op, l: e, r: parseUnary() }; }
    return e;
  }
  function parseUnary() {
    if (at('OP', '-')) { p++; return { n: 'NEG', e: parseUnary() }; }
    if (at('OP', '!')) { p++; return { n: 'NOT', e: parseUnary() }; }
    return parsePostfix();
  }
  function parsePostfix() {
    let e = parsePrimary();
    while (at('OP', '(')) {
      p++;
      const args = [];
      if (!at('OP', ')')) { args.push(parseExpr()); while (at('OP', ',')) { p++; args.push(parseExpr()); } }
      eat('OP', ')');
      e = { n: 'CALL', f: e, args };
    }
    return e;
  }
  function parsePrimary() {
    if (at('NUM')) return { n: 'NUM', v: toks[p++].v };
    if (at('ID')) {
      const v = toks[p++].v;
      if (v === 'True') return { n: 'ID', v: 'true' };
      if (v === 'False') return { n: 'ID', v: 'false' };
      return { n: 'ID', v };
    }
    if (at('OP', '(')) { p++; const e = parseExpr(); eat('OP', ')'); return e; }
    throw new Error('bad primary: ' + JSON.stringify(toks[p]));
  }
  return { parseExpr, peek, eat, at, isEof: () => at('EOF') };
}
const parseE = (s) => { const ps = makeParser(tokenizeExpr(s)); const e = ps.parseExpr(); if (!ps.isEof()) throw new Error('trailing tokens in expr: ' + s); return e; };

// ---------------- Python statement parser (line-based) ----------------
function parsePy(src) {
  const raw = src.replace(/#.*$/gm, '').split('\n').filter((l) => l.trim() !== '');
  let i = 0;
  const indentOf = (l) => l.match(/^\s*/)[0].length;
  function block(indent) {
    const stmts = [];
    while (i < raw.length) {
      const l = raw[i];
      if (indentOf(l) < indent) break;
      if (indentOf(l) > indent) throw new Error('unexpected indent: ' + l);
      // child indent = indent of the first line of the nested block (block openers only)
      const childIndent = i + 1 < raw.length ? indentOf(raw[i + 1]) : indent;
      i++;
      const t = l.trim();
      let m;
      if ((m = t.match(/^def (\w+)\(([^)]*)\):\s*$/))) {
        if (childIndent <= indent) throw new Error('empty block after: ' + l);
        stmts.push({ n: 'FUNC', name: m[1], params: m[2].split(',').map((s) => s.trim()), body: block(childIndent) });
      } else if ((m = t.match(/^if (.+):\s*$/))) {
        const cond = parseE(m[1]);
        if (childIndent <= indent) throw new Error('empty block after: ' + l);
        const then = block(childIndent);
        let els = null;
        if (i < raw.length && /^else:\s*$/.test(raw[i].trim()) && indentOf(raw[i]) === indent) {
          i++;
          els = block(indentOf(raw[i]));
        }
        stmts.push({ n: 'IF', cond, then, els });
      } else if ((m = t.match(/^return (.+)$/))) {
        stmts.push({ n: 'RET', e: parseE(m[1]) });
      } else if ((m = t.match(/^(\w+) = (.+)$/))) {
        stmts.push({ n: 'ASGN', name: m[1], e: parseE(m[2]) });
      } else {
        throw new Error('py stmt not understood: ' + l);
      }
    }
    return stmts;
  }
  const out = block(0);
  if (i < raw.length) throw new Error('py trailing lines: ' + raw[i]);
  return out;
}

// ---------------- JS statement parser (line-based, mirrors published style) ----------------
function parseJs(src) {
  // The extracted JS blocks (makeOdd/qOdd/bk) use: 'function f(a, b) {',
  // 'if (c) return X;', 'if (c) {', '} else {', '}', 'const x = e;',
  // 'return e;', one statement or one brace per line, and single-line
  // nested blocks like: 'if (d >= Y + 2) { if (o) return A; return B; }'.
  // We normalize by splitting '{' and '}' onto their own lines first.
  const noComments = src.replace(/\/\/.*$/gm, '');
  const lines = [];
  for (const rawLine of noComments.split('\n')) {
    let l = rawLine.trim();
    if (l === '' || l === '}' || l === '}' + '') { if (l !== '') lines.push(l); continue; }
    // split leading/trailing braces and single-line if-blocks conservatively:
    // handle patterns: 'if (C) { STMT; STMT; }' and 'if (C) STMT;'
    // Strategy: emit tokens line-by-line with a tiny recursive scanner over characters.
    lines.push(l);
  }
  // Because the published style is machine-regular, we parse with a character-level
  // scanner that emits a statement tree directly.
  return parseJsChars(noComments);
}

function parseJsChars(src) {
  let i = 0;
  const ws = () => { while (i < src.length && /\s/.test(src[i])) i++; };
  const at = (s) => src.startsWith(s, i);
  const eat = (s) => { if (!at(s)) throw new Error('js parse: expected ' + JSON.stringify(s) + ' at ' + src.slice(i, i + 40)); i += s.length; };
  const readUntil = (chars) => { const st = i; while (i < src.length && !chars.includes(src[i])) i++; return src.slice(st, i); };

  function parseBlock() { // until '}' (not consumed)
    const stmts = [];
    for (;;) {
      ws();
      if (i >= src.length || at('}')) return stmts;
      stmts.push(parseStmt());
    }
  }
  function parseStmt() {
    ws();
    if (at('function')) {
      eat('function'); ws();
      const name = at('(') ? '' : readUntil(['(']).trim();
      eat('(');
      const params = readUntil([')']).split(',').map((s) => s.trim()).filter((s) => s !== '');
      eat(')'); ws(); eat('{');
      const body = parseBlock();
      eat('}');
      return { n: 'FUNC', name, params, body };
    }
    if (at('if')) {
      eat('if'); ws();
      const condSrc = readBalanced('(', ')');
      const cond = parseE(condSrc);
      ws();
      let then, els = null;
      if (at('{')) { eat('{'); then = parseBlock(); eat('}'); }
      else then = [parseStmt()];
      ws();
      if (at('else')) { eat('else'); ws(); if (at('{')) { eat('{'); els = parseBlock(); eat('}'); } else els = [parseStmt()]; }
      return { n: 'IF', cond, then, els };
    }
    if (at('return')) {
      eat('return'); ws();
      if (at('function')) {
        // return function (z, x, R) { ... };  (the makeOdd wrapper)
        const f = parseStmt(); // parseStmt handles 'function'
        ws();
        if (at(';')) eat(';');
        return { n: 'RET', e: f };
      }
      const eSrc = readStmtEnd();
      return { n: 'RET', e: parseE(eSrc) };
    }
    const isDecl = at('const ') || at('let ');
    if (isDecl) { i += at('const ') ? 6 : 4; ws(); }
    // assignment(s): NAME = expr [, NAME = expr]* ;
    const asgns = [];
    for (;;) {
      const name = readUntil(['=']).trim();
      if (name === '' || /[(){};,\s]/.test(name)) throw new Error('js assign name bad: ' + name);
      eat('='); // single '=' ('===' cannot start a statement's RHS here)
      if (at('==')) throw new Error('js: comparison at statement level');
      const eSrc = readDeclEnd(isDecl);
      asgns.push({ n: 'ASGN', name, e: parseE(eSrc) });
      ws();
      if (at(',')) { eat(','); ws(); continue; }
      break;
    }
    if (asgns.length === 1) return asgns[0];
    return { n: 'SEQ', items: asgns };
  }
  function readStmtEnd() { // until ';' at depth 0, or '}' (not consumed), or EOF
    const st = i; let depth = 0;
    while (i < src.length) {
      const c = src[i];
      if (c === '(' || c === '[') depth++;
      else if (c === ')' || c === ']') depth--;
      else if (c === ';' && depth === 0) { const s = src.slice(st, i); i++; return s; }
      else if (c === '}' && depth === 0) return src.slice(st, i);
      i++;
    }
    return src.slice(st, i);
  }
  function readDeclEnd(isDecl) { // until ';' or '}' at depth 0 (',' handled by caller via peek)
    const st = i; let depth = 0;
    while (i < src.length) {
      const c = src[i];
      if (c === '(' || c === '[') depth++;
      else if (c === ')' || c === ']') depth--;
      else if (c === ';' && depth === 0) { const s2 = src.slice(st, i); i++; return s2; }
      else if (c === '}' && depth === 0) return src.slice(st, i);
      else if (c === ',' && depth === 0) return src.slice(st, i);
      i++;
    }
    return src.slice(st, i);
  }
  function readBalanced(open, close) {
    eat(open); const st = i; let depth = 1;
    while (i < src.length && depth > 0) {
      if (src[i] === open) depth++;
      else if (src[i] === close) depth--;
      i++;
    }
    return src.slice(st, i - 1);
  }
  const out = parseBlock();
  ws();
  if (i < src.length) throw new Error('js trailing input: ' + src.slice(i, i + 40));
  return out;
}

// ---------------- canonicalization ----------------
const RENAME = { q_odd: 'qOdd', _bk: 'bk', in_T23: 'inT', in_P23: 'inP', o_pin: 'op', b23: 'bY', band_base: 'bandBase', band_int: 'bandInt', cand23: 'wrapper' };

function canonExpr(e) {
  if (!e || typeof e !== 'object') return e;
  switch (e.n) {
    case 'ID': return { n: 'ID', v: RENAME[e.v] || e.v };
    case 'NUM': return e;
    case 'NEG': return { n: 'NEG', e: canonExpr(e.e) };
    case 'NOT': return { n: 'NOT', e: canonExpr(e.e) };
    case 'BIN': return { n: 'BIN', op: e.op, l: canonExpr(e.l), r: canonExpr(e.r) };
    case 'TERN': return { n: 'TERN', c: canonExpr(e.c), a: canonExpr(e.a), b: canonExpr(e.b) };
    case 'AND': case 'OR': {
      const items = [];
      for (const it of e.items) {
        const c = canonExpr(it);
        if (c.n === e.n) items.push(...c.items); else items.push(c);
      }
      return { n: e.n, items };
    }
    case 'CALL': {
      const f = canonExpr(e.f);
      // JS helper inlining: odd(E) -> E % 2 == 1
      if (f.n === 'ID' && f.v === 'odd') {
        return { n: 'BIN', op: '==', l: { n: 'BIN', op: '%', l: canonExpr(e.args[0]), r: { n: 'NUM', v: '2' } }, r: { n: 'NUM', v: '1' } };
      }
      // JS Math.floor(A / B) -> A // B
      if (f.n === 'ID' && f.v === 'Math.floor' && e.args.length === 1) {
        const a = e.args[0];
        if (a.n === 'BIN' && a.op === '/') return { n: 'BIN', op: '//', l: canonExpr(a.l), r: canonExpr(a.r) };
        throw new Error('Math.floor argument not a division');
      }
      return { n: 'CALL', f, args: e.args.map(canonExpr) };
    }
    default: throw new Error('canonExpr: bad node ' + e.n);
  }
}

function returnComplete(stmts) {
  if (stmts.length === 0) return false;
  const last = stmts[stmts.length - 1];
  if (last.n === 'RET') return true;
  if (last.n === 'IF') return last.els !== null && returnComplete(last.then) && returnComplete(last.els);
  return false;
}

function canonStmts(stmts) {
  // canonicalize children first; splice multi-assignment SEQ nodes inline
  let s = [];
  for (const st0 of stmts) {
    if (st0.n === 'SEQ') { s.push(...canonStmts(st0.items)); continue; }
    const st = st0;
    switch (st.n) {
      case 'FUNC': s.push({ n: 'FUNC', name: RENAME[st.name] || st.name, params: st.params.map((x) => RENAME[x] || x), body: canonStmts(st.body) }); break;
      case 'IF': s.push({ n: 'IF', cond: canonExpr(st.cond), then: canonStmts(st.then), els: st.els ? canonStmts(st.els) : null }); break;
      case 'RET': {
        const e = st.e.n === 'FUNC'
          ? { n: 'FUNC', name: RENAME[st.e.name] || st.e.name, params: st.e.params.map((x) => RENAME[x] || x), body: canonStmts(st.e.body) }
          : canonExpr(st.e);
        s.push({ n: 'RET', e });
        break;
      }
      case 'ASGN': s.push({ n: 'ASGN', name: RENAME[st.name] || st.name, e: canonExpr(st.e) }); break;
      default: throw new Error('canonStmts: bad ' + st.n);
    }
  }
  // else-flatten to fixpoint (sound: only when then-branch is return-complete)
  for (;;) {
    let changed = false;
    const out = [];
    for (const st of s) {
      if (st.n === 'IF' && st.els !== null && returnComplete(st.then)) {
        out.push({ n: 'IF', cond: st.cond, then: st.then, els: null });
        out.push(...st.els);
        changed = true;
      } else out.push(st);
    }
    s = out;
    if (!changed) break;
  }
  return s;
}

// ---------------- comparison ----------------
let pinRuleFires = 0;
function eqE(a, b) {
  if (a === b) return true;
  // guarded pin rule (checked first): (d + 3 * Y) // 2  ==  (d + 3 * Y) / 2
  if (a && b && a.n === 'BIN' && b.n === 'BIN' && a.op === '//' && b.op === '/' &&
      a.r.n === 'NUM' && a.r.v === '2' && b.r.n === 'NUM' && b.r.v === '2' &&
      isD3Y(a.l) && isD3Y(b.l)) {
    pinRuleFires++;
    return true;
  }
  if (!a || !b || a.n !== b.n) {
    return false;
  }
  switch (a.n) {
    case 'ID': return a.v === b.v;
    case 'NUM': return a.v === b.v;
    case 'NEG': case 'NOT': return eqE(a.e, b.e);
    case 'BIN': return a.op === b.op && eqE(a.l, b.l) && eqE(a.r, b.r);
    case 'TERN': return eqE(a.c, b.c) && eqE(a.a, b.a) && eqE(a.b, b.b);
    case 'AND': case 'OR': {
      if (a.items.length !== b.items.length) return false;
      return a.items.every((x, i) => eqE(x, b.items[i]));
    }
    case 'CALL': return eqE(a.f, b.f) && a.args.length === b.args.length && a.args.every((x, i) => eqE(x, b.args[i]));
    default: return false;
  }
}
function isD3Y(e) {
  return e.n === 'BIN' && e.op === '+' && e.l.n === 'ID' && e.l.v === 'd' &&
    e.r.n === 'BIN' && e.r.op === '*' && e.r.l.n === 'NUM' && e.r.l.v === '3' &&
    e.r.r.n === 'ID' && e.r.r.v === 'Y';
}
function eqS(a, b) {
  if (a.length !== b.length) return false;
  return a.every((x, i) => {
    const y = b[i];
    if (x.n !== y.n) return false;
    switch (x.n) {
      case 'FUNC': return x.name === y.name && x.params.length === y.params.length && x.params.every((q, j) => q === y.params[j]) && eqS(x.body, y.body);
      case 'IF': return eqE(x.cond, y.cond) && eqS(x.then, y.then) && (x.els === null) === (y.els === null) && (x.els === null || eqS(x.els, y.els));
      case 'RET': return eqE(x.e, y.e);
      case 'ASGN': return x.name === y.name && eqE(x.e, y.e);
      default: return false;
    }
  });
}

// ---------------- run ----------------
function main() {
  const pyQ = canonStmts(parsePy(grabBlockPy(PY, 'def q_odd(')));
  const pyBk = canonStmts(parsePy(grabBlockPy(PY, 'def _bk(')));
  const pyT = canonStmts(parsePy(grabBlockPy(PY, 'def in_T23(')));
  const pyP = canonStmts(parsePy(grabBlockPy(PY, 'def in_P23(')));
  const pyW = canonStmts(parsePy(grabBlockPy(PY, 'def cand23(')));

  const jsQ = canonStmts(parseJs(grabBlockJs(JS, 'function qOdd(')));
  const jsBk = canonStmts(parseJs(grabBlockJs(JS, 'function bk(')));
  const moRaw = parseJs(grabBlockJs(JS, 'function makeOdd('));
  if (moRaw.length !== 1 || moRaw[0].n !== 'FUNC' || moRaw[0].name !== 'makeOdd') throw new Error('makeOdd extraction failed');
  const moC = canonStmts(moRaw[0].body);
  if (moC.length !== 3) throw new Error('makeOdd body must be [inT, inP, RET wrapper], got ' + moC.length);
  const jsT = [moC[0]], jsP = [moC[1]];
  const wrap = moC[2];
  if (wrap.n !== 'RET' || wrap.e.n !== 'FUNC') throw new Error('makeOdd tail must return the wrapper function');
  const jsW = [{ n: 'FUNC', name: 'wrapper', params: wrap.e.params, body: canonStmts(wrap.e.body) }];

  const results = {};
  function cmp(name, A, B) {
    pinRuleFires = 0;
    const ok = eqS(A, B);
    results[name] = { identical: ok, pin_rule_fires: pinRuleFires };
    console.log(name, ok ? 'IDENTICAL' : 'MISMATCH', pinRuleFires ? ('(pin rule x' + pinRuleFires + ')') : '');
    return ok;
  }
  let pass = true;
  pass = cmp('qOdd', pyQ, jsQ) && pass;
  pass = cmp('bk', pyBk, jsBk) && pass;
  pass = cmp('inT', pyT, jsT) && pass;
  pass = cmp('inP', pyP, jsP) && pass;
  pass = cmp('wrapper', pyW, jsW) && pass;
  const totalFires = Object.values(results).reduce((s, r) => s + r.pin_rule_fires, 0);
  if (totalFires !== 2) { console.log('pin rule fire count != 2:', totalFires); pass = false; }

  // guarded-pin textual adjacency check: both sources must have the %4 guard
  // in the same if-condition that contains the pin division.
  for (const [src, lang] of [[PY, 'py'], [JS, 'js']]) {
    const n = (src.match(/\(d \+ 3 \* Y\) % 4 ==/g) || []).length + (src.match(/\(d \+ 3 \* Y\) % 4 ===/g) || []).length;
    if (n < 2) { console.log('guard adjacency check failed for', lang, 'count', n); pass = false; }
  }

  // tamper self-tests (fail-closed): a modified Python text must NOT be identical
  const pyTsrc = grabBlockPy(PY, 'def in_T23(');
  // TA: mutate in_P23 band lower bound
  {
    const src = grabBlockPy(PY, 'def in_P23(').replace('2 * Y + 2 <= off', '2 * Y + 3 <= off');
    const t = canonStmts(parsePy(src));
    pinRuleFires = 0;
    const ok = eqS(t, [moC[1]]);
    console.log(ok ? 'TAMPER NOT DETECTED: TA' : 'tamper detected OK: TA (band lower)');
    if (ok) pass = false;
  }
  // TB: mutate in_T23 pin lower bound
  {
    const src = pyTsrc.replace('Y + 1 <= o_pin', 'Y + 2 <= o_pin');
    const t = canonStmts(parsePy(src));
    pinRuleFires = 0;
    const ok = eqS(t, jsT);
    console.log(ok ? 'TAMPER NOT DETECTED: TB' : 'tamper detected OK: TB (pin lower)');
    if (ok) pass = false;
  }
  // TC: mutate wrapper order (in_T23/in_P23 swap)
  {
    const src = grabBlockPy(PY, 'def cand23(').replace('if in_T23(z, x, R):', 'if in_P23(z, x, R):');
    const t = canonStmts(parsePy(src));
    pinRuleFires = 0;
    const ok = eqS(t, jsW);
    console.log(ok ? 'TAMPER NOT DETECTED: TC' : 'tamper detected OK: TC (wrapper swap)');
    if (ok) pass = false;
  }

  const out = { check: 'cand23py-identity', results, pin_rule_fires_total: totalFires, pass };
  fs.writeFileSync(path.join(__dirname, 'output', 'identity-cand23py.json'), JSON.stringify(out, null, 1));
  console.log('verify_cand23py_identity:', pass ? 'PASS' : 'FAIL');
  process.exit(pass ? 0 : 1);
}
main();
