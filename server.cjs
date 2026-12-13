const express=require('express'),multer=require('multer'),fs=require('node:fs'),{spawn,execFileSync}=require('node:child_process');
const app=express();
let state={status:'Siap',busy:false};
const voices=require('./voices.cjs');
const previewing=voices.install(app,()=>state.busy);
const upload=multer({dest:'input',limits:{files:5,fileSize:150*1024**2,fieldSize:30000}}).fields(['photo','clip','cutaway','voice','music'].map(name=>({name,maxCount:1})));
app.get('/',(_,res)=>res.sendFile(__dirname+'/panel.html'));
app.get('/sample/:speaker',(req,res)=>{
 const name=req.params.speaker;
 if(!['Ardi','Gadis'].includes(name))return res.sendStatus(404);
 res.download(__dirname+'/public/audio/'+name+'-voice.wav',name+'.wav');
});
app.get('/status',(_,res)=>res.set('Cache-Control','no-store').json(state));
app.get('/engine.zip',(_,res)=>res.download(__dirname+'/engine.zip','affiliate-video-engine.zip'));
app.get('/file/:name',(req,res)=>{
 const n=req.params.name;
 if(!/^(demo|[0-9]{13})\.mp4$/.test(n))return res.sendStatus(404);
 if(req.query.download)res.attachment(n);
 res.sendFile(__dirname+'/output/'+n);
});
app.post('/render',(req,res,next)=>{
 if(req.get('X-Render')!=='1')return res.sendStatus(403);
 if(state.busy||previewing())return res.sendStatus(409);
 next();
},upload,(req,res)=>{
 const files=Object.values(req.files||{}).flat(),id=Date.now().toString();
 const clean=()=>files.forEach(f=>fs.rmSync(f.path,{force:true}));
 if(state.busy||previewing()){clean();return res.sendStatus(409)}
 try{
 const b=req.body,props={brand:b.brand.trim().slice(0,18),cta:b.cta.trim().slice(0,24),trim:Math.round(Math.max(0,Number(b.trim)||0)*30)};
 if(!props.brand||!props.cta)throw Error('Lengkapi teks');
 const affiliate=b.mode==='Affiliate',spot=affiliate||b.mode==='Spot';
 if(affiliate){
 props.seconds=Math.max(20,Math.min(35,Math.round(Number(b.seconds)||25)));
 if(!req.files.photo&&!req.files.clip)throw Error('Tambahkan foto atau video produk');
 }
 const speaker=affiliate?voices.choose(b.speaker):null;
 if(speaker)Object.assign(props,voices.settings(b));
 if(speaker&&req.files.voice)throw Error('Pilih rekaman atau sintesis suara, jangan keduanya');
 let voiceSeconds=0;
 if(spot){
 for(const file of files){
 const key=file.fieldname,folder=key==='photo'?'products':['clip','cutaway'].includes(key)?'footage':'audio';
 const ext=file.originalname.split('.').pop().toLowerCase();
 if(!({products:['png','jpg','jpeg','webp'],footage:['mp4','webm','mov'],audio:['mp3','wav','m4a','webm','ogg']})[folder].includes(ext))throw Error('Format berkas tidak didukung');
 const probe=JSON.parse(execFileSync('ffprobe',['-v','error','-show_entries','stream=codec_type,width,height:format=duration','-of','json',file.path]));
 if(!probe.streams.some(s=>s.codec_type===(folder==='audio'?'audio':'video')))throw Error('Media tidak valid');
 if(key==='voice'){
 voiceSeconds=Number(probe.format.duration)||0;
 if(affiliate&&voiceSeconds>35)throw Error('Narasi melebihi 35 detik');
 if(affiliate)props.seconds=Math.min(35,Math.max(props.seconds,Math.ceil(voiceSeconds+1)));
 }
 props[key]=folder+'/'+id+key+'.'+ext;
 fs.renameSync(file.path,'public/'+props[key]);
 }
 const sub=b.caption.trim();
 if(speaker){
 if(!sub||sub.startsWith('[')||sub.length>600)throw Error('Isi naskah biasa, maksimal 600 karakter');
 props.script=sub;
 }else if(sub.startsWith('[')){
 props.captions=JSON.parse(sub);
 if(!props.captions.every(w=>typeof w.text==='string'&&Number.isFinite(w.startMs)&&w.endMs>w.startMs))throw Error('Periksa waktu subtitle');
 }else if(sub){
 const words=sub.split(/\s+/),d=1000*(voiceSeconds||(affiliate?props.seconds-2:13))/words.length;
 props.captions=words.map((text,i)=>({text,startMs:i*d,endMs:(i+1)*d,timestampMs:null,confidence:null}));
 }
 }
 const path='input/'+id+'.json',out='output/'+id+'.mp4';
 fs.writeFileSync(path,JSON.stringify(props));
 state={busy:true,status:'Menyiapkan video'};
 function render(propsPath){
 const child=spawn('node_modules/.bin/remotion',['render',affiliate?'Affiliate':spot?'Spot':'ProductionDemo',out,'--props='+propsPath]);
 const log=fs.createWriteStream('input/'+id+'.log');
 child.stdout.pipe(log,{end:false});child.stderr.pipe(log,{end:false});
 child.stdout.on('data',data=>{const m=String(data).match(/Rendered (\d+)\/(\d+)/);if(m)state.status='Render '+Math.round(100*m[1]/m[2])+'%'});
 child.on('error',e=>log.write(e.message));
 child.on('close',code=>{
 log.end();
 try{
 if(code!==0)throw Error();
 execFileSync('ffmpeg',['-v','error','-xerror','-i',out,'-f','null','-']);
 if(speaker)execFileSync('.venv/bin/python',['verify.py',propsPath,out]);
 state={busy:false,status:'Selesai',file:'/file/'+id+'.mp4'};
 }catch{state={busy:false,status:'Gagal. Periksa input/'+id+'.log'}}
 });
 }
 if(speaker){
 state.status=(b.speaker==='Ray'?'Klon tidak aktif. ':'')+'Membuat suara '+speaker+' dan waktu kata';
 const tts=spawn('.venv/bin/python',['voice.py',path,'--send-script-to-microsoft','--voice','id-ID-'+speaker+'Neural'],{timeout:210000});
 const log=fs.createWriteStream('input/'+id+'.voice.log');
 tts.stdout.pipe(log,{end:false});tts.stderr.pipe(log,{end:false});
 tts.on('error',err=>log.write(err.message));
 tts.on('close',code=>{
 log.end();
 if(code!==0){state={busy:false,status:'Sintesis gagal. Periksa koneksi atau durasi narasi (maks. 35 detik). Log '+id+'.voice.log'};return}
 state.status='Menyiapkan video';
 render('input/'+id+'.vo.json');
 });
 }else render(path);
 res.json(state);
 }catch(e){res.status(400).send(e.message.slice(0,160))}finally{clean()}
});
app.use((err,req,res,next)=>res.status(400).send(err.message));
app.listen(3000,'0.0.0.0',()=>console.log('Panel siap'));
