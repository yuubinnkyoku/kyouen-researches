from pathlib import Path
p=Path('scratch/core-completion-round32/scripts/finalize_candidates.py')
s=p.read_text()
old="    for x in rows:\n        f.write(f\"{x['c']}\\t{100-x['c']}\\t{x['lex_pair'][0]}\\t{x['lex_pair'][1]}\\t{x['r']}\\t{x['candidates']}\\t{x['status']}\\t{x['exact_complete_for_this_core']}\\t{x['additional_solutions_count']}\\t{x['elapsed_s']}\\t{x['branches']}\\t{x['conflicts']}\\t{';'.join(k['kind']+(':'+str(k.get('index',k.get('hit_step'))) for k in x['additional_solution_kinds'])}\\n\")"
new="    for x in rows:\n        ks = ';'.join(str(k['kind']) + ':' + str(k.get('index', k.get('hit_step'))) for k in x['additional_solution_kinds'])\n        vals = [x['c'], 100-x['c'], x['lex_pair'][0], x['lex_pair'][1], x['r'], x['candidates'], x['status'], x['exact_complete_for_this_core'], x['additional_solutions_count'], x['elapsed_s'], x['branches'], x['conflicts'], ks]\n        f.write('\\t'.join(str(v) for v in vals) + '\\n')"
assert old in s
p.write_text(s.replace(old,new))
