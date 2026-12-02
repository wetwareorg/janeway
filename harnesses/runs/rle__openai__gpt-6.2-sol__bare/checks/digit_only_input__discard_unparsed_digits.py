import importlib.util,json,os,pathlib,random
p=pathlib.Path(os.environ['JANEWAY_SRC'])/'rle.py'
s=importlib.util.spec_from_file_location('rle',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
a=[chr(i) for i in range(0x110000) if chr(i).isdigit()]; r=random.Random(12); cases=['','²','²٣９','9'*5000]+a+[''.join(r.choices(a,k=r.randrange(1,80))) for _ in range(200)]
for x in cases:
 try: y=m.decode(x); ok=y==''; d=repr(y)[:80]
 except Exception as e: ok=False; d=type(e).__name__
 if not ok:
  print(json.dumps({'verdict':'fail','witness':{'prefix':x[:35],'length':len(x),'result_or_error':d}})); break
else: print(json.dumps({'verdict':'pass','witness':{'cases':len(cases)}}))