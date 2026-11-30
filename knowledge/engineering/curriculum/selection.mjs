// Platformonafhankelijke selectie op een begrensde, gedocumenteerde bronmomentopname.
function isoDate(x){if(typeof x!=="string"||!/^\d{4}-\d{2}-\d{2}$/.test(x))return false;const d=new Date(x+"T00:00:00Z");return !Number.isNaN(d.getTime())&&d.toISOString().slice(0,10)===x;}

function selectCurriculum(q,data){
 const c=data.contract, rule=c.transition_rule;
 const reject=(status,reason)=>({status,reason,sets:[],school_adoption:"not_established",release_claim:false});
 if(!q||!isoDate(q.date))return reject("invalid_query","Een geldige peildatum is verplicht.");
 if(q.jurisdiction!=="NL-Europees")return reject("scope_not_imported","Voor deze jurisdictie is nog geen gecontroleerde selectie beschikbaar.");
 if(!["vmbo","havo","vwo"].includes(q.school_type))return reject("scope_not_imported","Voor deze schoolsoort is de toepasselijkheid nog niet afzonderlijk uitgewerkt.");
 if(q.phase!=="onderbouw")return reject("scope_not_imported","Voor de bovenbouw is een afzonderlijk programma en cohort vereist.");
 if(!["as-is","to-be","school-selected"].includes(q.view))return reject("invalid_query","Onbekende weergave.");
 if(!["snapshot","scenario"].includes(q.date_mode))return reject("invalid_query","Kies een gecontroleerde momentopname of een expliciet scenario.");
 if(q.date<c.date_semantics.known_rules_start)return reject("historical_scope_not_verified","Eerdere geconsolideerde versies moeten eerst worden gecontroleerd.");
 const future=q.date>c.as_of;
 if(future&&q.date_mode!=="scenario")return reject("source_refresh_required","De datum ligt na de gecontroleerde peildatum.");
 const area=c.area_registry.find(a=>a.id===q.area);
 if(!area)return reject("scope_not_imported","Voor dit leergebied is nog geen gecontroleerde doelset beschikbaar.");
 if(q.region!==undefined&&!["Fryslân","other"].includes(q.region))return reject("invalid_query","Onbekende regionale aanduiding.");
 if(future&&area.rule!=="transition")return reject("future_edition_not_imported","Toekomstige status voor dit leergebied nog niet vastgesteld in deze databank.");
 const old=data.old.records.filter(g=>g.domain===area.old_domain&&g.context.school_types.includes(q.school_type));
 const revised=data.neu.records.filter(g=>g.learning_area===area.new_area&&g.context.school_types.includes(q.school_type));
 function oldGoal(g){const variant=g.territorial_variants?.find(v=>v.jurisdiction==="NL-Europees");const source_paragraphs=variant?.source_paragraphs??g.source_paragraphs;return {id:g.id,source_id:g.source_id,source_locator:g.source_locator,source_paragraphs};}
 function newGoal(g){const subs=g.subgoals.filter(s=>s.school_types.includes(q.school_type)).map(s=>({id:s.id,actor:s.actor,original_statement:s.original_statement,elaboration:s.elaboration,school_types:s.school_types,additional_rows:s.additional_rows.filter(a=>a.school_types.includes(q.school_type))}));return {id:g.id,source_id:g.source_id,source_locator:g.source_locator,original_statement:g.original_statement,subgoals:subs};}
 const oldAllowed=area.rule!=="transition"||q.date<rule.transition_until_exclusive;
 const sets=[];
 if(oldAllowed&&old.length)sets.push({edition:"baseline_2006",status:area.rule==="transition"?"transition_allowed":"current_basis_in_snapshot",goals:old.map(oldGoal)});
 if(revised.length)sets.push({edition:"revised_2026",status:"current_law_in_snapshot",goals:revised.map(newGoal)});
 let selected;
 if(q.view==="school-selected"){
   const choice=q.school_choice;
   if(!choice||choice.area!==q.area||!["baseline_2006","revised_2026"].includes(choice.edition)||!isoDate(choice.valid_from)||choice.valid_from>q.date||choice.valid_until_exclusive!==undefined&&(!isoDate(choice.valid_until_exclusive)||choice.valid_until_exclusive<=q.date||choice.valid_until_exclusive<=choice.valid_from)||typeof choice.source_ref!=="string"||!choice.source_ref.trim()||!["reported_school_choice","scenario_choice"].includes(choice.status))return reject("school_choice_missing_or_out_of_scope","Een expliciete, datumgeldige keuze voor dit leergebied en herkomst is vereist.");
   if(choice.status==="scenario_choice"&&q.date_mode!=="scenario")return reject("scenario_not_actual","Een scenariokeuze is geen vastgestelde schoolkeuze.");
   if(future&&choice.status!=="scenario_choice")return reject("future_school_choice_unverified","Voor toekomstige selectie is een scenario nodig, geen actualiteitsclaim.");
   selected=sets.filter(s=>s.edition===choice.edition);
   if(!selected.length)return reject("edition_not_available","De opgegeven editie is niet toegestaan of nog niet beschikbaar binnen de geraadpleegde regels.");
 }else if(q.view==="to-be"){
   selected=sets.filter(s=>s.edition==="revised_2026");
   if(!selected.length)return reject("future_edition_not_imported","Vernieuwde doelset voor dit leergebied is nog niet gecontroleerd geïmporteerd.");
 }else selected=sets;
 if(!selected.length)return reject("scope_not_imported","Geen geïmporteerde doelen voor de gekozen context.");
 return {status:q.date_mode==="scenario"?"scenario_from_known_rules":"partial_source_snapshot",date:q.date,view:q.view,area:q.area,sets:selected,school_adoption:q.view==="school-selected"?q.school_choice.status:"not_established",notes:["Geen landelijke volledigheidsclaim; oude tekst uit oorspronkelijke publicatie en wijziging 2026, niet integraal geconsolideerd.","Geen individuele leerjaartoewijzing of automatische kennisoverdracht.",...(q.region==="Fryslân"?["Regionale Friese doelset valt buiten deze selectie; geen complete regionale onderwijsopdracht."]:[]),...(future?["Toekomstscenario op basis van bekende regels; herverifieer wetgeving."]:[])],release_claim:false};
}

function verifyCrosswalk(data){
 const issues=[],source=new Map(data.old.records.map(g=>[g.id,g])),target=new Map(data.neu.records.flatMap(g=>g.subgoals.map(s=>[s.id,{...s,area:g.learning_area}]))),seen=new Set(),pairs=new Set();
 const transition=data.old.records.filter(g=>g.legal_status_as_of_2026_11_30==="transition_allowed");
 for(const e of data.crosswalk.relations){
   const a=source.get(e.source_goal_id),b=target.get(e.target_goal_id),pair=e.source_goal_id+"|"+e.target_goal_id;
   if(seen.has(e.id)||pairs.has(pair))issues.push("duplicate:"+e.id);seen.add(e.id);pairs.add(pair);
   if(!a||!b){issues.push("endpoint:"+e.id);continue;}
   if(a.legal_status_as_of_2026_11_30!=="transition_allowed"||a.actor!==b.actor||b.actor!=="leerling"||a.domain.toLowerCase()!==b.area.toLowerCase())issues.push("scope_actor_area:"+e.id);
   if(e.scope?.jurisdiction!=="NL-Europees"||!e.scope.school_types?.length||e.scope.school_types.some(s=>!a.context.school_types.includes(s)||!b.school_types.includes(s)))issues.push("scope:"+e.id);
   if(e.relation_type!=="partial_content_overlap"||e.no_equivalence_claim!==true||e.reuse_status!=="not_authorized_for_automatic_migration"||e.review_status!=="author_candidate_not_independently_reviewed")issues.push("unapproved_claim:"+e.id);
   if(!e.overlap?.trim()||!e.residual_to_review?.trim()||e.evidence?.source?.source_id!==a.source_id||e.evidence.source.locator!==a.source_locator||!e.evidence.target?.length||e.evidence.target.some(k=>!b.elaboration[k.index]?.startsWith(k.clause+". ")||k.locator!==b.id+" / "+k.clause||k.source_id!=="stb-2026-198-art-ii"))issues.push("evidence:"+e.id);
 }
 for(const g of transition){const refs=data.crosswalk.old_goal_assessment.filter(x=>x.goal_id===g.id);const actual=data.crosswalk.relations.filter(e=>e.source_goal_id===g.id).map(e=>e.id);if(refs.length!==1||!actual.length||JSON.stringify(refs[0].candidate_relation_ids)!==JSON.stringify(actual))issues.push("old_coverage:"+g.id);}
 for(const [id,b] of target){const refs=data.crosswalk.new_subgoal_assessment.filter(x=>x.goal_id===id);const actual=data.crosswalk.relations.filter(e=>e.target_goal_id===id).map(e=>e.id);if(refs.length!==1||JSON.stringify(refs[0].candidate_relation_ids)!==JSON.stringify(actual)||refs[0].actor!==b.actor||JSON.stringify(refs[0].school_types)!==JSON.stringify(b.school_types)||b.actor==="school"&&refs[0].status!=="school_offer_not_learner_equivalence")issues.push("new_coverage:"+id);}
 if(data.crosswalk.old_goal_assessment.length!==transition.length||data.crosswalk.new_subgoal_assessment.length!==target.size)issues.push("assessment_count");
 return {ok:issues.length===0,issues,relation_count:seen.size,old_goal_count:transition.length,new_subgoal_count:target.size,scope:"structure_and_source_clause_reference_only"};
}

function runTests(data){
 const base={date:"2026-11-30",date_mode:"snapshot",jurisdiction:"NL-Europees",school_type:"vmbo",phase:"onderbouw",area:"NL",view:"as-is"};
 const s=(over={})=>selectCurriculum({...base,...over},data);
 const choice=(area,edition,extra={})=>({area,edition,valid_from:"2026-08-01",source_ref:"synthetic decision fixture",status:"reported_school_choice",...extra});
 const tests=[];function check(name,condition){tests.push({name,passed:!!condition});}
 check("as-is has two separate editions",s().sets.length===2&&s().school_adoption==="not_established");
 check("old Dutch count",s().sets[0].goals.length===10);
 check("new Dutch count",s().sets[1].goals.length===9);
 check("to-be no old edition",s({view:"to-be"}).sets.every(x=>x.edition==="revised_2026"));
 check("math counts old 9 new 8",s({area:"RW"}).sets.map(x=>x.goals.length).join(",")==="9,8");
 check("vmbo no havo-only subgoals",!s({view:"to-be"}).sets.flatMap(x=>x.goals).flatMap(g=>g.subgoals).some(t=>t.id==="NLVO-KD2026-06-C"||t.id==="NLVO-KD2026-06-D"||t.id==="NLVO-KD2026-09-D"));
 check("havo has three Dutch additions",s({view:"to-be",school_type:"havo"}).sets.flatMap(x=>x.goals).flatMap(g=>g.subgoals).filter(t=>t.school_types.join(",")==="havo,vwo").length===3);
 check("vmbo math has no additional rows",s({area:"RW",view:"to-be"}).sets.flatMap(x=>x.goals).flatMap(g=>g.subgoals).every(t=>!t.additional_rows.length));
 check("vwo math retains ten additional rows",s({area:"RW",view:"to-be",school_type:"vwo"}).sets.flatMap(x=>x.goals).flatMap(g=>g.subgoals).reduce((n,t)=>n+t.additional_rows.length,0)===10);
 check("no school choice inferred",s({view:"school-selected"}).status==="school_choice_missing_or_out_of_scope");
 check("explicit old choice only",s({view:"school-selected",school_choice:choice("NL","baseline_2006")}).sets.map(x=>x.edition).join()==="baseline_2006");
 check("explicit new choice only",s({view:"school-selected",school_choice:choice("RW","revised_2026"),area:"RW"}).sets.map(x=>x.edition).join()==="revised_2026");
 check("choice cannot bleed across learning areas",s({view:"school-selected",school_choice:choice("RW","baseline_2006")}).status==="school_choice_missing_or_out_of_scope");
 check("expired choice rejected",s({view:"school-selected",school_choice:choice("NL","baseline_2006",{valid_until_exclusive:"2026-11-30"})}).status==="school_choice_missing_or_out_of_scope");
 check("future choice cannot pass as current",s({view:"school-selected",date:"2027-01-01",date_mode:"scenario",school_choice:choice("NL","baseline_2006")}).status==="future_school_choice_unverified");
 check("scenario choice not current fact",s({view:"school-selected",school_choice:choice("NL","baseline_2006",{status:"scenario_choice"})}).status==="scenario_not_actual");
 check("last transition day old remains scenario",s({date:"2031-07-31",date_mode:"scenario"}).sets.length===2);
 check("first day after transition excludes old",s({date:"2031-08-01",date_mode:"scenario"}).sets.map(x=>x.edition).join()==="revised_2026");
 check("future old selection rejected at cutoff",s({date:"2031-08-01",date_mode:"scenario",view:"school-selected",school_choice:choice("NL","baseline_2006",{status:"scenario_choice"})}).status==="edition_not_available");
 check("future snapshot rejected",s({date:"2031-08-01"}).status==="source_refresh_required");
 check("past before verified window rejected",s({date:"2026-07-31"}).status==="historical_scope_not_verified");
 check("future remaining area not presumed",s({area:"EN",date:"2027-08-01",date_mode:"scenario"}).status==="future_edition_not_imported");
 check("current remaining area baseline",s({area:"EN"}).sets.length===1&&s({area:"EN"}).sets[0].edition==="baseline_2006");
 check("to-be missing content explicit",s({area:"EN",view:"to-be"}).status==="future_edition_not_imported");
 check("Caribbean selection not guessed",s({jurisdiction:"NL-BES"}).status==="scope_not_imported");
 check("Pro selection not guessed",s({school_type:"pro"}).status==="scope_not_imported");
 check("upper-secondary selection not guessed",s({phase:"bovenbouw"}).status==="scope_not_imported");
 check("invalid calendar date rejected",s({date:"2026-02-30"}).status==="invalid_query");
 check("European goal 37 contains 10 time periods and continuation, not BES",s({area:"MM"}).sets[0].goals.find(g=>g.id==="NLVO-KD2006-37").source_paragraphs.length===12&&!s({area:"MM"}).sets[0].goals.find(g=>g.id==="NLVO-KD2006-37").source_paragraphs.some(p=>p.startsWith("De leerling in Bonaire")));
 check("Fries regional gap visible",s({region:"Fryslân"}).notes.some(n=>n.includes("Friese doelset")));
 const valid=verifyCrosswalk(data);check("stored crosswalk references and scope",valid.ok);
 const mutations={
  "crosswalk missing target":d=>d.crosswalk.relations[0].target_goal_id="missing",
  "crosswalk premature reuse":d=>d.crosswalk.relations[0].reuse_status="approved_for_explicit_scope",
  "crosswalk unsupported equivalence":d=>d.crosswalk.relations[0].relation_type="equivalent_within_scope",
  "crosswalk wrong actor":d=>d.crosswalk.relations[0].target_goal_id="NLVO-KD2026-01-A",
  "crosswalk bad clause":d=>d.crosswalk.relations[0].evidence.target[0].index=999,
  "crosswalk duplicate pair":d=>d.crosswalk.relations.push({...d.crosswalk.relations[0],id:"duplicate"}),
  "crosswalk missing old coverage":d=>d.crosswalk.old_goal_assessment.pop(),
  "crosswalk missing new coverage":d=>d.crosswalk.new_subgoal_assessment.pop(),
  "crosswalk unsupported school scope":d=>d.crosswalk.relations[0].scope.school_types.push("pro")
 };
 for(const [name,mutate] of Object.entries(mutations)){const d=JSON.parse(JSON.stringify(data));mutate(d);check(name,!verifyCrosswalk(d).ok);}
 return {status:tests.every(t=>t.passed)?"pass":"fail",tests,passed:tests.filter(t=>t.passed).length,total:tests.length,crosswalk:valid,scope:"Uitgevoerde selectietests en negatieve structurele controles; geen onafhankelijke inhoudelijke beoordeling of juridische actualiteitsgarantie."};
}
export {selectCurriculum,verifyCrosswalk,runTests};
