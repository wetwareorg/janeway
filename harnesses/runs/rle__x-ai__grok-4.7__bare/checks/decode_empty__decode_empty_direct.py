import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'rle.py')
s=importlib.util.spec_from_file_location('rle',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
outs=[m.decode(''), m.decode(''.join([])), m.decode(str())]
bad=[o for o in outs if o!='']
print(json.dumps({'verdict':'fail' if bad else 'pass','witness':bad or outs}))