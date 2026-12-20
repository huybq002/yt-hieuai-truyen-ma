import fs from 'node:fs';import {chromium,PHONG} from './pw.mjs';
const [i,o,w,h,s,tr]=process.argv.slice(2),b=await chromium().launch(),p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:+s});
await p.setContent(`<!DOCTYPE html><meta charset=utf-8><style>${PHONG}html,body{margin:0;background:${tr==='1'?'transparent':'#fff'}}svg{display:block}</style>${fs.readFileSync(i,'utf8')}`);
await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load())));await p.screenshot({path:o,omitBackground:tr==='1'});await b.close();
