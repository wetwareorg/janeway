import importlib.util,json,os,pathlib,random
p=pathlib.Path(os.environ['JANEWAY_SRC'])/'rle.py'
s=importlib.util.spec_from_file_location('rle',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
r=random.Random(13); chars=[chr(i) for i in range(128)]+list('½Ⅷ🙂\ud800\u2003\ufe0f')+[chr(r.randrange(0x110000)) for _ in range(3000)]; n=0
for c in chars:
 if c.isdigit(): continue
 for t in ('','1a','²','0a\n'):
  x=c+t; n+=1
  try: y=m.decode(x); d={'returned':repr(y)[:80]}
  except ValueError: continue
  except Exception as e: d={'raised':type(e).__name__}
  print(json.dumps({'verdict':'fail','witness':{'input':x,**d}})); raise SystemExit
print(json.dumps({'verdict':'pass','witness':{'cases':n}}))