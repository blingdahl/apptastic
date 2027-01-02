// Records the story of each period with Kokoro into narration/. Run again after editing the story.
// In an empty folder: npm install kokoro-js, copy this file there, then: node narrate.mjs <path to this map's folder>   (needs macOS afconvert)
import {KokoroTTS} from 'kokoro-js';
import fs from 'node:fs';
import {execFileSync} from 'node:child_process';
const dir=process.argv[2],VOICES=['bf_emma','bm_george','af_heart','am_michael']; // the same list as `recordings` in the page
const html=fs.readFileSync(dir+'/index.html','utf8'),engine=fs.readFileSync(dir+'/../shared/history-map/history-map.js','utf8'),cut=(t,a,b)=>t.slice(t.indexOf(a),t.indexOf(b,t.indexOf(a)));
// spoken() and clip() come from the shared map engine, so file names always match what it asks for.
const {STEPS,spoken,clip}=new Function(cut(html,'const STEPS=[','const E=17')+cut(engine,'const spoken=','// end of clip names')+';return{STEPS,spoken,clip}')();
const tts=await KokoroTTS.from_pretrained('onnx-community/Kokoro-82M-v1.0-ONNX',{dtype:'q8',device:'cpu'});
for(const VOICE of VOICES){
const out=dir+'/narration/'+VOICE;fs.mkdirSync(out,{recursive:true});
const keep=new Set();
for(const[i,s]of STEPS.entries()){
  const name=clip(i,s);keep.add(name);if(fs.existsSync(out+'/'+name))continue;
  const chunks=[];let rate;
  // One sentence at a time: the model truncates long input.
  for(const l of [s.d,s.t,...s.p].map(spoken).flatMap(p=>p.split(/(?<=[.!?…])\s+/))){const r=await tts.generate(l,{voice:VOICE});rate=r.sampling_rate;chunks.push(r.audio,new Float32Array(rate*0.35))}
  const n=chunks.reduce((t,c)=>t+c.length,0),w=Buffer.alloc(44+n*2);
  w.write('RIFF');w.writeUInt32LE(36+n*2,4);w.write('WAVEfmt ',8);w.writeUInt32LE(16,16);w.writeUInt16LE(1,20);w.writeUInt16LE(1,22);w.writeUInt32LE(rate,24);w.writeUInt32LE(rate*2,28);w.writeUInt16LE(2,32);w.writeUInt16LE(16,34);w.write('data',36);w.writeUInt32LE(n*2,40);
  let o=44;for(const c of chunks)for(const x of c){w.writeInt16LE(Math.round(Math.max(-1,Math.min(1,x))*32767),o);o+=2}
  fs.writeFileSync('clip.wav',w);execFileSync('afconvert',['-f','m4af','-d','aac','-b','48000','clip.wav',out+'/'+name]);fs.rmSync('clip.wav');
  console.log(name,(n/rate).toFixed(1)+'s');
}
for(const f of fs.readdirSync(out))if(!keep.has(f))fs.rmSync(out+'/'+f);
}
