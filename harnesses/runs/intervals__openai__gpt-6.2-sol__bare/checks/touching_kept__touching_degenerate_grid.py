import os, subprocess
p=os.path.join(os.environ['JANEWAY_SRC'],'intervals.js')
js=r'''const {merge}=require(process.argv[1]);const v=[-Number.MAX_VALUE,-2,-Number.MIN_VALUE,-0,0,Number.MIN_VALUE,2,Number.MAX_VALUE];let n=0;
function run(){for(const a of v)for(const b of v)for(const c of v){if(!(a<=b))continue;n++;const x=[[a,b],[b,c]],expected=JSON.stringify(x);try{const y=merge(x);if(JSON.stringify(y)!==expected)return {input:JSON.parse(expected),output:y};}catch(e){return {input:JSON.parse(expected),error:String(e)};}}}
const w=run();console.log(JSON.stringify({verdict:w?'fail':'pass',witness:w||{cases:n}}));'''
subprocess.run(['node','-e',js,p],check=True)