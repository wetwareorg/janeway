import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'rle.py')
s=importlib.util.spec_from_file_location('rle',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
got=m.encode('ab')
print(json.dumps({'verdict':'fail' if got!='1a1b' else 'pass','witness':{'ab':got,'ba':m.encode('ba'),'aA':m.encode('aA')}}))