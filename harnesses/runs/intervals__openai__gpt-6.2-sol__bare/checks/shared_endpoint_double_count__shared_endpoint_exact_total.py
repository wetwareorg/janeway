import os, subprocess
p=os.path.join(os.environ['JANEWAY_SRC'],'intervals.js')
js=r'''const {total}=require(process.argv[1]);const x=[[1,3],[3,5]],seen=new Set();for(const [a,b] of x)for(let i=a;i<=b;i++)seen.add(i);let got,error;try{got=total(x);}catch(e){error=String(e);}console.log(JSON.stringify({verdict:got===6&&seen.size===5?'pass':'fail',witness:{total:String(got),type:typeof got,distinct:seen.size,error}}));'''
subprocess.run(['node','-e',js,p],check=True)