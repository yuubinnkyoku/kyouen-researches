// count_handshake.rs -- Kyouen handshake-route counter (std only, Rust).
//
// Method (per brief T1): for each safe (k-1)-set S (enumerated by DFS in
// increasing point-index order) compute
//     L(S) = #{ p not in S : S+{p} safe },
// then N_k = ( sum_{|S|=k-1} L(S) ) / k .
// Every safe k-set is counted exactly k times (once per point removed).
// Divisibility by k is checked for every layer; a failure aborts.
//
// Forbidden test: {a,b,c,p} forbidden iff det rows [x*x+y*y, x, y, 1] == 0.
// Subtracting row a gives (up to sign) the 3x3 determinant of
// [dx^? ...] rows [ (s_i-s_a), (x_i-x_a), (y_i-y_a) ] for i in {b,c,p},
// which is zero iff the 4x4 determinant is zero.  All arithmetic is exact
// small-integer arithmetic (entries |ds|<=200, |dx|,|dy|<=10 for n<=11).
//
// For every unordered triple T we precompute Bad[T] as a u128 bitset
// (P=n*n<=121<128): bit p set iff T+{p} is forbidden.  For a safe set S,
// F(S) = union_{T subset S} Bad[T] is exactly the set of points p with
// S+{p} unsafe, and F(S) cap S = empty.  Hence L(S) = P-|S|-|F(S)|, and
// during DFS, when p is appended to S (p larger than all of S), the new
// triples are (a,b,p) for pairs a<b in S, so F updates by OR-ing those
// Bad bitsets.  Children in increasing order are the set bits of
// all & ~F & ~S & (bits > last).
//
// Parallelism: work is split by the first two points (all pairs a<b) into
// 2016..7260 tasks fetched dynamically (atomic counter) by
// available_parallelism() worker threads (std::thread::scope).  Each
// worker keeps private handshake-sum / node-count accumulators.
// A reporter thread prints progress every 60 s.
//
// As an independent cross-check, DFS node counts per depth (ordinary
// ordered enumeration counts) are accumulated alongside and compared
// with the handshake layers for every depth actually enumerated.

use std::sync::atomic::{AtomicU64, AtomicUsize, Ordering};
use std::sync::{Arc, Condvar, Mutex};
use std::time::Instant;

// ---------- small helpers ----------

fn det_zero(ax: i32, ay: i32, bx: i32, by: i32, cx: i32, cy: i32, px: i32, py: i32) -> bool {
    // rows for b,c,p relative to a: [ds, dx, dy]; zero iff 3x3 det == 0.
    let sa = ax * ax + ay * ay;
    let d1 = (bx * bx + by * by - sa, bx - ax, by - ay);
    let d2 = (cx * cx + cy * cy - sa, cx - ax, cy - ay);
    let d3 = (px * px + py * py - sa, px - ax, py - ay);
    let det = d1.0 * (d2.1 * d3.2 - d3.1 * d2.2)
        - d1.1 * (d2.0 * d3.2 - d3.0 * d2.2)
        + d1.2 * (d2.0 * d3.1 - d3.0 * d2.1);
    det == 0
}

fn expected_total(n: usize) -> Option<u128> {
    match n {
        2 => Some(15),
        3 => Some(298),
        4 => Some(5811),
        5 => Some(151394),
        6 => Some(5081289),
        7 => Some(179810350),
        8 => Some(6700711937),
        _ => None,
    }
}

fn expected_f(n: usize) -> Option<u128> {
    match n {
        3 => Some(14),
        4 => Some(194),
        5 => Some(826),
        6 => Some(2491),
        7 => Some(6364),
        8 => Some(14564),
        9 => Some(29152),
        10 => Some(54441),
        11 => Some(95670),
        _ => None,
    }
}

// ---------- DFS ----------

#[allow(clippy::too_many_arguments)]
fn dfs(
    bad: &[u128],
    pair_base: &[usize],
    p_count: usize,
    all_mask: u128,
    greater: &[u128],
    stack: &mut [usize; 128],
    depth: usize,
    last: usize,
    forbidden: u128,
    s_mask: u128,
    depth_limit: usize,
    handshake_sums: &mut [u128],
    node_counts: &mut [u64],
) {
    node_counts[depth] += 1;
    handshake_sums[depth] += (all_mask & !forbidden & !s_mask).count_ones() as u128;
    if depth >= depth_limit {
        return;
    }
    let mut cand = all_mask & !forbidden & !s_mask & greater[last];
    while cand != 0 {
        let p = cand.trailing_zeros() as usize;
        cand &= cand - 1;
        let mut nf = forbidden;
        // new triples (stack[i], stack[j], p), i<j<depth (all < p)
        for i in 0..depth {
            let a = stack[i];
            for j in (i + 1)..depth {
                let b = stack[j];
                nf |= bad[pair_base[a * p_count + b] + p];
            }
        }
        stack[depth] = p;
        dfs(
            bad,
            pair_base,
            p_count,
            all_mask,
            greater,
            stack,
            depth + 1,
            p,
            nf,
            s_mask | (1u128 << p),
            depth_limit,
            handshake_sums,
            node_counts,
        );
    }
}

struct Phase {
    n: usize,
    p_count: usize,
    depth_limit: usize,
    kmax: usize, // layer index limit for handshake output (= depth_limit+1 in target mode; in full mode, trimmed)
    layers: Vec<u128>,        // handshake layers, index k
    direct: Vec<u64>,         // DFS node counts per depth, index k
    forbidden_f: u128,        // F_n from Bad bitsets
    threads: usize,
    seconds: f64,
    total_nodes: u128,
}

fn run_phase(n: usize, depth_limit_opt: Option<usize>, threads_req: usize, label: &str) -> Result<Phase, String> {
    let t0 = Instant::now();
    let p_count = n * n;
    if p_count > 127 {
        return Err(format!("n={} gives P={} > 127, u128 bitset unsupported", n, p_count));
    }
    let all_mask: u128 = if p_count >= 128 { u128::MAX } else { (1u128 << p_count) - 1 };

    // coordinates
    let xs: Vec<i32> = (0..p_count).map(|p| (p % n) as i32).collect();
    let ys: Vec<i32> = (0..p_count).map(|p| (p / n) as i32).collect();

    // Bad bitsets for triples a<b<c, stored at index ((a*P)+b)*P+c.
    let mut bad: Vec<u128> = vec![0u128; p_count * p_count * p_count];
    let mut bad_pop_sum: u128 = 0;
    for a in 0..p_count {
        for b in (a + 1)..p_count {
            for c in (b + 1)..p_count {
                let mut bits: u128 = 0;
                for p in 0..p_count {
                    if p == a || p == b || p == c {
                        continue;
                    }
                    // det_zero is symmetric in b,c,p for the test (rows b,c,p).
                    if det_zero(xs[a], ys[a], xs[b], ys[b], xs[c], ys[c], xs[p], ys[p]) {
                        bits |= 1u128 << p;
                    }
                }
                bad_pop_sum += bits.count_ones() as u128;
                bad[((a * p_count) + b) * p_count + c] = bits;
            }
        }
    }
    if bad_pop_sum % 4 != 0 {
        return Err(format!("Bad popcount sum {} not divisible by 4 (n={})", bad_pop_sum, n));
    }
    let forbidden_f = bad_pop_sum / 4;
    if let Some(exp) = expected_f(n) {
        if forbidden_f != exp {
            return Err(format!("F_{} mismatch: got {}, expected {}", n, forbidden_f, exp));
        }
    }

    // pair_base[a*P+b] = ((a*P)+b)*P
    let mut pair_base: Vec<usize> = vec![0usize; p_count * p_count];
    for a in 0..p_count {
        for b in 0..p_count {
            pair_base[a * p_count + b] = ((a * p_count) + b) * p_count;
        }
    }
    // greater[p] = bits strictly greater than p
    let greater: Vec<u128> = (0..p_count).map(|p| all_mask & (!0u128 << (p + 1))).collect();

    let depth_limit = depth_limit_opt.unwrap_or(p_count);

    // Tasks: all pairs (a,b), a<b  (depth-2 prefixes).
    let mut tasks: Vec<(usize, usize)> = Vec::new();
    for a in 0..p_count {
        for b in (a + 1)..p_count {
            tasks.push((a, b));
        }
    }

    let threads = if threads_req == 0 {
        std::thread::available_parallelism().map(|v| v.get()).unwrap_or(1)
    } else {
        threads_req
    };

    let max_depth_arr = p_count + 2;
    let next_task = Arc::new(AtomicUsize::new(0));
    let done_tasks = Arc::new(AtomicU64::new(0));
    let done_state = Arc::new((Mutex::new(false), Condvar::new()));
    let phase_start = t0;
    let label_owned = label.to_string();
    let tasks_len = tasks.len() as u64;

    // Worker + reporter scoped threads.
    let worker_results: Vec<(Vec<u128>, Vec<u64>)> = std::thread::scope(|scope| {
        // reporter: waits on a condvar with a 60 s timeout, prints
        // progress every 60 s, and wakes promptly when done is set.
        let rep_done = Arc::clone(&done_state);
        let rep_tasks = Arc::clone(&done_tasks);
        let rep_label = label_owned.clone();
        let reporter = scope.spawn(move || {
            let (lock, cvar) = &*rep_done;
            let mut guard = lock.lock().unwrap();
            while !*guard {
                let (g, _timeout) = cvar
                    .wait_timeout(guard, std::time::Duration::from_secs(60))
                    .unwrap();
                guard = g;
                if *guard {
                    break;
                }
                let el = phase_start.elapsed().as_secs_f64();
                println!(
                    "[progress] {} elapsed={:.1}s tasks_done={}/{} threads={}",
                    rep_label,
                    el,
                    rep_tasks.load(Ordering::Relaxed),
                    tasks_len,
                    threads
                );
                use std::io::Write;
                let _ = std::io::stdout().flush();
            }
        });

        let mut handles = Vec::new();
        for _tid in 0..threads {
            let next_task_c = Arc::clone(&next_task);
            let done_tasks_c = Arc::clone(&done_tasks);
            let bad_ref = &bad;
            let pair_ref = &pair_base;
            let greater_ref = &greater;
            let tasks_ref = &tasks;
            let handle = scope.spawn(move || {
                let mut local_sums: Vec<u128> = vec![0u128; max_depth_arr];
                let mut local_counts: Vec<u64> = vec![0u64; max_depth_arr];
                let mut stack: [usize; 128] = [0usize; 128];
                loop {
                    let idx = next_task_c.fetch_add(1, Ordering::Relaxed);
                    if idx >= tasks_ref.len() {
                        break;
                    }
                    let (a, b) = tasks_ref[idx];
                    if depth_limit >= 2 {
                        stack[0] = a;
                        stack[1] = b;
                        let s_mask = (1u128 << a) | (1u128 << b);
                        dfs(
                            bad_ref,
                            pair_ref,
                            p_count,
                            all_mask,
                            greater_ref,
                            &mut stack,
                            2,
                            b,
                            0u128,
                            s_mask,
                            depth_limit,
                            &mut local_sums,
                            &mut local_counts,
                        );
                    }
                    done_tasks_c.fetch_add(1, Ordering::Relaxed);
                }
                (local_sums, local_counts)
            });
            handles.push(handle);
        }
        let mut results = Vec::new();
        for h in handles {
            match h.join() {
                Ok(r) => results.push(r),
                Err(_) => panic!("worker thread panicked"),
            }
        }
        {
            let (lock, cvar) = &*done_state;
            *lock.lock().unwrap() = true;
            cvar.notify_all();
        }
        let _ = reporter.join();
        results
    });

    // Merge.  Depths 0 and 1 are not covered by pair tasks; add them
    // analytically (F=0 there, so L = P-depth for every such set).
    let mut handshake_sums: Vec<u128> = vec![0u128; max_depth_arr];
    let mut node_counts: Vec<u64> = vec![0u64; max_depth_arr];
    handshake_sums[0] = p_count as u128;
    node_counts[0] = 1;
    if depth_limit >= 1 {
        node_counts[1] = p_count as u64;
        handshake_sums[1] = (p_count as u128) * ((p_count - 1) as u128);
    }
    for (sums, counts) in &worker_results {
        for d in 0..max_depth_arr {
            handshake_sums[d] += sums[d];
            node_counts[d] += counts[d];
        }
    }

    // Handshake layers with divisibility check.
    let mut layers: Vec<u128> = vec![0u128; max_depth_arr];
    layers[0] = 1;
    // k ranges 1..=depth_limit+1 (sum over depth k-1 sets).  In full mode
    // depth_limit=P, but we trim trailing zeros below.
    let k_top = std::cmp::min(depth_limit + 1, p_count + 1);
    for k in 1..=k_top {
        let s = handshake_sums[k - 1];
        if s % (k as u128) != 0 {
            return Err(format!(
                "DIVISIBILITY FAILURE n={} k={}: sum={} not divisible by {}",
                n, k, s, k
            ));
        }
        layers[k] = s / (k as u128);
    }

    // Cross-check handshake vs direct counts on enumerated depths.
    // Full mode: depths 0..=p_count all enumerated (counts beyond max
    // safe size are zero).  Target mode: depths 0..=depth_limit.
    let check_top = if depth_limit_opt.is_some() { depth_limit } else { p_count };
    for k in 0..=check_top {
        if layers[k] != node_counts[k] as u128 {
            // In target mode layer k=depth_limit+? is not in this loop.
            // In full mode layers beyond the loop were computed for k_top
            // only; counts there are 0 and layer should be 0.
            return Err(format!(
                "HANDSHAKE/DIRECT MISMATCH n={} k={}: handshake={} direct={}",
                n, k, layers[k], node_counts[k]
            ));
        }
    }
    if depth_limit_opt.is_none() {
        // full: also ensure the first unenumerated-looking layer (k_top)
        // if computed is zero beyond max, and trimmed below handles it.
        if k_top <= p_count && layers[k_top] != node_counts[k_top] as u128 {
            // node_counts[k_top] may be 0 if k_top is beyond max size+? ;
            // layers[k_top] computed from sums at depth k_top-1.
            // Only flag if both were actually enumerated: depth k_top
            // was enumerated in full mode (limit=P>=k_top when k_top<=P).
            return Err(format!(
                "HANDSHAKE/DIRECT MISMATCH(extra) n={} k={}: handshake={} direct={}",
                n, k_top, layers[k_top], node_counts[k_top]
            ));
        }
    }

    let total_nodes: u128 = node_counts.iter().map(|&c| c as u128).sum();
    let seconds = t0.elapsed().as_secs_f64();

    // Trim layers to last nonzero (keep at least index 0).
    let mut last_nz = 0usize;
    for k in 0..layers.len() {
        if layers[k] != 0 {
            last_nz = k;
        }
    }
    layers.truncate(last_nz + 1);
    // For target mode we must retain up to kmax even if... kmax layer is
    // nonzero in practice; caller handles required length.

    Ok(Phase {
        n,
        p_count,
        depth_limit,
        kmax: layers.len().saturating_sub(1),
        layers,
        direct: node_counts,
        forbidden_f,
        threads,
        seconds,
        total_nodes,
    })
}

fn print_phase(ph: &Phase, full: bool) {
    println!(
        "n={} P={} threads={} seconds={:.3} F_n={} total_nodes_enumerated={}",
        ph.n, ph.p_count, ph.threads, ph.seconds, ph.forbidden_f, ph.total_nodes
    );
    if full {
        let total: u128 = ph.layers.iter().sum();
        print!("  layers (k:N_k):");
        for (k, v) in ph.layers.iter().enumerate() {
            print!(" {}:{}", k, v);
        }
        println!();
        println!("  total (sum_k N_k) = {}", total);
        if let Some(exp) = expected_total(ph.n) {
            println!("  expected total    = {}  ok={}", exp, total == exp);
        }
        // divisibility already enforced inside run_phase; state it here.
        println!("  divisibility: all handshake sums divisible by k (checked)");
        println!("  direct DFS counts match handshake layers: true (checked)");
    } else {
        print!("  layers (k:N_k):");
        for (k, v) in ph.layers.iter().enumerate() {
            print!(" {}:{}", k, v);
        }
        println!();
        println!("  divisibility: all handshake sums divisible by k (checked)");
    }
    use std::io::Write;
    let _ = std::io::stdout().flush();
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let mut single_n: Option<usize> = None;
    let mut single_kmax: Option<usize> = None;
    let mut threads_req: usize = 0;
    let mut i = 1;
    while i < args.len() {
        match args[i].as_str() {
            "--n" => {
                i += 1;
                single_n = Some(args[i].parse().expect("--n needs int"));
            }
            "--kmax" => {
                i += 1;
                single_kmax = Some(args[i].parse().expect("--kmax needs int"));
            }
            "--threads" => {
                i += 1;
                threads_req = args[i].parse().expect("--threads needs int");
            }
            other => {
                eprintln!("unknown arg: {}", other);
                std::process::exit(2);
            }
        }
        i += 1;
    }

    if let Some(n) = single_n {
        let (depth_limit, full) = match single_kmax {
            Some(km) => (Some(km - 1), false),
            None => (None, true),
        };
        let label = format!("n={} single", n);
        match run_phase(n, depth_limit, threads_req, &label) {
            Ok(ph) => {
                print_phase(&ph, full);
                if full {
                    if let Some(exp) = expected_total(n) {
                        let total: u128 = ph.layers.iter().sum();
                        if total != exp {
                            eprintln!("TOTAL MISMATCH n={} got {} expected {}", n, total, exp);
                            std::process::exit(1);
                        }
                    }
                }
            }
            Err(e) => {
                eprintln!("ERROR: {}", e);
                std::process::exit(1);
            }
        }
        return;
    }

    // ---------- Full run: regressions n=2..8, then target n=11 kmax=6 ----------
    let overall0 = Instant::now();
    println!("Kyouen handshake counter (Rust, std only)");
    println!("threads (available_parallelism) = {}", {
        let t = std::thread::available_parallelism().map(|v| v.get()).unwrap_or(1);
        if threads_req != 0 { threads_req } else { t }
    });
    use std::io::Write;
    let _ = std::io::stdout().flush();

    let mut reg_json_parts: Vec<String> = Vec::new();
    let mut per_layer_parts: Vec<String> = Vec::new();
    let mut all_ok = true;

    for n in 2usize..=8 {
        println!("--- regression n={} (full enumeration, handshake layers) ---", n);
        let _ = std::io::stdout().flush();
        let label = format!("n={} regression", n);
        let ph = match run_phase(n, None, threads_req, &label) {
            Ok(ph) => ph,
            Err(e) => {
                eprintln!("ERROR regression n={}: {}", n, e);
                std::process::exit(1);
            }
        };
        print_phase(&ph, true);
        let total: u128 = ph.layers.iter().sum();
        let exp = expected_total(n).unwrap();
        let ok = total == exp;
        if !ok {
            all_ok = false;
        }
        if let Some(expf) = expected_f(n) {
            if ph.forbidden_f != expf {
                all_ok = false;
                eprintln!("F_{} mismatch got {} expected {}", n, ph.forbidden_f, expf);
            }
        }
        reg_json_parts.push(format!(
            "{{\"n\": {}, \"total\": {}, \"expected\": {}, \"ok\": {}, \"seconds\": {:.3}}}",
            n, total, exp, ok, ph.seconds
        ));
        let arr: Vec<String> = ph.layers.iter().map(|v| v.to_string()).collect();
        per_layer_parts.push(format!("\"{}\": [{}]", n, arr.join(", ")));
    }

    // Target
    println!("--- target n=11 kmax=6 (handshake route) ---");
    let _ = std::io::stdout().flush();
    let target_start = Instant::now();
    let ph11 = match run_phase(11, Some(5), threads_req, "n=11 target kmax=6") {
        Ok(ph) => ph,
        Err(e) => {
            eprintln!("ERROR target: {}", e);
            std::process::exit(1);
        }
    };
    let _ = target_start;
    print_phase(&ph11, false);
    // layers must contain 0..=6
    if ph11.layers.len() < 7 {
        eprintln!("ERROR target layers too short: {:?}", ph11.layers);
        std::process::exit(1);
    }
    let expected_1_5: [u128; 5] = [121, 7260, 287980, 8399740, 187879156];
    for k in 1..=5u128 {
        let got = ph11.layers[k as usize];
        let exp = expected_1_5[(k - 1) as usize];
        println!("  check N_{} = {} expected {} ok={}", k, got, exp, got == exp);
        if got != exp {
            all_ok = false;
        }
    }
    println!("  N_6 = {}  (new number)", ph11.layers[6]);
    println!("  target wall time seconds = {:.3}", ph11.seconds);
    if let Some(expf) = expected_f(11) {
        println!("  F_11 = {} expected {} ok={}", ph11.forbidden_f, expf, ph11.forbidden_f == expf);
        if ph11.forbidden_f != expf {
            all_ok = false;
        }
    }

    if !all_ok {
        eprintln!("ERROR: some regression/target check failed");
        std::process::exit(1);
    }

    // results.json
    let mut layers_obj_parts: Vec<String> = Vec::new();
    for k in 0..=6u128 {
        layers_obj_parts.push(format!("\"{}\": {}", k, ph11.layers[k as usize]));
    }
    let json = format!(
        "{{\n  \"regressions\": [{}],\n  \"per_layer\": {{{}}},\n  \"target\": {{\"n\": 11, \"kmax\": 6, \"layers\": {{{}}}, \"threads\": {}, \"seconds\": {:.3}}}\n}}\n",
        reg_json_parts.join(", "),
        per_layer_parts.join(", "),
        layers_obj_parts.join(", "),
        ph11.threads,
        ph11.seconds
    );
    std::fs::write("results.json", &json).expect("write results.json");
    println!("wrote results.json");
    println!("overall wall time seconds = {:.3}", overall0.elapsed().as_secs_f64());
    println!("ALL CHECKS PASSED");
}
