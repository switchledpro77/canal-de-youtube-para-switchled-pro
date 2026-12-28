const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),cp=require('child_process');
const tl=JSON.parse(fs.readFileSync('tl.json')),FPS=30,N=Math.ceil(tl.total*FPS),list=process.argv[2]?process.argv[2].split(',').map(Number):null;
(async()=>{const srv=http.createServer((q,r)=>{const f='.'+q.url;fs.existsSync(f)?r.end(fs.readFileSync(f)):(r.statusCode=404,r.end())}).listen(0);const b=await chromium.launch();
const mk=async()=>{const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(`http://localhost:${srv.address().port}/reel.html`);await p.evaluate(t=>init(t),tl);return p};
if(list){const p=await mk();for(const t of list)fs.writeFileSync(`s_${t}.jpg`,Buffer.from(await p.evaluate(t=>frame(t),t),'base64'))}
else{const K=4,L=Math.ceil(N/K);await Promise.all([...Array(K).keys()].map(async k=>{const p=await mk();const f=cp.spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-threads','1',`p${k}.mp4`]);for(let i=k*L;i<Math.min(N,(k+1)*L);i++){if(!f.stdin.write(Buffer.from(await p.evaluate(t=>frame(t),i/FPS),'base64')))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r))}))}
await b.close();srv.close()})();
