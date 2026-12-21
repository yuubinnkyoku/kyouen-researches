// Independent Rust enumerator & fault-tolerance verifier for standard n x n (q = 4).
// Uses zero shared code with the C++ implementation:
// - Geometry: exact i128 4x4 cofactor determinant (collinear + cocircular)
// - Enumeration: ascending DFS maintaining a per-point blocking count via direct
//   (pair -> quad) incidence lists (no adj_mask / fourth_mask triple table)
// - D4 canonicalization: explicit coordinate reflections/rotations
// - Minimum hitting set: subset-enumeration / exact recursive branching with
//   no-intersection check on ALL blocking triples built directly from geometry.
//
// Build: rustc -O -C target-cpu=native verify_n7.rs -o verify_n7
// Usage: ./verify_n7 <n> <cpp_enum_json_dir> <cpp_rho_json_dir>

use std::collections::BTreeMap;
use std::env;
use std::fs;
use std::sync::{Arc, Mutex};
use std::thread;
use std::time::Instant;

fn det4_i128(m: [[i128; 4]; 4]) -> i128 {
    let mut sum = 0i128;
    for col in 0..4 {
        let mut sub = [[0i128; 3]; 3];
        for r in 1..4 {
            let mut sc = 0;
            for c in 0..4 {
                if c == col { continue; }
                sub[r - 1][sc] = m[r][c];
                sc += 1;
            }
        }
        let d3 = sub[0][0] * (sub[1][1] * sub[2][2] - sub[1][2] * sub[2][1])
               - sub[0][1] * (sub[1][0] * sub[2][2] - sub[1][2] * sub[2][0])
               + sub[0][2] * (sub[1][0] * sub[2][1] - sub[1][1] * sub[2][0]);
        let sign = if col % 2 == 0 { 1 } else { -1 };
        sum += sign * m[0][col] * d3;
    }
    sum
}

fn forbidden4(n: usize, a: usize, b: usize, c: usize, d: usize) -> bool {
    let pt = |p: usize| -> [i128; 4] {
        let x = (p % n) as i128;
        let y = (p / n) as i128;
        [x * x + y * y, x, y, 1]
    };
    det4_i128([pt(a), pt(b), pt(c), pt(d)]) == 0
}

fn splitmix64(mut x: u64) -> u64 {
    x = x.wrapping_add(0x9e3779b97f4a7c15);
    x = (x ^ (x >> 30)).wrapping_mul(0xbf58476d1ce4e5b9);
    x = (x ^ (x >> 27)).wrapping_mul(0x94d049bb133111eb);
    x ^ (x >> 31)
}

fn apply_d4(n: usize, g: usize, mask: u64) -> u64 {
    let mut out = 0u64;
    let mut m = mask;
    while m != 0 {
        let p = m.trailing_zeros() as usize;
        m &= m - 1;
        let x = p % n;
        let y = p / n;
        let (nx, ny) = match g {
            0 => (x, y),
            1 => (y, n - 1 - x),
            2 => (n - 1 - x, n - 1 - y),
            3 => (n - 1 - y, x),
            4 => (n - 1 - x, y),
            5 => (x, n - 1 - y),
            6 => (y, x),
            7 => (n - 1 - y, n - 1 - x),
            _ => unreachable!(),
        };
        out |= 1u64 << (ny * n + nx);
    }
    out
}

fn canonical_and_orb_size(n: usize, mask: u64) -> (u64, usize) {
    let mut best = mask;
    let mut stab = 1usize;
    for g in 1..8 {
        let t = apply_d4(n, g, mask);
        if t == mask { stab += 1; }
        if t < best { best = t; }
    }
    (best, 8 / stab)
}

struct Geom {
    n: usize,
    big_n: usize,
    all_bits: u64,
    forb_count: u64,
    // For each triple (p < q < r), store mask of fourth points completing a forbidden quad.
    // Stored as flat Vec<Vec<(u8, u64)>> indexed by (pair p,q) with r > q?
    // Even simpler: distinct representation from C++!
    // Store all quads containing (u, p) with u < p as packed Vec<(u8, u64)> = (v, fourth_points)
    // where v > u and v < p is used during ascending DFS.
    pair_triples_asc: Vec<Vec<(u8, u64)>>,
    // Store all forbidden quads as [u8; 4] for direct orbit analysis.
    quads: Vec<[u8; 4]>,
    // For orbit analysis: map pair (a, b) with a < b to quads containing {a, b}.
    quads_by_pair: Vec<Vec<(u8, u8)>>,
}

impl Geom {
    fn new(n: usize) -> Self {
        let big_n = n * n;
        let all_bits = if big_n == 64 { !0u64 } else { (1u64 << big_n) - 1 };
        let mut quads = Vec::new();
        let mut pair_triples_asc: Vec<Vec<(u8, u64)>> = vec![Vec::new(); big_n * big_n];
        let mut quads_by_pair: Vec<Vec<(u8, u8)>> = vec![Vec::new(); big_n * big_n];

        // Enumerate all 4-tuples using 4x4 cofactor determinant.
        for a in 0..big_n {
            for b in (a + 1)..big_n {
                for c in (b + 1)..big_n {
                    let mut m = 0u64;
                    for d in 0..big_n {
                        if d == a || d == b || d == c { continue; }
                        if forbidden4(n, a, b, c, d) {
                            m |= 1u64 << d;
                            if d > c {
                                let q = [a as u8, b as u8, c as u8, d as u8];
                                quads.push(q);
                                // register under all 6 pairs
                                for i in 0..4 {
                                    for j in (i + 1)..4 {
                                        let mut rest = [0u8; 2];
                                        let mut ri = 0;
                                        for l in 0..4 {
                                            if l != i && l != j { rest[ri] = q[l]; ri += 1; }
                                        }
                                        quads_by_pair[q[i] as usize * big_n + q[j] as usize].push((rest[0], rest[1]));
                                    }
                                }
                            }
                        }
                    }
                    if m != 0 {
                        // In ascending DFS, stone order is a < b < c (added last).
                        pair_triples_asc[a * big_n + c].push((b as u8, m));
                    }
                }
            }
        }
        let forb_count = quads.len() as u64;
        Self { n, big_n, all_bits, forb_count, pair_triples_asc, quads, quads_by_pair }
    }
}

struct WorkerOut {
    safe: [u64; 65],
    max_cfg: [u64; 65],
    canons: Vec<Vec<u64>>,
}

fn dfs(
    g: &Geom,
    out: &mut WorkerOut,
    stones: &mut [u8; 64],
    depth: usize,
    s_mask: u64,
    blocked: u64,
    start: usize,
) {
    out.safe[depth] += 1;
    if blocked == g.all_bits {
        out.max_cfg[depth] += 1;
        let (c, _) = canonical_and_orb_size(g.n, s_mask);
        let v = &mut out.canons[depth];
        v.push(c);
        if v.len() >= (1 << 20) {
            v.sort_unstable();
            v.dedup();
        }
        return;
    }
    if start >= g.big_n { return; }
    let mut avail = g.all_bits & !blocked & (!0u64 << start);
    while avail != 0 {
        let p = avail.trailing_zeros() as usize;
        avail &= avail - 1;
        let mut nb = blocked | (1u64 << p);
        // Walk placed stones u in stones[0..depth] and lookup pair_triples_asc[u, p].
        for i in 0..depth {
            let u = stones[i] as usize;
            let list = &g.pair_triples_asc[u * g.big_n + p];
            for &(v, fm) in list {
                if (s_mask & (1u64 << v)) != 0 {
                    nb |= fm;
                }
            }
        }
        stones[depth] = p as u8;
        dfs(g, out, stones, depth + 1, s_mask | (1u64 << p), nb, p + 1);
    }
}

fn min_hitting_set_exact(triples: &[u64]) -> usize {
    if triples.is_empty() { return 0; }
    let mut inter = triples[0];
    for &t in &triples[1..] { inter &= t; }
    if inter != 0 { return 1; }

    fn rec(triples: &[u64], hit: u64, rem: usize) -> bool {
        let mut target = None;
        for &t in triples {
            if (t & hit) == 0 {
                target = Some(t);
                break;
            }
        }
        let mut t = match target {
            None => return true,
            Some(x) => x,
        };
        if rem == 0 { return false; }
        while t != 0 {
            let bit = t & t.wrapping_neg();
            t ^= bit;
            if rec(triples, hit | bit, rem - 1) { return true; }
        }
        false
    }

    for k in 2..=16 {
        if rec(triples, 0, k) { return k; }
    }
    999
}

#[derive(Default)]
struct RhoStats {
    rho_orb: BTreeMap<usize, u64>,
    rho_cfg: BTreeMap<usize, u64>,
    minb_orb: BTreeMap<usize, u64>,
    minb_cfg: BTreeMap<usize, u64>,
    tau_orb: BTreeMap<usize, u64>,
    b_orb: BTreeMap<usize, u64>,
    g_orb: BTreeMap<usize, u64>,
    hard_disjoint: u64,
    hard_intersecting: u64,
    exc_fam: BTreeMap<usize, u64>,
    exc_union: BTreeMap<usize, u64>,
    unsafe_cnt: u64,
    nonmax_cnt: u64,
}

impl RhoStats {
    fn merge(&mut self, other: RhoStats) {
        for (k, v) in other.rho_orb { *self.rho_orb.entry(k).or_insert(0) += v; }
        for (k, v) in other.rho_cfg { *self.rho_cfg.entry(k).or_insert(0) += v; }
        for (k, v) in other.minb_orb { *self.minb_orb.entry(k).or_insert(0) += v; }
        for (k, v) in other.minb_cfg { *self.minb_cfg.entry(k).or_insert(0) += v; }
        for (k, v) in other.tau_orb { *self.tau_orb.entry(k).or_insert(0) += v; }
        for (k, v) in other.b_orb { *self.b_orb.entry(k).or_insert(0) += v; }
        for (k, v) in other.g_orb { *self.g_orb.entry(k).or_insert(0) += v; }
        self.hard_disjoint += other.hard_disjoint;
        self.hard_intersecting += other.hard_intersecting;
        for (k, v) in other.exc_fam { *self.exc_fam.entry(k).or_insert(0) += v; }
        for (k, v) in other.exc_union { *self.exc_union.entry(k).or_insert(0) += v; }
        self.unsafe_cnt += other.unsafe_cnt;
        self.nonmax_cnt += other.nonmax_cnt;
    }
}

fn analyze_row(g: &Geom, k: usize, orbits: &[u64], threads: usize) -> RhoStats {
    let chunk_size = (orbits.len() + threads - 1) / threads.max(1);
    if orbits.is_empty() { return RhoStats::default(); }
    // Use std::thread::scope for safe borrowed immutable access!
    let results: Vec<RhoStats> = thread::scope(|s| {
        let mut hs = Vec::new();
        for chunk in orbits.chunks(chunk_size.max(1)) {
            hs.push(s.spawn(move || {
                let mut st = RhoStats::default();
                let mut triples_by_p: Vec<Vec<u64>> = vec![Vec::new(); g.big_n];
                let mut stones = Vec::with_capacity(k);
                for &mask in chunk {
                    stones.clear();
                    let mut tmp = mask;
                    while tmp != 0 {
                        let p = tmp.trailing_zeros() as usize;
                        tmp &= tmp - 1;
                        stones.push(p);
                    }
                    assert_eq!(stones.len(), k);
                    let (canon, osz) = canonical_and_orb_size(g.n, mask);
                    assert_eq!(canon, mask);

                    for p in 0..g.big_n { triples_by_p[p].clear(); }
                    // Find all blocking triples directly using quads_by_pair:
                    // For each pair (a < b) in stones, inspect quads {a, b, r1, r2}.
                    // Each triple {a, b, c} in S is visited 3 times -> deduplicate by requiring c > b.
                    let mut safe = true;
                    for i in 0..k {
                        let a = stones[i];
                        for j in (i + 1)..k {
                            let b = stones[j];
                            for &(r1, r2) in &g.quads_by_pair[a * g.big_n + b] {
                                let in1 = (mask & (1u64 << r1)) != 0;
                                let in2 = (mask & (1u64 << r2)) != 0;
                                if in1 && in2 {
                                    safe = false;
                                    break;
                                } else if in1 && (r1 as usize) > b {
                                    triples_by_p[r2 as usize].push((1u64 << a) | (1u64 << b) | (1u64 << r1));
                                } else if in2 && (r2 as usize) > b {
                                    triples_by_p[r1 as usize].push((1u64 << a) | (1u64 << b) | (1u64 << r2));
                                }
                            }
                            if !safe { break; }
                        }
                        if !safe { break; }
                    }
                    if !safe { st.unsafe_cnt += 1; continue; }

                    let mut empty = g.all_bits & !mask;
                    let mut maximal = true;
                    let mut rho = usize::MAX;
                    let mut minb = usize::MAX;
                    while empty != 0 {
                        let p = empty.trailing_zeros() as usize;
                        empty &= empty - 1;
                        let tr = &triples_by_p[p];
                        let b = tr.len();
                        if b == 0 { maximal = false; break; }
                        let mut guard = tr[0];
                        for &t in &tr[1..] { guard &= t; }
                        let gsz = guard.count_ones() as usize;
                        let tau = min_hitting_set_exact(tr);
                        assert_eq!(b == 1, gsz == 3);
                        assert_eq!(tau == 1, gsz >= 1);
                        if tau < rho { rho = tau; }
                        if b < minb { minb = b; }
                        *st.tau_orb.entry(tau).or_insert(0) += 1;
                        *st.b_orb.entry(b).or_insert(0) += 1;
                        *st.g_orb.entry(gsz).or_insert(0) += 1;
                    }
                    if !maximal { st.nonmax_cnt += 1; continue; }
                    *st.rho_orb.entry(rho).or_insert(0) += 1;
                    *st.rho_cfg.entry(rho).or_insert(0) += osz as u64;
                    *st.minb_orb.entry(minb).or_insert(0) += 1;
                    *st.minb_cfg.entry(minb).or_insert(0) += osz as u64;
                    if rho >= 2 {
                        let mut e2 = g.all_bits & !mask;
                        while e2 != 0 {
                            let p = e2.trailing_zeros() as usize;
                            e2 &= e2 - 1;
                            let tr = &triples_by_p[p];
                            let mut disj = false;
                            let mut uni = 0u64;
                            for i in 0..tr.len() {
                                uni |= tr[i];
                                for j in (i + 1)..tr.len() {
                                    if (tr[i] & tr[j]) == 0 { disj = true; break; }
                                }
                                if disj { break; }
                            }
                            if disj {
                                st.hard_disjoint += 1;
                            } else {
                                st.hard_intersecting += 1;
                                *st.exc_fam.entry(tr.len()).or_insert(0) += 1;
                                *st.exc_union.entry(uni.count_ones() as usize).or_insert(0) += 1;
                            }
                        }
                    }
                }
                st
            }));
        }
        hs.into_iter().map(|h| h.join().unwrap()).collect()
    });
    let mut tot = RhoStats::default();
    for r in results { tot.merge(r); }
    tot
}

fn format_map(m: &BTreeMap<usize, u64>) -> String {
    let parts: Vec<String> = m.iter().map(|(k, v)| format!("\"{}\": {}", k, v)).collect();
    format!("{{{}}}", parts.join(", "))
}

fn main() {
    let args: Vec<String> = env::args().collect();
    let n: usize = args.get(1).expect("Usage: verify_n7 <n> <out_json> [threads]").parse().unwrap();
    let out_json = args.get(2).cloned().unwrap_or_default();
    let threads: usize = args.get(3).map(|s| s.parse().unwrap()).unwrap_or(4);

    let t0 = Instant::now();
    let geom = Arc::new(Geom::new(n));
    let build_s = t0.elapsed().as_secs_f64();
    println!("Rust n={} N={} F_n={} build_s={:.4} threads={}", n, geom.big_n, geom.forb_count, build_s, threads);

    let mut tasks = Vec::new();
    for p0 in 0..geom.big_n {
        for p1 in (p0 + 1)..geom.big_n {
            tasks.push((p0, p1));
        }
    }
    let next_idx = Arc::new(Mutex::new(0usize));
    let t1 = Instant::now();
    let mut handles = Vec::new();
    for _ in 0..threads {
        let g = Arc::clone(&geom);
        let ni = Arc::clone(&next_idx);
        let tasks_ref = tasks.clone();
        handles.push(thread::spawn(move || {
            let mut wo = WorkerOut {
                safe: [0; 65],
                max_cfg: [0; 65],
                canons: vec![Vec::new(); g.big_n + 1],
            };
            let mut stones = [0u8; 64];
            loop {
                let idx = {
                    let mut guard = ni.lock().unwrap();
                    let cur = *guard;
                    if cur >= tasks_ref.len() { break; }
                    *guard += 1;
                    cur
                };
                let (p0, p1) = tasks_ref[idx];
                stones[0] = p0 as u8;
                stones[1] = p1 as u8;
                let s_mask = (1u64 << p0) | (1u64 << p1);
                dfs(&g, &mut wo, &mut stones, 2, s_mask, s_mask, p1 + 1);
            }
            wo
        }));
    }

    let mut safe = [0u64; 65];
    let mut max_cfg = [0u64; 65];
    let mut canons: Vec<Vec<u64>> = vec![Vec::new(); geom.big_n + 1];
    safe[0] = 1;
    safe[1] = geom.big_n as u64;
    for h in handles {
        let wo = h.join().unwrap();
        for k in 0..=geom.big_n {
            safe[k] += wo.safe[k];
            max_cfg[k] += wo.max_cfg[k];
            canons[k].extend_from_slice(&wo.canons[k]);
        }
    }
    let enum_s = t1.elapsed().as_secs_f64();
    let total_safe: u64 = safe.iter().sum();
    let total_max: u64 = max_cfg.iter().sum();
    println!("Rust enum_s={:.4} total_safe={} total_max={}", enum_s, total_safe, total_max);

    let mut rows_json = Vec::new();
    let mut total_orbits = 0usize;
    for k in 0..=geom.big_n {
        if max_cfg[k] == 0 { continue; }
        let v = &mut canons[k];
        v.sort_unstable();
        v.dedup();
        let mut xor_h = 0u64;
        let mut sum_h = 0u64;
        let mut cfg_check = 0u64;
        let mut osz_hist: BTreeMap<usize, u64> = BTreeMap::new();
        for &m in v.iter() {
            let (c, osz) = canonical_and_orb_size(n, m);
            assert_eq!(c, m);
            cfg_check += osz as u64;
            *osz_hist.entry(osz).or_insert(0) += 1;
            let h = splitmix64(m);
            xor_h ^= h;
            sum_h = sum_h.wrapping_add(h);
        }
        assert_eq!(cfg_check, max_cfg[k], "config mismatch at k={}", k);
        total_orbits += v.len();

        let rst = analyze_row(&geom, k, v, threads);
        assert_eq!(rst.unsafe_cnt, 0);
        assert_eq!(rst.nonmax_cnt, 0);

        println!(
            "  k={} orbits={} configs={} xor={:016x} sum={:016x} rho_orb={} minb_orb={} hard=(d:{},i:{})",
            k, v.len(), cfg_check, xor_h, sum_h,
            format_map(&rst.rho_orb), format_map(&rst.minb_orb),
            rst.hard_disjoint, rst.hard_intersecting
        );

        rows_json.push(format!(
            "    {{\"k\": {}, \"orbits\": {}, \"configs\": {}, \"orbit_size_hist\": {}, \"canon_xor_splitmix64\": \"{:016x}\", \"canon_sum_splitmix64\": \"{:016x}\", \"rho_orbits\": {}, \"rho_configs\": {}, \"minb_orbits\": {}, \"minb_configs\": {}, \"tau_points_orbits\": {}, \"b_points_orbits\": {}, \"guard_size_orbits\": {}, \"hard_pts_disjoint\": {}, \"hard_pts_intersecting\": {}, \"exc_fam_size\": {}, \"exc_union_size\": {}, \"unsafe_cnt\": {}, \"nonmax_cnt\": {}}}",
            k, v.len(), cfg_check, format_map(&osz_hist), xor_h, sum_h,
            format_map(&rst.rho_orb), format_map(&rst.rho_cfg),
            format_map(&rst.minb_orb), format_map(&rst.minb_cfg),
            format_map(&rst.tau_orb), format_map(&rst.b_orb),
            format_map(&rst.g_orb),
            rst.hard_disjoint, rst.hard_intersecting,
            format_map(&rst.exc_fam), format_map(&rst.exc_union),
            rst.unsafe_cnt, rst.nonmax_cnt
        ));
    }

    let total_s = t0.elapsed().as_secs_f64();
    let safe_kv: Vec<String> = (0..=geom.big_n)
        .filter(|&k| safe[k] > 0)
        .map(|k| format!("\"{}\": {}", k, safe[k]))
        .collect();
    let full_json = format!(
        "{{\n  \"n\": {},\n  \"N\": {},\n  \"forbidden_quads\": {},\n  \"total_safe\": {},\n  \"total_maximal_configs\": {},\n  \"total_orbits\": {},\n  \"safe_by_k\": {{{}}},\n  \"rows\": [\n{}\n  ],\n  \"build_s\": {:.4},\n  \"enum_s\": {:.4},\n  \"total_s\": {:.4}\n}}\n",
        n, geom.big_n, geom.forb_count, total_safe, total_max, total_orbits,
        safe_kv.join(", "), rows_json.join(",\n"), build_s, enum_s, total_s
    );
    if !out_json.is_empty() {
        fs::write(&out_json, full_json).unwrap();
    }
    println!("Rust total_orbits={} total_s={:.4}", total_orbits, total_s);
}
