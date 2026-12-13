const assert=require('node:assert/strict'),fs=require('node:fs'),os=require('node:os');
const {execFileSync}=require('node:child_process');
const {settings,choose,saveSample}=require('../voices.cjs');
assert.equal(choose(undefined),'Gadis');
assert.equal(choose('Ray'),'Gadis');
assert.equal(choose('unknown'),'Gadis');
assert.equal(choose('custom'),null);
assert.equal(choose('Ardi'),'Ardi');
assert.equal(settings({speed:3}).speed,1.18);
const page=fs.readFileSync('panel.html','utf8');
assert.match(page,/value=Gadis selected/);
new Function(page.split('<script>')[1].split('</script>')[0]);
const tmp=fs.mkdtempSync(os.tmpdir()+'/sample-check-');
try{
 for(const ext of ['mp3','m4a','wav']){
  const file={originalname:'test.'+ext,path:tmp+'/test.'+ext};
  execFileSync('ffmpeg',['-v','error','-f','lavfi','-i','sine=frequency=330:duration=6',file.path]);
  saveSample(file,tmp);
  assert.equal(fs.statSync(tmp+'/RAY_VOICE.wav').mode&0o777,0o600);
 }
 assert.throws(()=>saveSample({originalname:'bad.txt'},tmp));
 for(const name of ['.private/RAY_VOICE.wav','.models/a','input/private.json','public/audio/u.mp3'])
  execFileSync('git',['check-ignore','-q',name]);
}finally{fs.rmSync(tmp,{recursive:true,force:true})}
console.log('PASS default, fallback, control ranges, UI script, three formats, storage permissions and Git exclusions');
