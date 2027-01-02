// Records each period's story with Kokoro into the map's narration/ folder. Run again after editing a story: only changed periods are recorded.
// Needs macOS, for afconvert. In an empty folder: npm install kokoro-js, then from that folder:
//   node <repo>/shared/history-map/tools/narrate.mjs <repo>/taipei-through-time
// It records the voices the map lists in `recordings`, or the four below if it lists none yet. Add --list to see what is missing without recording.
import fs from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createRequire} from 'node:module';
import {pathToFileURL} from 'node:url';
const dir=process.argv[2],list=process.argv.includes('--list');
if(!dir){console.error('Which map folder?');process.exit(2)}
// The words and the file names come from the page and the map engine, so they always match what the page asks for.
const{city,spoken,clip}=createRequire(import.meta.url)('./load.js')(dir);
const FIRST={British:{bf_emma:'Emma (female)',bm_george:'George (male)'},American:{af_heart:'Heart (female)',am_michael:'Michael (male)'}};
const VOICES=Object.values(city.recordings||FIRST).flatMap(g=>Object.keys(g));
let tts;
for(const VOICE of VOICES){
const out=dir+'/narration/'+VOICE,keep=new Set(city.STEPS.map((s,i)=>clip(i,s))),todo=city.STEPS.map((s,i)=>[clip(i,s),s]).filter(([n])=>!fs.existsSync(out+'/'+n));
if(list){console.log(VOICE+': '+todo.length+' of '+city.STEPS.length+' to record');continue}
fs.mkdirSync(out,{recursive:true});
for(const[name,s]of todo){
  if(!tts){const k=await import(pathToFileURL(createRequire(process.cwd()+'/').resolve('kokoro-js')));tts=await(k.KokoroTTS||k.default.KokoroTTS).from_pretrained('onnx-community/Kokoro-82M-v1.0-ONNX',{dtype:'q8',device:'cpu'})}
  const chunks=[];let rate;
  // One sentence at a time: the model truncates long input.
  for(const l of [s.d,s.t,...s.p].map(spoken).flatMap(p=>p.split(/(?<=[.!?…])\s+/))){const r=await tts.generate(l,{voice:VOICE});rate=r.sampling_rate;chunks.push(r.audio,new Float32Array(rate*0.35))}
  const n=chunks.reduce((t,c)=>t+c.length,0),w=Buffer.alloc(44+n*2);
  w.write('RIFF');w.writeUInt32LE(36+n*2,4);w.write('WAVEfmt ',8);w.writeUInt32LE(16,16);w.writeUInt16LE(1,20);w.writeUInt16LE(1,22);w.writeUInt32LE(rate,24);w.writeUInt32LE(rate*2,28);w.writeUInt16LE(2,32);w.writeUInt16LE(16,34);w.write('data',36);w.writeUInt32LE(n*2,40);
  let o=44;for(const c of chunks)for(const x of c){w.writeInt16LE(Math.round(Math.max(-1,Math.min(1,x))*32767),o);o+=2}
  fs.writeFileSync('clip.wav',w);execFileSync('afconvert',['-f','m4af','-d','aac','-b','48000','clip.wav',out+'/'+name]);fs.rmSync('clip.wav');
  console.log(VOICE,name,(n/rate).toFixed(1)+'s');
}
for(const f of fs.readdirSync(out))if(!keep.has(f))fs.rmSync(out+'/'+f);
}
if(!city.recordings&&!list)console.log('Now add this to HistoryMap.start() so the page offers them:\nrecordings:'+JSON.stringify(FIRST));
