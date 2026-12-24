// tìm Playwright: của skill này → của hieuai-body-explainer (cùng máy) → báo cách cài
import {createRequire} from 'node:module';import os from 'node:os';import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url';
const goc=path.dirname(path.dirname(fileURLToPath(import.meta.url)));
export function chromium(){for(const d of [process.env.TRUYENMA_PW,goc,path.join(os.homedir(),'.claude/skills/hieuai-body-explainer'),'/opt/node-tools'].filter(Boolean)){try{return createRequire(path.join(d,'noop.js'))('playwright').chromium}catch{}}
 console.error('THIEU_PLAYWRIGHT: hỏi người dùng rồi mới chạy bộ cài trong '+goc+(process.platform==='win32'?' : powershell -ExecutionPolicy Bypass -File setup.ps1':' : bash setup.sh'));process.exit(3)}

// phông chữ đi kèm skill, nhúng thẳng vào trang nên máy không cần cài phông
export const PHONG=[['Medium',500,'normal'],['Bold',700,'normal'],['ExtraBold',800,'normal'],['BoldItalic',700,'italic']].map(([n,w,st])=>{const f=path.join(goc,'assets/phong/BeVietnamPro-'+n+'.ttf');return fs.existsSync(f)?`@font-face{font-family:'Be Vietnam Pro';font-weight:${w};font-style:${st};src:url(data:font/ttf;base64,${fs.readFileSync(f).toString('base64')})}`:''}).join('');
