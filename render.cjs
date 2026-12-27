const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
(async()=>{const[,,w,k,n,step]=process.argv,pl=JSON.parse(fs.readFileSync(w+'/plan.json'));
const sv=http.createServer((q,s)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{s.writeHead(e?404:200,{'content-type':f.endsWith('.js')?'text/javascript':'text/html'});s.end(d)})}).listen(0,'127.0.0.1');
await new Promise(r=>sv.once('listening',r));const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();p.on('pageerror',e=>{console.error(String(e));process.exit(1)});
await p.goto(`http://127.0.0.1:${sv.address().port}/scene.html`);await p.waitForFunction('window.ready');await p.evaluate(s=>setup(s),pl);
let g=0;for(let i=0;i<pl.durs.length;i++){const d=pl.durs[i];const L=step?[Math.floor(d*.75)]:[...Array(d).keys()];
 for(const f of L){const id=g+f;if((step?i:id)%n!=k)continue;const u=await p.evaluate(([i,t,d])=>frame(i,t,d),[i,f/pl.fps,d/pl.fps]);fs.writeFileSync(`${w}/${step?'prev'+String(i).padStart(2,'0'):String(id).padStart(5,'0')}.jpg`,Buffer.from(u.split(',')[1],'base64'))}g+=d}
await b.close();sv.close()})().catch(e=>{console.error(e);process.exit(1)});
