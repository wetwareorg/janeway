import os, subprocess
p=os.path.join(os.environ['JANEWAY_SRC'],'intervals.js')
js="const {merge}=require(process.argv[1]); let y; try { y=merge([]); console.log(JSON.stringify({verdict:Array.isArray(y)&&y.length===0?'pass':'fail',witness:{input:[],type:typeof y,length:y?.length}})); } catch(e) { console.log(JSON.stringify({verdict:'fail',witness:String(e)})); }"
subprocess.run(['node','-e',js,p],check=True)