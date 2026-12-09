import json
for name in ['census', 'grundy', 'guard']:
    a = json.load(open(f'../output/{name}_2_2_9.json'))
    b = json.load(open(f'../output/{name}_2_2_9_rerun.json'))
    for k in ['runtime_s']:
        a.pop(k, None); b.pop(k, None)
    print(name, 'byte-identical (ex-runtime):', json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True))
