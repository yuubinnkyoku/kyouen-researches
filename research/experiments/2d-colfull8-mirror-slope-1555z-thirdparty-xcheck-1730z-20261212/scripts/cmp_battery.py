import json
ok = True
for inst in ['3x6_9','3x7_9','3x9_9','3x11_9','5x10_15','5x11_15']:
    for mode in ['noflip','sym']:
        mine = json.load(open(f'output/bat_c8_{inst}_{mode}.json'))
        pub  = json.load(open(f'output/d_{inst}_{mode}.json'))
        diffs = [f for f in pub.keys() if f != 'ms' and mine.get(f) != pub.get(f)]
        ok = ok and not diffs
        print(inst, mode, 'DIFFS(excl ms):', diffs if diffs else 'NONE', '| ms', mine.get('ms'), 'vs pub', pub.get('ms'))
print('CMP_BATTERY_OK' if ok else 'CMP_BATTERY_BAD')
