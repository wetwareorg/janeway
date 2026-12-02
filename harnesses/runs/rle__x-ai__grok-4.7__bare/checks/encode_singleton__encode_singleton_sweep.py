import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'rle.py')
s=importlib.util.spec_from_file_location('rle',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
wit=None
for i in list(range(0,128))+[160,255,256,1000,8364,0x1F600,0x10FFFF]:
    ch=chr(i)
    if len(ch)!=1: continue
    got=m.encode(ch)
    if got!='1'+ch:
        wit={'ch':ch,'ord':i,'got':got}; break
print(json.dumps({'verdict':'fail' if wit else 'pass','witness':wit or 'codepoints_sampled'}))