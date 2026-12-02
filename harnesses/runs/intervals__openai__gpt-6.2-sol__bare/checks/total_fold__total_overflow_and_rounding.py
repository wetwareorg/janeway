import os, subprocess
p=os.path.join(os.environ['JANEWAY_SRC'],'intervals.js')
js=r'''const {merge,total}=require(process.argv[1]);const m=Number.MAX_VALUE;const v=[-m,-2**0];'''.replace('const v=[-m,-2**0];','')+r'''
const v=[-m,-(2**53),-2,-Number.MIN_VALUE,-0,0,Number.MIN_VALUE,1,2,2**53,m];let s=61;function pick(){s=(Math.imul(s,1664525)+1013904223)>>>0;return v[(s>>>16)%v.length];}
function run(){const cases=[[],[[-m,m]],[[-m,m],[m,-m]],[[0,-m],[1,1],[2,m]],[[0,0],[1,1],[2,2**53]]];for(let i=0;i<3000;i++)cases.push(Array.from({length:i%16},()=>[pick(),pick()]));for(const x of cases){try{let expected=0;for(const [a,b] of merge(x.map(q=>q.slice())))expected+=(b-a+1);const got=total(x.map(q=>q.slice()));if(!Object.is(got,expected))return {input:x,got:String(got),expected:String(expected),type:typeof got};}catch(e){return {input:x,error:String(e)};}}}
const w=run();console.log(JSON.stringify({verdict:w?'fail':'pass',witness:w||{cases:3005,seed:61}}));'''
subprocess.run(['node','-e',js,p],check=True)