'use strict';
// fam20_classes.js — enumerate all D4-classes of 5-subsets of the 20-point set,
// find which classes are ever W/D-argmin, and build the candidate list.
const fs = require('fs');

// 20 points as (orbit, unit): orbit bases o0=(m,0), o1=(A,T), o2=(T,A), o3=(B,S), o4=(S,B)
// unit^k * (x,y): k=0:(x,y) k=1:(-y,x) k=2:(-x,-y) k=3:(y,-x)
function coords(o, k, m, A, T, B, S) {
  const bases = [[m, 0], [A, T], [T, A], [B, S], [S, B]];
  const [x, y] = bases[o];
  return [[x, -y, -x, y][k], [y, x, -y, -x][k]];
}
// D4 transform: rotation by j units + optional reflection (conjugation)
function tfPoint(o, k, j, ref) {
  // apply rotation: unit^(k+j); reflection: conjugate = (orbit swap o1<->o2, o3<->o4, unit -> 3-unit mod 4)... 
  // safer: compute via coordinates symbolically is hard; use index arithmetic:
  // rotation: (o, k) -> (o, (k+j)%4)
  // conjugation: z -> zbar. unit^k * b -> unit^{-k} * conj(b). conj(b): o0->o0, o1->o2, o2->o1, o3->o4, o4->o3.
  // conj(unit^{-k} * conj(b))... let's verify: point = u^k b. conj = conj(u^k) conj(b) = u^{-k} conj(b).
  // conj(b) for o1=(A,T) is (A,-T) = ? in o2: o2 base (T,A): u^3*(T,A) = (A,-T) yes. so conj maps o1 -> o2 with unit offset 3.
  // general: conj(u^k b_o) = u^{(-k + c_o) mod 4} b_{co(o)} where c_o = 0 for o in {0}, 3 for o in {1,2,3,4}? 
  // check o3=(B,S): conj = (B,-S) = u^3 * (S,B)? u^3*(S,B) = (B,-S) yes -> o4 with offset 3.
  // o0=(m,0): conj = (m,0) itself = u^0 b_0, offset 0.
  const co = [0, 2, 1, 4, 3][o];
  const cOff = o === 0 ? 0 : 3;
  let kk = ref ? ((-k + cOff) % 4 + 4) % 4 : k;
  let oo = ref ? co : o;
  kk = (kk + j) % 4;
  return oo * 4 + kk;
}
function classKey(sub) { // sub: array of 5 point-indices (o*4+k)
  let best = null;
  for (let ref = 0; ref < 2; ref++) for (let j = 0; j < 4; j++) {
    const t = sub.map(i => tfPoint(Math.floor(i / 4), i % 4, j, ref)).sort((a, b) => a - b);
    const k = t.join(',');
    if (best === null || k < best) best = k;
  }
  return best;
}
// enumerate all C(20,5) subsets, group by class
const all = [];
const idx = [...Array(20).keys()];
const classes = new Map(); // key -> representative subset
function rec(start, cur) {
  if (cur.length === 5) {
    const key = classKey(cur);
    if (!classes.has(key)) classes.set(key, cur.slice());
    return;
  }
  for (let i = start; i < 20; i++) { cur.push(i); rec(i + 1, cur); cur.pop(); }
}
rec(0, []);
console.log('distinct D4 classes of 5-subsets:', classes.size);
const classList = [...classes.entries()];
fs.writeFileSync('/home/user/work/fam20-classes.json', JSON.stringify(classList));
