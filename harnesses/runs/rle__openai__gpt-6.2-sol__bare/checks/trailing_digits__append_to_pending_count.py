import importlib.util,json,os,pathlib,random
p=pathlib.Path(os.environ['JANEWAY_SRC'])/'rle.py'
s=importlib.util.spec_from_file_location('rle',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
r=random.Random(55); bases=['','²','1a','0a','1a²','1a9','٢🙂９','0\n','1a'+'9'*5000]; tails=['','0','²','９٣','9'*5000]+[''.join(r.choices('０23²٣',k=r.randrange(30))) for _ in range(60)]
n=0
for x in bases:
 try: expected=m.decode(x)
 except Exception: continue
 for t in tails:
  n+=1
  try: y=m.decode(x+t); ok=y==expected; d=repr(y)[:80]
  except Exception as e: ok=False; d=type(e).__name__
  if not ok:
   print(json.dumps({'verdict':'fail','witness':{'base_prefix':x[:35],'base_length':len(x),'suffix_prefix':t[:35],'suffix_length':len(t),'expected':repr(expected)[:80],'result_or_error':d}})); raise SystemExit
print(json.dumps({'verdict':'pass','witness':{'successful_base_suffix_pairs':n}}))