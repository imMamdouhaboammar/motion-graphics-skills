(function(root){
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
function validate(m){
 if(!m||typeof m.name!=='string'||!Number.isFinite(m.duration)||m.duration<=0||!Number.isFinite(m.fps)||m.fps<=0||!Number.isFinite(m.width)||m.width<=0||!Number.isFinite(m.height)||m.height<=0||!Array.isArray(m.scenes)||!m.scenes.length)throw Error('Invalid composition metadata');
 let last=0; for(const s of m.scenes){if(typeof s.name!=='string'||!Number.isFinite(s.start)||!Number.isFinite(s.end)||s.start<last-1e-6||s.end<=s.start||s.end>m.duration+1e-6)throw Error('Invalid or overlapping scene: '+s.name);last=s.end}
 return m;
}
function sceneAt(m,t){return m.scenes.find(s=>t>=s.start&&(t<s.end||t===m.duration&&Math.abs(s.end-t)<1e-6))||null}
function alignDuration(m,d){if(!Number.isFinite(d)||Math.abs(m.duration-d)>Math.max(.12,2/m.fps))throw Error('Render duration does not match scene timings');return m}
const roles=['Director','Typography','Motion','Timeline','Review','Layout','Timing','Assets','Compositor','Color','Sound','QA','Camera','Shapes','Easing','Cut','Text','Graphics','Spacing','Type','Visual','Mix','Transitions','Mask','Frame','Edit','Render','Motion 2','Review 2','Type 2','Timing 2','QA 2'];
const zones=['source','source','inspector','timeline','preview','bin','timeline','preview'];
function choreograph(m,t,n){const s=sceneAt(m,t);if(!s)return [];const p=clamp((t-s.start)/(s.end-s.start),0,1);return Array.from({length:clamp(Math.floor(n)||1,1,32)},(_,i)=>{const segment=p*3+(i%5)*.12, phase=Math.floor(segment), f=segment-phase;return {role:roles[i],scene:s.name,zone:zones[(i+phase)%zones.length],previous:zones[(i+Math.max(0,phase-1))%zones.length],progress:f*f*(3-2*f),index:i,working:f>.38,slot:i%4}})}
const api={validate,sceneAt,alignDuration,choreograph,clamp};if(typeof module!=='undefined')module.exports=api;else root.SwarmCore=api;
})(globalThis);
