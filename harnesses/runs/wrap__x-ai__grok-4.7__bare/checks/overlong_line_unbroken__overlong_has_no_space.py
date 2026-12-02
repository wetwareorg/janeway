import importlib.util, os, json
p = os.path.join(os.environ['JANEWAY_SRC'], 'wrap.py')
spec = importlib.util.spec_from_file_location('wrapmod', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
samples = ['abc def ghi', '  too-long  tiny', 'a\nbbbb\tcc', 'one']
bad = []
for s in samples:
    for w in (1, 2, 3):
        for line in m.wrap(s, w):
            if len(line) > w and (' ' in line or '\t' in line):
                bad.append({'s': s, 'w': w, 'line': line})
print(json.dumps({'verdict': 'fail' if bad else 'pass', 'witness': bad or {'samples': samples}}))
