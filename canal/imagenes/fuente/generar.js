// node generar.js  -> crea los PNG en canal/imagenes
const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
const root=path.resolve(__dirname,'../../..'),out=path.resolve(__dirname,'..');
(async()=>{const s=http.createServer((q,r)=>{const f=path.join(root,path.normalize(q.url));fs.existsSync(f)?r.end(fs.readFileSync(f)):(r.statusCode=404,r.end())}).listen(0,'127.0.0.1');
const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log(e.message));await p.goto(`http://127.0.0.1:${s.address().port}/canal/imagenes/fuente/imagenes.html`);await p.evaluate(()=>init());
const g=async(n,f,a)=>fs.writeFileSync(path.join(out,n),Buffer.from(await p.evaluate(([f,a])=>window[f](a),[f,a]),'base64'));
await g('logo-800x800.png','logo');
await g('banner-espanol-2560x1440.png','banner',['Pantallas LED','Venta · Alquiler · Instalación · Reparación']);
await g('banner-ingles-2560x1440.png','banner',['LED Screens','Sales · Rental · Installation · Repair']);
await b.close();s.close()})();
