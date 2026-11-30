import {readFileSync} from "node:fs";
import {runTests} from "./selection.mjs";
const dir=new URL("../../curriculum/",import.meta.url);
const load=name=>JSON.parse(readFileSync(new URL(name,dir),"utf8"));
const report=runTests({old:load("goals-baseline-2006.json"),neu:load("goals-revised-2026.json"),contract:load("applicability-contract.json"),crosswalk:load("crosswalk-2006-2026.json")});
console.log(JSON.stringify(report,null,2));
if(report.status!=="pass")process.exitCode=1;
