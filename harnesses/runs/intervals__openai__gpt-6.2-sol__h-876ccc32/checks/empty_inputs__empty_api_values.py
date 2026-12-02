import json, os, subprocess, pathlib
SRC = os.environ['JANEWAY_SRC']
p = pathlib.Path(SRC) / 'intervals.js'
assert p.is_file()
js = '''const m=require(process.argv[1]);
const a=m.merge([]), b=m.total([]);
const ok=Array.isArray(a)&&a.length===0&&Object.is(b,0);
console.log(JSON.stringify({verdict:ok?'pass':'fail',witness:ok?2:{merge:String(a),total:String(b),array:Array.isArray(a)}}));'''
r = subprocess.run(['node', '-e', js, str(p.resolve())], capture_output=True, text=True, check=True, timeout=5)
print(json.dumps(json.loads(r.stdout)))