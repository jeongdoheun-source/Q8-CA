const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path');
const file=name=>fs.readFileSync(path.join(__dirname,name),'utf8');
const source=file('index.html').split('<script>')[1].split('const $=id=>document.getElementById(id);')[0];
const {compile,readSeed,equationSeed,makeInitial,trace,readFormula}=new Function(source+'\nreturn {compile,readSeed,equationSeed,makeInitial,trace,readFormula};')();
const csv=file('rules96.csv').trim().split(/\r?\n/).slice(1);
assert.equal(csv.length,96);
for(const line of csv){
 const [key,a,b,sign,expr,code]=line.split(',');
 const r=readSeed(key),table=compile(r);
 assert.equal(equationSeed(r),key);
 assert.deepEqual(table,compile(readSeed('F1:'+expr)));
 assert.equal(table.length,512);
 for(let i=0;i<512;i++)assert.equal(table[i],Number(code[i%64]));
}
console.log('PASS 96 seeds x 512 inputs. Q1, F1 and CSV agree.');
const examples=['j*L-i*C+k*R','0*L+C*(-1+i+j+k)+(i-j-k)*R'];
for(const expr of examples)console.log(expr,equationSeed(readFormula(expr)));
console.log('R376923',equationSeed(readSeed('R376923')));
assert.deepEqual(compile(readSeed('R376923')),compile(readSeed('F1:'+examples[1])));
for (const line of csv.slice(0,4)){
 const [key]=line.split(',');
 for(const n of [5,61,120]){
 const x=makeInitial(n,'random',1151);
 console.log(key,n,Array.from(x.slice(0,5)).join(''),trace(readSeed(key),x,512,true).period);
 }
}
assert.equal(equationSeed(readFormula(examples[0])),'Q1-101607-LLL');
assert.equal(equationSeed(readFormula(examples[1])),'Q1-376923-LRL');
for (const [idx,expected] of [[0,[[0,20],[2,244],[2,240]]],[1,[[1,10],[2,122],[3,240]]],[2,[[0,20],[2,244],[2,240]]],[3,[[1,10],[2,122],[3,240]]]]){
 const rule=readSeed(csv[idx].split(',')[0]);
 [5,61,120].forEach((n,j)=>{
 const x=makeInitial(n,'random',1151);
 const p=trace(rule,x,512,true).period;
 assert.deepEqual([p.start,p.length],expected[j]);
 assert.equal(p.end,p.start+p.length);
 });
}
console.log('PASS all 12 checks and both exploratory formulas.');
