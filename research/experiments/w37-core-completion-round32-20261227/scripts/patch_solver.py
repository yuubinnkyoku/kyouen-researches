from pathlib import Path
p=Path('scratch/core-completion-round32/scripts/solve_cores.py')
s=p.read_text()
s=s.replace("class Collector(cp_model.CpSolverSolutionCallback):\n    def __init__(self, xs, cand, r, start):\n        super().__init__(); self.xs=xs; self.cand=cand; self.r=r; self.start=start; self.sols=[]; self.times=[]\n    def on_solution_callback(self):\n        t=time.time()-self.start\n        sel=[self.cand[j] for j,v in enumerate(self.xs) if self.Value(v)]\n        assert len(sel)==self.r,(len(sel),self.r)\n        self.sols.append(sorted(sel)); self.times.append(round(t,3))\n        print(f\"    solution #{len(self.sols)} t={t:.3f}s lines={sorted(sel)}\", flush=True)",
"class Collector(cp_model.CpSolverSolutionCallback):\n    def __init__(self, xs, cand, r, start, max_solutions):\n        super().__init__(); self.xs=xs; self.cand=cand; self.r=r; self.start=start; self.max_solutions=max_solutions; self.sols=[]; self.times=[]; self.limit_hit=False\n    def on_solution_callback(self):\n        t=time.time()-self.start\n        sel=[self.cand[j] for j,v in enumerate(self.xs) if self.Value(v)]\n        assert len(sel)==self.r,(len(sel),self.r)\n        self.sols.append(sorted(sel)); self.times.append(round(t,3))\n        print(f\"    solution #{len(self.sols)} t={t:.3f}s lines={sorted(sel)}\", flush=True)\n        if self.max_solutions is not None and len(self.sols)>=self.max_solutions:\n            self.limit_hit=True; self.StopSearch()")
s=s.replace("def solve_core(c, w, assets, time_limit, workers, enumerate_all, seed, exclude_known=True, extra_exclusions=()):",
"def solve_core(c, w, assets, time_limit, workers, enumerate_all, seed, exclude_known=True, extra_exclusions=(), max_solutions=10):")
s=s.replace("    col = Collector(xs, cand, r, start)\n    status = solver.Solve(model, col)",
"    col = Collector(xs, cand, r, start, max_solutions if enumerate_all else None)\n    status = solver.Solve(model, col)")
s=s.replace("               solutions=col.sols, solution_times=col.times,\n               solver_params=",
"               solutions=col.sols, solution_times=col.times,\n               limit_hit=col.limit_hit, max_solutions=max_solutions,\n               enumeration_complete=(status==cp_model.OPTIMAL and not col.limit_hit),\n               solver_params=")
s=s.replace("    ap.add_argument(\"--include-known\", action=\"store_true\")",
"    ap.add_argument(\"--include-known\", action=\"store_true\")\n    ap.add_argument(\"--max-solutions\", type=int, default=10)")
s=s.replace("        out, core = solve_core(c, assets[4][c], assets, args.time, args.workers, args.enumerate, args.seed,\n                               exclude_known=not args.include_known)",
"        if args.enumerate and args.workers != 1:\n            raise SystemExit('enumerate_all_solutions requires --workers 1')\n        out, core = solve_core(c, assets[4][c], assets, args.time, args.workers, args.enumerate, args.seed,\n                               exclude_known=not args.include_known, max_solutions=args.max_solutions)")
s=s.replace("        print(f\"[core c={c}] status={out['status']} elapsed={out['elapsed_s']}s solutions={len(out['solutions'])} branches={out['branches']} conflicts={out['conflicts']}\", flush=True)",
"        print(f\"[core c={c}] status={out['status']} elapsed={out['elapsed_s']}s solutions={len(out['solutions'])} limit_hit={out['limit_hit']} enumeration_complete={out['enumeration_complete']} branches={out['branches']} conflicts={out['conflicts']}\", flush=True)")
p.write_text(s)
