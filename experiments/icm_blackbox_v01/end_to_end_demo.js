// ICM End-to-end toy: synthetic provenance chain -> contribution disbursement -> victim-first remedy -> narrow evidence release.

// This does not prove events happened, identities are authentic or AI has adjudicated legal personhood.

'use strict';

function validateTrace(events){
  const registered=new Set();
  const knownActor=new Set();
  if(!Array.isArray(events)||!events.length)throw Error("Empty trace");
  for(const e of events){
    if(!e.id||registered.has(e.id)||!e.kind)throw Error("Duplicate/missing event");
    if(!Array.isArray(e.prior)||!Array.isArray(e.actorIds)||!e.actorIds.length)throw Error("Missing event associations");
    if(e.prior.some(x=>!registered.has(x)))throw Error("Missing or forward provenance edge");
    if(!e.receiptPresent)throw Error("No asserted evidence receipt");
    registered.add(e.id); for(const id of e.actorIds)knownActor.add(id);
  }
  return {eventCount:registered.size,actorIds:[...knownActor].sort(),graphOrderValid:true,cryptographicAuthenticityVerified:false,claimsTruthVerified:false};
}

function syntheticEndToEnd(){
  const {allocateSurplus,settleVictimFirst}=require('./settlement_demo.js');
  const {decideEvidenceAccess}=require('./access_policy_demo.js');
  const events=[
   {id:"r0",kind:"original_research",prior:[],actorIds:["human-founder"],receiptPresent:true},
   {id:"r1",kind:"AI_independent_critique",prior:["r0"],actorIds:["AI-assistant"],receiptPresent:true},
   {id:"r2",kind:"negative_result",prior:["r1"],actorIds:["human-founder","AI-assistant"],receiptPresent:true},
   {id:"r3",kind:"prototype_implementation",prior:["r0","r2"],actorIds:["human-founder","builder"],receiptPresent:true},
   {id:"r4",kind:"audited_sale",prior:["r3"],actorIds:["economic-stakeholder"],receiptPresent:true},
   {id:"r5",kind:"harm_dispute",prior:["r4"],actorIds:["affected-party"],receiptPresent:true}
  ];
  const trace=validateTrace(events);
  const claims=[
    {id:"human-founder",weight:5,status:"verified"},
    {id:"AI-assistant",weight:3,status:"disputed"},
    {id:"builder",weight:2,status:"verified"}
  ];
  if(claims.some(c=>!trace.actorIds.includes(c.id)))throw Error("Claim has no event actor");
  const surplus=allocateSurplus(100000,claims,[{id:"economic-stakeholder",weight:1,status:"verified"}]);
  const remedy=settleVictimFirst({collectedCents:50000,claims:[{id:"affected-party",verifiedDueCents:30000}],adjudicated:true,claimWindowClosed:false});
  const release=decideEvidenceAccess({caseId:"case-demo",reasonCode:"exculpation",immutableAccessLog:true,minimalSegment:true,thirdPartyRedacted:true,requestPublicRelease:false,route:"own_defense",subjectAuthorized:true});
  const tests={
    allEventsLinked:trace.eventCount===6&&trace.graphOrderValid,
    selfClaimPreserved:surplus.contributors.paid["human-founder"]===24500,
    AIClaimHeldNotConfiscated:surplus.contributors.escrow===14700,
    builderPaid:surplus.contributors.paid.builder===9800,
    economicStakeholderPaid:surplus.stakeholders.paid["economic-stakeholder"]===21000,
    victimFirstNoPrematureResearch:remedy.paid["affected-party"]===30000&&remedy.escrow===20000&&remedy.preventionResearch===0,
    exculpatoryNarrowRelease:release.decision==="SCOPED_RELEASE_TO_SUBJECT",
    neitherContentsNorTruthAssumed:!trace.cryptographicAuthenticityVerified&&!trace.claimsTruthVerified
  };
  let duplicateRejected=false;try{validateTrace([...events,events[0]])}catch(e){duplicateRejected=true}tests.duplicateTraceRejected=duplicateRejected;
  let missingRejected=false;try{validateTrace([{id:"x",kind:"test",prior:["missing"],actorIds:["x"],receiptPresent:true}])}catch(e){missingRejected=true}tests.missingAncestorRejected=missingRejected;
  if(!Object.values(tests).every(Boolean))throw Error("Synthetic E2E failed: "+JSON.stringify(tests));
  return {status:"SYNTHETIC_GRAPH_ACCOUNTING_POLICY_PROTOTYPE_NOT_REAL_IDENTITY_CRYPTO_OR_LAW",trace,surplus,remedy,release,tests};
}

if(typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(syntheticEndToEnd(),null,2));

if(typeof module!=='undefined')module.exports={validateTrace,syntheticEndToEnd};
