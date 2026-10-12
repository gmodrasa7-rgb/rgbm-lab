// Demonstration policy only: does NOT encrypt, record, verify signatures or enforce actual access.

// Actual compliance requires legal basis, audited key custody, recipient control and independent appeals.

'use strict';

function decideEvidenceAccess(r){
  const deny=code=>({decision:"DENY",code,rawMediaPublic:false});
  if(!r||!r.caseId||!r.reasonCode||!r.immutableAccessLog)return deny("MISSING_JUSTIFICATION_OR_LOG");
  if(!r.minimalSegment||!r.thirdPartyRedacted||r.requestPublicRelease)return deny("SCOPE_OR_THIRD_PARTY_PRIVACY");
  if(r.route==="own_defense"){
    if(!r.subjectAuthorized) return deny("SUBJECT_NOT_AUTHORIZED");
    return {decision:"SCOPED_RELEASE_TO_SUBJECT",code:"PROCEDURAL_DISCLOSURE_ONLY",rawMediaPublic:false};
  }
  if(r.route==="independent_review"){
    if(!r.lawfulIndependentOrder||!r.affectedPartyNoticeAndReview)return deny("NO_INDEPENDENT_ORDER_OR_NOTICE");
    if(!Array.isArray(r.approvals))return deny("APPROVALS_MISSING");
    const valid=r.approvals.filter(a=>["custodian","independent_reviewer","rights_advocate"].includes(a.role) && !!a.organization && a.organization!=="icm_operator");
    const roles=new Set(valid.map(a=>a.role)),orgs=new Set(valid.map(a=>a.organization));
    if(roles.size<2||orgs.size<2)return deny("CONFLICTED_OR_INSUFFICIENT_APPROVERS");
    return {decision:"SCOPED_RELEASE_TO_AUTHORIZED_FORUM",code:"TWO_INDEPENDENT_KEYS_ASSUMED_NOT_IMPLEMENTED",rawMediaPublic:false};
  }
  return deny("UNSUPPORTED_ROUTE");
}

function runEvidenceTests(){
  const base={caseId:"case-demo",reasonCode:"exculpatory_evidence",immutableAccessLog:true,minimalSegment:true,thirdPartyRedacted:true,requestPublicRelease:false,route:"own_defense",subjectAuthorized:true};
  const trusted={...base,route:"independent_review",lawfulIndependentOrder:true,affectedPartyNoticeAndReview:true,approvals:[{role:"custodian",organization:"vault-A"},{role:"independent_reviewer",organization:"tribunal-B"}]};
  const cases={
    ownEvidenceProtected:decideEvidenceAccess(base).decision==="SCOPED_RELEASE_TO_SUBJECT",
    centralOperatorDenied:decideEvidenceAccess({...trusted,approvals:[{role:"custodian",organization:"icm_operator"},{role:"independent_reviewer",organization:"icm_operator"}]}).decision==="DENY",
    independentThreshold:decideEvidenceAccess(trusted).decision==="SCOPED_RELEASE_TO_AUTHORIZED_FORUM",
    noticeRequired:decideEvidenceAccess({...trusted,affectedPartyNoticeAndReview:false}).decision==="DENY",
    thirdPartyProtected:decideEvidenceAccess({...base,thirdPartyRedacted:false}).decision==="DENY",
    notMassPublic:decideEvidenceAccess({...trusted,requestPublicRelease:true}).decision==="DENY",
    noUnloggedAccess:decideEvidenceAccess({...base,immutableAccessLog:false}).decision==="DENY",
    sameInstitutionDenied:decideEvidenceAccess({...trusted,approvals:[{role:"custodian",organization:"team-A"},{role:"independent_reviewer",organization:"team-A"}]}).decision==="DENY"
  };
  if(!Object.values(cases).every(Boolean))throw Error("Evidence access mock failure "+JSON.stringify(cases));
  return cases;
}

if(typeof require!=='undefined' && require.main===module) console.log(JSON.stringify(runEvidenceTests(),null,2));

if(typeof module!=='undefined')module.exports={decideEvidenceAccess,runEvidenceTests};
