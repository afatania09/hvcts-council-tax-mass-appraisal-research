// Exercise all rendering and control handlers in a small deterministic DOM harness.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const html = fs.readFileSync("docs/index.html", "utf8");
const data = html.match(/<script type="application\/json" id="data">([\s\S]*?)<\/script>/)[1];
const js = html.match(/<script>\s*([\s\S]*?)<\/script>/)[1];
const elements = new Map();
class Element {
  constructor() {this.children=[];this.value="";this.textContent="";this.style={};this.handlers={};}
  append(...children){this.children.push(...children)}
  replaceChildren(...children){this.children=children;this.textContent=""}
  addEventListener(event,handler){this.handlers[event]=handler}
  get valueAsNumber(){return this.value===""?NaN:Number(this.value)}
  click(){this.handlers.click?.()}
}
const document = {getElementById(id){if(!elements.has(id))elements.set(id,new Element());return elements.get(id)},createElement(){return new Element()}};
const el = id => document.getElementById(id);
const set = (id,value) => {el(id).value=value;el(id).handlers.input?.()};
el("data").textContent=data;
for(const [id,value] of Object.entries({scope:"all",scenario:"central",sort:"count",search:"",recall:"90",fpr:".5",hours:"1.5",productive:"1200"}))el(id).value=value;
vm.runInNewContext(js,{document,Intl,URL,Blob,setTimeout,console});
assert.equal(el("charge-rows").children.length,4);
assert.equal(el("charge-rows").children[3].children[1].textContent,"£7,500");
assert.equal(el("stock").textContent,"25,945,040");
assert.equal(el("candidates").textContent,"223,444");
assert.equal(el("gross").textContent,"£814.2m");
assert.equal(el("table-count").textContent,"296 authorities shown");
assert.equal(el("authority-rows").children.length,296);
assert.equal(el("review-fte").textContent,"412.1");
set("scenario","lower");assert.equal(el("candidates").textContent,"87,423");
set("scenario","upper");assert.equal(el("candidates").textContent,"442,034");
set("scenario","central");set("scope","priority");assert.equal(el("table-count").textContent,"8 authorities shown");
set("scope","E09000020");assert.equal(el("candidates").textContent,"17,299");
set("scope","E06000053");assert.equal(el("candidates").textContent,"Withheld");assert.equal(el("review-fte").textContent,"Withheld");assert.equal(el("charge-rows").children[0].children[5].textContent,"Withheld");
set("scope","all");set("search","westminster");assert.equal(el("authority-rows").children.length,1);
set("search","");set("fpr","1");assert.equal(el("review-fte").textContent,"572.9");
console.log("Dashboard DOM-harness smoke tests passed (national, scenarios, scope, missing HPI, search, workload).");
