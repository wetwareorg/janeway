import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'roman.py')
s=importlib.util.spec_from_file_location('roman',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
exp={1:'I',4:'IV',9:'IX',40:'XL',90:'XC',400:'CD',900:'CM',3999:'MMMCMXCIX'}
bad={k:m.to_roman(k) for k,v in exp.items() if m.to_roman(k)!=v}
print(json.dumps({'verdict':'fail' if bad else 'pass','witness':bad if bad else exp}))