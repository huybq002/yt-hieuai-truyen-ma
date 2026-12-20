// node ket_xuat.mjs khung.jsonl ra.mp4|thu_muc [luồng]
import fs from 'node:fs';import {spawn} from 'node:child_process';import path from 'node:path';import {pathToFileURL} from 'node:url';import {chromium as cr,PHONG} from './pw.mjs';
const chromium=cr();
const [inp,out,nl='5']=process.argv.slice(2),L=fs.readFileSync(inp,'utf8').trim().split('\n'),N=+nl,nen=JSON.parse(fs.readFileSync(inp+'.nen','utf8')),ks=Object.keys(nen),url=k=>pathToFileURL(path.resolve(nen[k])).href;
const html=`<!DOCTYPE html><meta charset=utf-8><style>${PHONG}html,body{margin:0;background:#000;overflow:hidden}#k{position:relative;width:1920px;height:1080px;overflow:hidden}#c,#c img,#c svg,#t,#u,#p,#d{position:absolute;left:0;top:0;width:1920px;height:1080px}#c{transform-origin:0 0}#c img{display:none}#c svg{overflow:visible}</style><div id=k><div id=c>${ks.map(k=>`<img id="n_${k}" src="${url(k)}">`).join('')}<svg id=f viewBox="0 0 1920 1080"></svg></div><div id=p></div><svg id=t viewBox="0 0 1920 1080"></svg><div id=d style="background:#000"></div><svg id=u viewBox="0 0 1920 1080"></svg></div>`;
const tmp=path.resolve(inp+'.html');fs.writeFileSync(tmp,html);const b=await chromium.launch({args:['--allow-file-access-from-files']});
const img=out.endsWith('.mp4')?null:(fs.mkdirSync(out,{recursive:true}),out);
const ff=img?null:spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],{stdio:['pipe','inherit','inherit']});
const done=new Map();let next=0,wr=0;const t0=Date.now();
async function flush(){while(done.has(wr)){const d=done.get(wr);done.delete(wr);if(img)fs.writeFileSync(`${img}/${String(wr).padStart(4,'0')}.jpg`,d);else if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r));wr++;if(wr%300==0)console.log(wr,((Date.now()-t0)/1000).toFixed(0)+'s')}}
let fl=Promise.resolve();
await Promise.all([...Array(N)].map(async()=>{const p=await b.newPage({viewport:{width:1920,height:1080}});await p.goto(pathToFileURL(tmp).href);await p.evaluate(async()=>{await Promise.all([...document.fonts].map(f=>f.load()));await Promise.all([...document.images].map(i=>i.decode()))});
 while(next<L.length){const i=next++;while(i-wr>60)await new Promise(r=>setTimeout(r,20));
  await p.evaluate(async o=>{const q=x=>document.getElementById(x);for(const m of document.images){m.style.display='none';m.style.opacity=1}q('n_'+o.bg).style.display='block';if(o.nen2&&o.nen2[1]>0){const m=q('n_'+o.nen2[0]);m.style.display='block';m.style.opacity=o.nen2[1];q('c').insertBefore(m,q('f'))}
   q('c').style.transform=o.cam;q('f').innerHTML=o.fg;q('t').innerHTML=o.tren;q('u').innerHTML=o.ui;q('p').style.background=o.phu?o.phu[0]:'none';q('p').style.opacity=o.phu?o.phu[1]:0;q('d').style.opacity=o.den;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))},JSON.parse(L[i]));
  done.set(i,await p.screenshot({type:'jpeg',quality:97}));fl=fl.then(flush)}}));
await fl;await flush();await b.close();fs.unlinkSync(tmp);if(ff){ff.stdin.end();await new Promise(r=>ff.on('close',r))}console.log('xong',wr,((Date.now()-t0)/1000).toFixed(0)+'s');
