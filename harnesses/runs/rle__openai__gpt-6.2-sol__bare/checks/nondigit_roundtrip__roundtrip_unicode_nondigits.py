import importlib.util,itertools,json,os,pathlib,random
p=pathlib.Path(os.environ['JANEWAY_SRC'])/'rle.py'
s=importlib.util.spec_from_file_location('rle',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
r=random.Random(19); a='a\n\r\x00Ⅷ½四🙂\udfff\u0301'; cases=['','a'*100000+'½'*1000+'a']+[''.join(r.choice(a)*r.choice((1,2,9,10,100)) for _ in range(r.randrange(35))) for _ in range(200)]
for i,x in enumerate(itertools.chain(cases,filter(lambda c:not c.isdigit(),map(chr,range(0x110000))))):
 try: y=m.decode(m.encode(x)); ok=y==x; detail=repr(y[:35]) if isinstance(y,str) else repr(y)[:80]
 except Exception as e: ok=False; detail=type(e).__name__
 if not ok:
  print(json.dumps({'verdict':'fail','witness':{'case':i,'length':len(x),'prefix':x[:35],'result_or_error':detail}})); break
else: print(json.dumps({'verdict':'pass','witness':{'cases':i+1,'seed':19}}))