import os, subprocess
p=os.path.join(os.environ['JANEWAY_SRC'],'intervals.js')
js=r'''const {merge}=require(process.argv[1]);
const a=[-0,4],b=[2,9],c=[1,6],d=[-5,-9];
function run(){for(const x of [[],[a],[b,a,c,a,d],[c,b,a],[d,a,b,c],[b,c,b,a]]){const snap=x.map(q=>q.slice());const encode=z=>JSON.stringify(z,(_,v)=>Object.is(v,-0)?'-0':v);const before=encode(snap);try{merge(x);}catch(e){return {before,error:String(e)};}if(x.length!==snap.length||snap.some((q,i)=>!x[i]||x[i].length!==2||!Object.is(q[0],x[i][0])||!Object.is(q[1],x[i][1])))return {before,after:encode(x)};}}
const w=run();console.log(JSON.stringify({verdict:w?'fail':'pass',witness:w||{cases:6,aliased:true}}));'''
subprocess.run(['node','-e',js,p],check=True)