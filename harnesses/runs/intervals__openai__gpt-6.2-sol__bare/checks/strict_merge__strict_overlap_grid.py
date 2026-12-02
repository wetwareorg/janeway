import os, subprocess
p=os.path.join(os.environ['JANEWAY_SRC'],'intervals.js')
js=r'''const {merge}=require(process.argv[1]);const v=[-Number.MAX_VALUE,-2,-Number.MIN_VALUE,-0,0,Number.MIN_VALUE,2,Number.MAX_VALUE];let n=0;
function run(){for(const a of v)for(const b of v)for(const c of v)for(const d of v){if(!(a<=c&&c<b))continue;n++;const x=[[a,b],[c,d]];try{const y=merge(x);const expected=[[a,Math.max(b,d)]];if(JSON.stringify(y)!==JSON.stringify(expected))return {input:[[a,b],[c,d]],output:y,expected};}catch(e){return {input:[[a,b],[c,d]],error:String(e)};}}}
const w=run();console.log(JSON.stringify({verdict:w?'fail':'pass',witness:w||{cases:n}}));'''
subprocess.run(['node','-e',js,p],check=True)