// ICM v0.1 demonstration ONLY: policy has no current legal/tax authority.

// Whole-number cents, bounded inputs, no external dependencies. Claims require independent prior verification.

'use strict';

function integerMoney(n){if(!Number.isSafeInteger(n)||n<0||n>1000000000)throw Error("Invalid nonnegative cents or demo overflow");return n;}

function exactShares(total,weights){
  integerMoney(total);
  if(!Array.isArray(weights)||!weights.length)throw Error("Weights missing");
  const seen=new Set();let denom=0;
  for(const w of weights){if(!w.id||seen.has(w.id)||!Number.isSafeInteger(w.weight)||w.weight<0||w.weight>1000000)throw Error("Invalid or duplicate weight");seen.add(w.id);denom+=w.weight;if(!Number.isSafeInteger(denom)||!Number.isSafeInteger(total*w.weight))throw Error("Demo arithmetic limit");}
  if(denom<=0)throw Error("Zero sum of weights");
  const raw=weights.map(w=>({id:w.id,amount:Math.floor(total*w.weight/denom),rem:(total*w.weight)%denom}));
  const floorSum=raw.reduce((s,x)=>s+x.amount,0);const remainder=total-floorSum;
  raw.sort((a,b)=>b.rem-a.rem||a.id.localeCompare(b.id));
  for(let k=0;k<remainder;k++)raw[k].amount++;
  return Object.fromEntries(raw.sort((a,b)=>a.id.localeCompare(b.id)).map(x=>[x.id,x.amount]));
}

const budgetBps={"icm_floor":800,"operations":600,"development":800,"reserve":800,"contributors":4900,"stakeholders":2100};

function allocatePool(total,claims){
  integerMoney(total);
  const statuses=new Set(["verified","disputed","rejected"]);
  if(!Array.isArray(claims)||claims.some(x=>!statuses.has(x.status)))throw Error("Invalid claims");
  const candidates=claims.filter(x=>x.status!=="rejected").map(x=>({id:x.id,weight:x.weight,status:x.status}));
  if(!candidates.length)return {paid:{},escrow:total};
  const split=exactShares(total,candidates);
  const paid={};let escrow=0;
  for(const x of candidates){if(x.status==="verified")paid[x.id]=split[x.id];else escrow+=split[x.id];}
  return {paid,escrow};
}

function allocateSurplus(netSurplusCents,contributorClaims,stakeholderClaims){
  integerMoney(netSurplusCents);
  if(Object.values(budgetBps).reduce((a,b)=>a+b,0)!==10000)throw Error("Bad bps policy");
  const buckets=exactShares(netSurplusCents,Object.entries(budgetBps).map(([id,weight])=>({id,weight})));
  const contributors=allocatePool(buckets.contributors,contributorClaims);
  const stakeholders=allocatePool(buckets.stakeholders,stakeholderClaims);
  const paidTotal=Object.values(contributors.paid).concat(Object.values(stakeholders.paid)).reduce((a,b)=>a+b,0);
  const funds={icm_floor:buckets.icm_floor,operations:buckets.operations,development:buckets.development,reserve:buckets.reserve};
  const fundTotal=Object.values(funds).reduce((a,b)=>a+b,0);
  const escrow=contributors.escrow+stakeholders.escrow;
  if(fundTotal+paidTotal+escrow!==netSurplusCents)throw Error("Nonconserving ledger");
  return {netSurplusCents,funds,contributors,stakeholders,escrow,conserved:true,policyBps:budgetBps};
}

function settleVictimFirst({collectedCents,claims,adjudicated,claimWindowClosed}){
  integerMoney(collectedCents);
  if(!Array.isArray(claims))throw Error("Invalid victim claims");
  const seen=new Set();
  for(const x of claims){integerMoney(x.verifiedDueCents);if(!x.id||seen.has(x.id))throw Error("Duplicate victim");seen.add(x.id);}
  if(!adjudicated)return {collectedCents,paid:{},remainingDue:Object.fromEntries(claims.map(x=>[x.id,x.verifiedDueCents])),escrow:collectedCents,preventionResearch:0,reason:"UNFINALIZED_REVIEW"};
  const due=claims.reduce((s,x)=>s+x.verifiedDueCents,0);
  const paidTotal=Math.min(due,collectedCents);
  const paid=due===0?{}:exactShares(paidTotal,claims.filter(x=>x.verifiedDueCents>0).map(x=>({id:x.id,weight:x.verifiedDueCents})));
  const remainingDue=Object.fromEntries(claims.map(x=>[x.id,x.verifiedDueCents-(paid[x.id]||0)]));
  const unpaid=Object.values(remainingDue).reduce((a,b)=>a+b,0);
  const residual=collectedCents-paidTotal;
  const preventionResearch=unpaid===0&&claimWindowClosed?residual:0;
  const escrow=residual-preventionResearch;
  if(paidTotal+escrow+preventionResearch!==collectedCents)throw Error("Victim conservation failed");
  return {collectedCents,paid,remainingDue,escrow,preventionResearch,reason:unpaid>0?"PARTIALLY_UNPAID":claimWindowClosed?"CLAIMS_FINALIZED":"OPEN_POTENTIAL_CLAIMS"};
}

function testAll(){
  const cases={};
  let d=allocateSurplus(100000,[{id:"founder",weight:7,status:"verified"},{id:"inventor2",weight:3,status:"verified"}],[{id:"capital",weight:1,status:"verified"}]);
  cases.budget100pc=d.funds.icm_floor===8000&&d.funds.operations===6000&&d.funds.development===8000&&d.funds.reserve===8000&&d.contributors.paid.founder===34300&&d.contributors.paid.inventor2===14700&&d.stakeholders.paid.capital===21000;
  cases.conservesRounding=allocateSurplus(103,[{id:"a",weight:1,status:"verified"},{id:"b",weight:1,status:"verified"}],[{id:"c",weight:1,status:"verified"}]).conserved;
  let x=allocateSurplus(100000,[{id:"a",weight:4,status:"verified"},{id:"b",weight:6,status:"disputed"}],[{id:"c",weight:1,status:"verified"}]);
  cases.disputedHeld=x.escrow===29400&&x.contributors.paid.a===19600;
  cases.rejectedExcluded=allocateSurplus(100000,[{id:"a",weight:3,status:"verified"},{id:"fraud",weight:999,status:"rejected"}],[]).contributors.paid.a===49000;
  cases.unassignedEscrow=allocateSurplus(100000,[],[]).escrow===70000;
  let v=settleVictimFirst({collectedCents:150000,claims:[{id:"A",verifiedDueCents:60000},{id:"B",verifiedDueCents:30000}],adjudicated:true,claimWindowClosed:false});
  cases.openVictimWindow=v.paid.A===60000&&v.paid.B===30000&&v.escrow===60000&&v.preventionResearch===0;
  let w=settleVictimFirst({collectedCents:150000,claims:[{id:"A",verifiedDueCents:60000},{id:"B",verifiedDueCents:30000}],adjudicated:true,claimWindowClosed:true});
  cases.closedWindowResearch=w.preventionResearch===60000&&w.escrow===0;
  let shortage=settleVictimFirst({collectedCents:50000,claims:[{id:"A",verifiedDueCents:60000},{id:"B",verifiedDueCents:30000}],adjudicated:true,claimWindowClosed:true});
  cases.shortageVictimFirst=shortage.preventionResearch===0&&Object.values(shortage.remainingDue).reduce((a,b)=>a+b,0)===40000;
  let pending=settleVictimFirst({collectedCents:150000,claims:[{id:"A",verifiedDueCents:60000}],adjudicated:false,claimWindowClosed:true});
  cases.noPrematurePunishment=pending.preventionResearch===0&&pending.escrow===150000;
  cases.zeroVictimClaim=settleVictimFirst({collectedCents:0,claims:[],adjudicated:true,claimWindowClosed:true}).preventionResearch===0;
  let duplicate=false;try{settleVictimFirst({collectedCents:50,claims:[{id:"a",verifiedDueCents:1},{id:"a",verifiedDueCents:1}],adjudicated:true,claimWindowClosed:true})}catch(e){duplicate=true}cases.duplicateVictimsRejected=duplicate;
  if(!Object.values(cases).every(Boolean))throw Error("test failed: "+JSON.stringify(cases));
  return {tests:cases,budgetExample:d,victimsOpen:v,victimsClosed:w,shortage,pending};
}

if (typeof require !== 'undefined' && require.main===module) console.log(JSON.stringify(testAll(),null,2));

if(typeof module!=='undefined') module.exports={exactShares,allocateSurplus,settleVictimFirst,testAll};
