import importlib.util,itertools,json,os,pathlib,random
p=pathlib.Path(os.environ['JANEWAY_SRC'])/'rle.py'
s=importlib.util.spec_from_file_location('rle',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
r=random.Random(41); a='ab19²\x00\n🙂\ud800\u0301'
cases=['','aba','aabbbaa','🙂🙂a🙂']+[c*n+d+c for n in (1,9,10,99,100,999,1000,100000) for c,d in (('a','b'),('²','9'),('\ud800','🙂'))]+[''.join(r.choice(a) for _ in range(r.randrange(300))) for _ in range(500)]
for i,x in enumerate(cases):
 e=''.join(str(sum(1 for _ in g))+c for c,g in itertools.groupby(x))
 try: y=m.encode(x)
 except Exception as ex:
  print(json.dumps({'verdict':'fail','witness':{'case':i,'length':len(x),'prefix':x[:35],'raised':type(ex).__name__}})); break
 if y!=e:
  print(json.dumps({'verdict':'fail','witness':{'case':i,'length':len(x),'prefix':x[:35],'expected':e[:60],'got':repr(y)[:80]}})); break
else: print(json.dumps({'verdict':'pass','witness':{'cases':len(cases),'seed':41}}))