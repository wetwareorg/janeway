import os, subprocess
p=os.path.join(os.environ['JANEWAY_SRC'],'intervals.js')
js=r'''const {merge}=require(process.argv[1]);
const v=[-Number.MAX_VALUE,-1,-Number.MIN_VALUE,-0,0,Number.MIN_VALUE,1,Number.MAX_VALUE]; let s=807;
function pick(){s=(Math.imul(s,1664525)+1013904223)>>>0;return v[s>>>29];}
function run(){for(let i=0;i<6000;i++){const x=Array.from({length:i%25},()=>[pick(),pick()]);const original=JSON.stringify(x);try{const y=merge(x);if(!Array.isArray(y)||y.some((p,j)=>j>0&&!(y[j-1][0]<=p[0])))return {input:original,output:y};}catch(e){return {input:original,error:String(e)};}}}
const w=run(); console.log(JSON.stringify({verdict:w?'fail':'pass',witness:w||{cases:6000,seed:807}}));'''
subprocess.run(['node','-e',js,p],check=True)