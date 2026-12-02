import json,os,pathlib,random,subprocess,sys
p=pathlib.Path(os.environ['JANEWAY_SRC'])/'rle.py'; p.read_bytes()
r=random.Random(28); a='encodeENCODE \t\n🙂éｅ'; modes=['encode','','decode','ENCODE','Encode',' encode','encode ','encode\n','encode\u00a0','enc','encoded','--encode','ｅｎｃｏｄｅ','еncode','encode\udc80','-']+[''.join(r.choices(a,k=r.randrange(1,16))) for _ in range(25)]
for mode in modes:
 args=[sys.executable,str(p),mode,'decode' if mode=='encode' else 'encode']; expected=b'121a' if mode=='encode' else b'aa'
 cp=subprocess.run(args,input=b'2a',capture_output=True,timeout=3)
 if cp.returncode or cp.stdout!=expected:
  print(json.dumps({'verdict':'fail','witness':{'mode':mode,'stdin':'2a','expected':expected.decode(),'returncode':cp.returncode,'stdout':repr(cp.stdout[:75]),'stderr_tail':repr(cp.stderr[-160:])}})); break
else: print(json.dumps({'verdict':'pass','witness':{'modes':len(modes),'stdin':'2a'}}))