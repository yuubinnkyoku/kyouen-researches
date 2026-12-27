p='scratch/cycle-anchor-round37/solve_anchor.py'
s=open(p,encoding='utf-8').read()
s=s.replace("ap.add_argument('--seed',type=int,default=0)","ap.add_argument('--seed',type=int,default=0)\nap.add_argument('--fix_hint',action='store_true')\nap.add_argument('--repair_hint',action='store_true')")
s=s.replace("solver.parameters.random_seed=a.seed","solver.parameters.random_seed=a.seed\nif a.fix_hint: solver.parameters.fix_variables_to_their_hinted_value=True\nif a.repair_hint: solver.parameters.repair_hint=True")
s=s.replace("enumerate_all=a.enumerate_all,randomize=a.randomize,seed=a.seed,status=status_name","enumerate_all=a.enumerate_all,randomize=a.randomize,seed=a.seed,fix_hint=a.fix_hint,repair_hint=a.repair_hint,status=status_name")
open(p,'w',encoding='utf-8').write(s)
