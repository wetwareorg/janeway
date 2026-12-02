import os, subprocess
p=os.path.join(os.environ['JANEWAY_SRC'],'intervals.js')
js=r'''const {merge}=require(process.argv[1]);const v=[-Number.MAX_VALUE,-1,-Number.MIN_VALUE,-0,0,Number.MIN_VALUE,1,Number.MAX_VALUE];const encode=z=>JSON.stringify(z,(_,x)=>Object.is(x,-0)?'-0':x);
function run(){for(const a of v)for(const b of v){try{const y=merge([[a,b]]);if(!Array.isArray(y)||y.length!==1||!Array.isArray(y[0])||y[0].length!==2||!Object.is(y[0][0],a)||!Object.is(y[0][1],b))return {input:encode([[a,b]]),output:encode(y)};}catch(e){return {input:encode([[a,b]]),error:String(e)};}}}
const w=run();console.log(JSON.stringify({verdict:w?'fail':'pass',witness:w||{cases:v.length**2}}));'''
subprocess.run(['node','-e',js,p],check=True)