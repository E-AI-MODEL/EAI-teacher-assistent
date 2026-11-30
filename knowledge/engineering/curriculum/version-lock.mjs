function canonical(value){if(value===null||typeof value!=="object")return value;if(Array.isArray(value))return value.map(canonical);return Object.fromEntries(Object.keys(value).sort().map(k=>[k,canonical(value[k])]));}

function versionInputs(data){
 const ids=new Set(data.crosswalk.old_goal_assessment.map(x=>x.goal_id));
 const baseline=data.old.records.filter(g=>ids.has(g.id)).map(g=>({id:g.id,source_id:g.source_id,source_locator:g.source_locator,source_snapshot_blob:g.source_snapshot_blob,source_text_revision:g.source_text_revision,source_paragraphs:g.source_paragraphs,original_statement:g.original_statement,actor:g.actor,goal_type:g.goal_type,context:g.context,edition:g.edition,domain:g.domain,legal_status:g.legal_status_as_of_2026_11_30,transition_until_exclusive:g.transition_until_exclusive})).sort((a,b)=>a.id.localeCompare(b.id));
 const revised=data.neu.records.map(g=>({id:g.id,source_id:g.source_id,source_locator:g.source_locator,original_statement:g.original_statement,edition:g.edition,learning_area:g.learning_area,domain:g.domain,context:g.context,legal_status:g.legal_status_as_of_2026_11_30,in_force_from:g.in_force_from,transition_period_end:g.transition_period_end,subgoals:g.subgoals})).sort((a,b)=>a.id.localeCompare(b.id));
 const relations=data.crosswalk.relations.slice().sort((a,b)=>a.id.localeCompare(b.id));
 return canonical({baseline,revised,relations,old_assessment:data.crosswalk.old_goal_assessment,new_assessment:data.crosswalk.new_subgoal_assessment,applicability:{version:data.contract.version,as_of:data.contract.as_of,transition_rule:data.contract.transition_rule,area_registry:data.contract.area_registry,knowledge_reuse_contract:data.contract.knowledge_reuse_contract}});
}

function checkVersionLock(data,lock){
 const actual=versionInputs(data),expected=lock?.comparison_inputs;
 const reasons=[];
 if(!expected||lock.status!=="author_candidate_not_independently_reviewed")reasons.push("missing_or_invalid_lock");
 for(const key of ["baseline","revised","relations","old_assessment","new_assessment","applicability"]){
   if(JSON.stringify(actual[key])!==JSON.stringify(expected?.[key]))reasons.push("changed_"+key);
 }
 return {status:reasons.length?"stale_requires_reassessment":"candidate_snapshot_unchanged",reasons,automatic_reuse_allowed:false,release_claim:false};
}

function runVersionTests(data,lock){
 const tests=[];function check(name,condition){tests.push({name,passed:!!condition});}
 check("locked inputs match",checkVersionLock(data,lock).status==="candidate_snapshot_unchanged");
 check("matching version does not approve reuse",checkVersionLock(data,lock).automatic_reuse_allowed===false);
 const mutations={
 "baseline text drift":d=>d.old.records.find(g=>g.id==="NLVO-KD2006-01").source_paragraphs[0]+=" Gewijzigde eis.",
 "baseline revision drift":d=>d.old.records.find(g=>g.id==="NLVO-KD2006-01").source_text_revision++,
 "revised clause drift with same letter":d=>d.neu.records[2].subgoals[0].elaboration[0]+=" Gewijzigde uitwerking.",
 "revised actor drift":d=>d.neu.records[2].subgoals[0].actor="school",
 "revised school scope drift":d=>d.neu.records[2].subgoals[0].school_types.pop(),
 "havo-vwo addition drift":d=>d.neu.records[9].subgoals[0].additional_rows[0].elaboration.push("Gewijzigde aanvulling."),
 "unmapped target drift":d=>d.neu.records[0].subgoals[0].elaboration.push("Nieuwe bepaling."),
 "transition date drift":d=>d.contract.transition_rule.transition_until_exclusive="2032-08-01",
 "relation rationale drift":d=>d.crosswalk.relations[0].overlap+=" Gewijzigd.",
 "assessment drift":d=>d.crosswalk.new_subgoal_assessment[0].status="changed",
 "premature reuse status":d=>d.crosswalk.relations[0].reuse_status="approved_for_explicit_scope"
 };
 for(const [name,mutate] of Object.entries(mutations)){const d=JSON.parse(JSON.stringify(data));mutate(d);const r=checkVersionLock(d,lock);check(name,r.status==="stale_requires_reassessment"&&r.automatic_reuse_allowed===false);}
 check("absent lock fails closed",checkVersionLock(data,null).status==="stale_requires_reassessment");
 return {passed:tests.filter(t=>t.passed).length,total:tests.length,tests,scope:"Exacte vergelijking van de relevante broninhoud, context, relaties en toepassingsregels; geen inhoudelijke goedkeuring."};
}
export {checkVersionLock,runVersionTests};
