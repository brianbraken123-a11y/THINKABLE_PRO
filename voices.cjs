const fs=require('node:fs'),{execFileSync,execFile}=require('node:child_process');
const multer=require('multer'),{randomUUID}=require('node:crypto');
function choose(name){
 if(name==='custom'||name==='')return null;
 return name==='Ardi'?'Ardi':'Gadis';
}
function settings(b){
 const value=(x,min,max,d)=>Number.isFinite(Number(x))?Math.min(max,Math.max(min,Number(x))):d;
 return {speed:value(b.speed,.85,1.18,1),emotion:['tegas','ceria','santai'].includes(b.emotion)?b.emotion:'ceria',
 pitch:value(b.pitch,-12,12,0),energy:value(b.energy,-8,8,0),pause:value(b.pause,0,500,150)};
}
function saveSample(file,dir='.private'){
 if(!/\.(wav|m4a|mp3)$/i.test(file.originalname))throw Error('Gunakan WAV, M4A, atau MP3');
 const tmp=dir+'/'+randomUUID()+'.wav';
 try{
  execFileSync('ffmpeg',['-nostdin','-v','error','-protocol_whitelist','file,pipe','-i',file.path,'-vn','-t','31','-ac','1','-ar','24000','-c:a','pcm_s16le',tmp],{timeout:15000});
  const pcm=fs.readFileSync(tmp);
  if(pcm.length<48000*5||pcm.length>48000*30+512)throw Error('Durasi harus 5–30 detik');
  let sum=0;
  for(let i=128;i+1<pcm.length;i+=2)sum+=pcm.readInt16LE(i)**2;
  if(Math.sqrt(sum*2/pcm.length)<150)throw Error('Rekaman terlalu senyap');
  fs.chmodSync(tmp,0o600);
  fs.renameSync(tmp,dir+'/RAY_VOICE.wav');
 }finally{fs.rmSync(tmp,{force:true})}
}
function install(app,isBusy){
 fs.mkdirSync('.private',{recursive:true,mode:0o700});
 fs.chmodSync('.private',0o700);
 let preview=false;
 const restricted=(req,res,next)=>req.get('X-Render')==='1'?next():res.sendStatus(403);
 const upload=multer({dest:'.private',limits:{files:1,fileSize:16*1024**2}}).single('sample');
 app.post('/profile',restricted,upload,(req,res)=>{
  try{
   if(!req.file||req.body.own!=='yes')return res.status(400).send('Konfirmasi suara milik sendiri');
   saveSample(req.file);
   res.send('RAY_VOICE tersimpan privat. Kloning tidak aktif di mesin ini.');
  }catch(err){res.status(400).send(err.message.startsWith('Command failed')?'Audio tidak valid':err.message)}
  finally{if(req.file)fs.rmSync(req.file.path,{force:true})}
 });
 app.post('/preview',restricted,require('express').json({limit:'8kb'}),(req,res)=>{
  if(preview||isBusy())return res.status(409).send('Tunggu pekerjaan sebelumnya selesai.');
  const b=req.body,speaker=choose(b.speaker);
  if(!speaker||typeof b.caption!=='string'||!b.caption.trim())return res.status(400).send('Masukkan naskah suara.');
  const id='preview-'+randomUUID(),path='input/'+id+'.json',wav='public/audio/'+id+'-voice.wav';
  fs.writeFileSync(path,JSON.stringify({...settings(b),script:b.caption.trim().slice(0,140)}),{mode:0o600});
  preview=true;
  execFile('.venv/bin/python',['voice.py',path,'--voice','id-ID-'+speaker+'Neural','--send-script-to-microsoft'],{timeout:120000},err=>{
   preview=false;
   try{
    if(err)return res.status(502).send('Pratinjau gagal. Periksa jaringan dan panjang teks.');
    res.type('audio/wav').set('Cache-Control','no-store').send(fs.readFileSync(wav));
   }finally{for(const file of [path,'input/'+id+'.vo.json',wav])fs.rmSync(file,{force:true})}
  });
 });
 return ()=>preview;
}
module.exports={choose,settings,install,saveSample};
