// Run with Node >=18, playwright-core, Chromium/Edge, ffmpeg. Trusted local HTML only.
const fs=require('node:fs'),path=require('node:path'),os=require('node:os'),{spawn}=require('node:child_process'),{pathToFileURL}=require('node:url'),{once}=require('node:events')
const [src,out,sound]=process.argv.slice(2)
if(!src||!out||fs.existsSync(out)||!out.endsWith('.mp4'))throw Error('node render.cjs scene.html new.mp4 [music.wav]  (use a new output path)')
const {chromium}=require(require.resolve('playwright-core',{paths:[process.cwd(),__dirname]}))
const exe=[process.env.CHROME_PATH,'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','C:/Program Files/Google/Chrome/Application/chrome.exe','/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','/usr/bin/chromium','/usr/bin/google-chrome'].find(x=>x&&fs.existsSync(x))
async function run(){
 const browser=await chromium.launch({headless:true,...(exe?{executablePath:exe}:{})})
 let enc,done
 const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'fxpromo-'))
 try{
  const p=await browser.newPage()
  await p.route(/^https?:/,r=>r.abort())
  await p.goto(pathToFileURL(path.resolve(src)).href+'?render=1')
  const {fps,seconds,width,height}=await p.evaluate(async()=>{await document.fonts.ready;return window.film})
  if(![fps,width,height].every(Number.isInteger)||fps<1||width%2||height%2||!Number.isFinite(seconds)||seconds<=0)throw Error('Invalid window.film')
  let audio=sound
  if(!audio && await p.evaluate(()=>typeof window.score==='function')){
    audio=path.join(tmp,'music.wav')
    fs.writeFileSync(audio,Buffer.from(await p.evaluate(()=>window.score()),'base64'))
  }
  const n=Math.round(fps*seconds)
  enc=spawn('ffmpeg',['-loglevel','error','-n','-f','image2pipe','-c:v','mjpeg','-framerate',String(fps),'-i','pipe:0',...(audio?['-i',audio,'-af','apad','-c:a','aac','-b:a','192k']:[]),'-t',String(n/fps),'-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',out],{stdio:['pipe','ignore','inherit']})
  let failure
  done=once(enc,'close').catch(e=>{failure=e;return [-1]})
  enc.stdin.on('error',e=>{failure=e})
  for(let i=0;i<n;i++){
   const data=await p.evaluate(async t=>{await window.draw(t);const c=document.querySelector('canvas');if(c.width!==film.width||c.height!==film.height)throw Error('Canvas dimensions differ');return c.toDataURL('image/jpeg',.97).split(',')[1]},i/fps)
   if(failure||enc.exitCode!==null)throw failure||Error('ffmpeg closed')
   if(!enc.stdin.write(Buffer.from(data,'base64')))await Promise.race([once(enc.stdin,'drain'),done.then(()=>{throw Error('ffmpeg exited')})])
  }
  enc.stdin.end()
  if((await done)[0]!==0||failure)throw failure||Error('encoding failed')
  console.log(out,n,'frames',width,height)
 }finally{if(enc&&enc.exitCode===null)enc.kill();await browser.close();if(done)await done;fs.rmSync(tmp,{recursive:true,force:true})}
}
run().catch(e=>{console.error(e.message);process.exitCode=1})
