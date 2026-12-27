// node render.cjs out.mp4   (needs playwright-core, a headless Chromium and ffmpeg)
// PW: path to playwright-core, CHROME: path to the browser, STILLS="0,3.5" saves those seconds as png instead
const {chromium}=require(process.env.PW||'playwright-core'),path=require('path'),fs=require('fs'),{spawn}=require('child_process');
(async()=>{const J=+(process.env.J||2),out=process.argv[2]||'film.mp4',b=await chromium.launch({executablePath:process.env.CHROME,args:['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']});try{
const open=async()=>{const p=await b.newPage({viewport:{width:1080,height:1350}});p.on('pageerror',e=>{throw e});p.on('console',m=>console.log(m.text()));await p.goto('file://'+path.join(__dirname,'film.html')+'?still&b='+(process.env.B||3));await p.waitForFunction(()=>document.title==='ready');return p};
const shot=(p,t,type)=>p.evaluate(([t,type])=>{film.frame(t);return document.getElementById('c').toDataURL(type,.95).split(',')[1]},[t,type]).then(s=>Buffer.from(s,'base64'));
if(process.env.STILLS){const p=await open();for(const t of process.env.STILLS.split(','))fs.writeFileSync(`${out}-${t}.png`,await shot(p,+t,'image/png'));return}
const ps=await Promise.all(Array.from({length:J},open)),{n,fps}=await ps[0].evaluate(()=>({n:film.frames,fps:film.FPS}));
const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-r',fps,'-i','-',...(process.env.AUDIO?['-i',process.env.AUDIO,'-c:a','aac','-b:a','256k','-shortest']:[]),'-c:v','libx264','-preset','medium','-crf',process.env.CRF||'14','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-pix_fmt','yuv420p','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<n;i+=J){const f=await Promise.all(ps.map((p,j)=>i+j<n?shot(p,(i+j)/fps,'image/jpeg'):null));for(const x of f)if(x&&!ff.stdin.write(x))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise((r,j)=>ff.on('close',c=>c?j(new Error('ffmpeg '+c)):r()));console.log(out,n,'frames')
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1})
