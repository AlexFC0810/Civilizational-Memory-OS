#!/usr/bin/env node
// Structure and provenance check, NOT authentication or scholarly review.
// Usage: node scripts/verify-quran-edition.mjs quran.txt counts.json provenance.json [expected-sha256]
// Counts must be independently extracted/verified from Tanzil metadata XML.
// provenance.json: {"version":"1.1","type":"uthmani","format":"sura|aya|text","sourceUrl":"https://tanzil.net/download/","downloadDate":"YYYY-MM-DD","options":{"pauseMarks":true,"sajdahSigns":false,"rubSigns":false,"tatweel":true,"sequentialTanweens":false},"metadataSource":"https://tanzil.net/docs/Quran_Metadata"}
// Options above are illustrative; record the actual selected values, not defaults.
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
function validate(text,counts){
 if(!Array.isArray(counts)||!counts.length||counts.some(n=>!Number.isSafeInteger(n)||n<1)) throw Error("Invalid expected counts");
 const lines=text.split(/\r?\n/); let s=1,a=1,n=0;const comments=[];
 for(const line of lines){if(!line.trim())continue;if(line.startsWith("#")){comments.push(line);continue}
 const m=/^([1-9]\d*)\|([1-9]\d*)\|(.+)$/u.exec(line);
 if(!m||+m[1]!==s||+m[2]!==a||s>counts.length||!/\p{Script=Arabic}/u.test(m[3]))throw Error(`Malformed, missing or out-of-order record at expected ${s}:${a}`);
 n++;if(a===counts[s-1]){s++;a=1}else a++;
 }
 if(s!==counts.length+1||a!==1)throw Error("Incomplete verse sequence");
 const notice=comments.join("\n");
 if(!/Tanzil Project/i.test(notice)||!/Creative Commons Attribution 3\.0/i.test(notice))throw Error("Required source/license notice missing");
 return {chapters:counts.length,verses:n};
}
function main(){
 const [file,countsFile,provenanceFile,expected]=process.argv.slice(2);
 if(!file||!countsFile||!provenanceFile)throw Error("Supply source text, independently verified counts JSON, and provenance JSON");
 const raw=readFileSync(file), countsRaw=readFileSync(countsFile), provenanceRaw=readFileSync(provenanceFile);
 const hash=b=>createHash("sha256").update(b).digest("hex");
 const counts=JSON.parse(countsRaw), p=JSON.parse(provenanceRaw);
 if(!Array.isArray(counts)||counts.length!==114||counts.reduce((x,y)=>x+y,0)!==6236)throw Error("Expected 114 chapters and 6236 numbered verses in selected convention");
 if(p.version!=="1.1"||p.type!=="uthmani"||p.format!=="sura|aya|text"||p.sourceUrl!=="https://tanzil.net/download/"||!/^\d{4}-\d{2}-\d{2}$/.test(p.downloadDate)||p.metadataSource!=="https://tanzil.net/docs/Quran_Metadata")throw Error("Incomplete or mismatched provenance");
 for(const k of ["pauseMarks","sajdahSigns","rubSigns","tatweel","sequentialTanweens"])if(typeof p.options?.[k]!=="boolean")throw Error("Record actual download option "+k);
 const sha256=hash(raw);
 if(expected&&(!/^[a-f0-9]{64}$/i.test(expected)||sha256!==expected.toLowerCase()))throw Error("Fingerprint mismatch");
 const result=validate(new TextDecoder("utf-8",{fatal:true}).decode(raw),counts);
 console.log(JSON.stringify({status:"STRUCTURAL_PASS_NOT_AUTHENTICATED",...result,sha256,bytes:raw.length,metadataCountsSha256:hash(countsRaw),provenanceSha256:hash(provenanceRaw),provenance:p,expectedHashMatched:!!expected,review:"pending independent source and Arabic review"},null,2));
}
if(process.argv[2]==="--self-test"){
 const fixture="# Tanzil Project\n# Creative Commons Attribution 3.0\n1|1|ا\n1|2|ب\n2|1|ج\n";
 const tests=[["valid","# Tanzil Project\n# Creative Commons Attribution 3.0\n1|1|ا\n1|2|ب\n2|1|ج\n",[2,1],true],["duplicate","# Tanzil Project\n# Creative Commons Attribution 3.0\n1|1|ا\n1|1|ب\n2|1|ج\n",[2,1],false],["missing","# Tanzil Project\n# Creative Commons Attribution 3.0\n1|1|ا\n2|1|ج\n",[2,1],false],["no-license","# Creative Commons Attribution 3.0\n1|1|ا\n1|2|ب\n2|1|ج\n",[2,1],false],["non-Arabic","# Tanzil Project\n# Creative Commons Attribution 3.0\n1|1|x\n1|2|ب\n2|1|ج\n",[2,1],false],["incomplete","# Tanzil Project\n# Creative Commons Attribution 3.0\n1|1|ا\n1|2|ب\n",[2,1],false]];
 let failures=0;
 for(const [name,t,c,ok] of tests){let accepted;try{validate(t,c);accepted=true}catch{accepted=false}const pass=accepted===ok;console.log(name+": "+(pass?"PASS":"FAIL"));if(!pass)failures++}
 process.exitCode=failures?1:0;
}else{try{main()}catch(e){console.error(e.message);process.exitCode=1}}
