// Reads a map the way a browser does, without drawing it: runs the scripts in its index.html and returns what it gives to HistoryMap.start().
const fs=require('fs'),path=require('path'),vm=require('vm');
module.exports=folder=>{const html=fs.readFileSync(path.join(folder,'index.html'),'utf8'),ctx=vm.createContext({console,document:{addEventListener(){}}});let city;ctx.window=ctx;
  for(const[,src,code]of html.matchAll(/<script(?:\s+src="([^"]+)")?[^>]*>([\s\S]*?)<\/script>/g)){
    vm.runInContext(src?fs.readFileSync(path.join(folder,src),'utf8'):code,ctx,{filename:src||'index.html'});
    if(ctx.HistoryMap)ctx.HistoryMap.start=c=>{city=c}}
  if(!city)throw Error(folder+' does not start a map');
  return{city,read:name=>vm.runInContext(name,ctx),spoken:ctx.HistoryMap.spoken,clip:ctx.HistoryMap.clip}};
