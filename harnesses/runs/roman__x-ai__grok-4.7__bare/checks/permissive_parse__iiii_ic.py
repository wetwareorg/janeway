import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'roman.py')
s=importlib.util.spec_from_file_location('roman',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
w={'IIII':m.from_roman('IIII'),'IC':m.from_roman('IC'),'to4':m.to_roman(4)}
ok=w['IIII']==4 and w['IC']==99 and w['to4']!='IIII'
print(json.dumps({'verdict':'pass' if ok else 'fail','witness':w}))