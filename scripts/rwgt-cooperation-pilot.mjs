#!/usr/bin/env node
// RWGT cooperation pilot: illustrative repeated economic/social exchange, NOT a war model.
// No empirical calibration, religious population labels, predictions, or normative ranking.
// C = cooperate; D = withhold cooperation. Standard arbitrary PD utility (3,0,5,1).
// Exact expectations via four-state transitions, not Monte Carlo estimates.
// Run: node scripts/rwgt-cooperation-pilot.mjs
function simulate(a,b,rounds=40,error=.02){
 if(!Number.isInteger(rounds)||rounds<1||rounds>10000||!Number.isFinite(error)||error<0||error>.5||[a,b].some(s=>!Array.isArray(s)||s.length!==3||s.some(x=>!Number.isFinite(x)||x<0||x>1)))throw Error("Invalid model inputs");
 // Each strategy = cooperation probabilities initially, after opponent C, after opponent D.
 const payA=[3,0,5,1],payB=[3,5,0,1];
 const flip=p=>error+(1-2*error)*p;
 const joint=(p,q)=>[p*q,p*(1-q),(1-p)*q,(1-p)*(1-q)];
 let state=joint(flip(a[0]),flip(b[0])),tot=[0,0,0,0];
 for(let t=0;t<rounds;t++){
  for(let i=0;i<4;i++)tot[i]+=state[i];
  let next=[0,0,0,0];
  for(let i=0;i<4;i++){const j=joint(flip(a[i%2===0?1:2]),flip(b[i<2?1:2]));for(let k=0;k<4;k++)next[k]+=state[i]*j[k]}
  state=next;
 }
 const f=tot.map(x=>x/rounds),dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
 return {a:dot(f,payA),b:dot(f,payB),mutualCooperation:f[0],unilateralExposure:f[1],mutualWithdrawal:f[3],distribution:f};
}
const strategies={"unconditional":[1,1,1],"withdrawal":[0,0,0],"reciprocal":[1,1,0],"repair":[1,1,0.1]};
function mixed(s,hostile=.25,error=.02,rounds=40){
 if(!Number.isFinite(hostile)||hostile<0||hostile>1)throw Error("Invalid counterpart weight");
 const x=simulate(s,strategies.reciprocal,rounds,error),y=simulate(s,strategies.withdrawal,rounds,error);
 return Object.fromEntries(["a","b","mutualCooperation","unilateralExposure","mutualWithdrawal"].map(k=>[k,(1-hostile)*x[k]+hostile*y[k]]));
}
const near=(a,b)=>Math.abs(a-b)<1e-9;
const tests=[
 ["C vs C exact",near(simulate(strategies.unconditional,strategies.unconditional,40,0).a,3)],
 ["C vs D exact",near(simulate(strategies.unconditional,strategies.withdrawal,40,0).b,5)&&near(simulate(strategies.unconditional,strategies.withdrawal,40,0).a,0)],
 ["reciprocal vs D exact",near(simulate(strategies.reciprocal,strategies.withdrawal,40,0).a,39/40)],
 ["reciprocal mutual peace",near(simulate(strategies.reciprocal,strategies.reciprocal,40,0).mutualCooperation,1)],
 ["probability conservation",Object.values(strategies).every(a=>Object.values(strategies).every(b=>near(simulate(a,b).distribution.reduce((s,x)=>s+x,0),1)))],
 ["symmetry",near(simulate(strategies.repair,strategies.reciprocal).a,simulate(strategies.reciprocal,strategies.repair).b)],
 ["all random at 50% error",near(simulate(strategies.repair,strategies.withdrawal,40,.5).mutualCooperation,.25)],
 ["mixture endpoints",near(mixed(strategies.repair,0).a,simulate(strategies.repair,strategies.reciprocal).a)&&near(mixed(strategies.repair,1).a,simulate(strategies.repair,strategies.withdrawal).a)]
];
if(tests.some(x=>!x[1]))throw Error("Tests failed");
console.log(JSON.stringify({assumptions:{rounds:40,error:.02,payoff:[3,0,5,1],repairProbability:.1,counterparts:"strict reciprocal or unconditional withdrawal"},tests,scenarios:[0,.25,.75,1].map(p=>({nonreciprocatingShare:p,results:Object.entries(strategies).map(([name,s])=>({name,...mixed(s,p)}))}))},null,2));
