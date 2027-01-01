// Las formas blandas y la letra de nube como PNG con fondo transparente (impresión, newsletter, redes)
const {chromium}=require('playwright');const fs=require('fs');const L=process.argv[2];
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const d of ['blandas','letra-nube',...fs.readdirSync(L+'/sabores').filter(x=>!x.includes('.')).flatMap(k=>['sabores/'+k+'/blandas','sabores/'+k+'/letra-nube'])])
 for(const f of fs.readdirSync(L+'/'+d).filter(f=>f.endsWith('.svg'))){const s=fs.readFileSync(`${L}/${d}/${f}`,'utf8');const [, , ,w,h]=/viewBox="(\S+) (\S+) (\S+) (\S+)"/.exec(s).slice(0,5).map((v,i)=>i?+v:v);const W=Math.round(w),H=Math.round(h);
  await p.setViewportSize({width:W,height:H});await p.setContent(`<body style="margin:0">${s.replace(/<svg /,`<svg style="display:block;width:${W}px;height:${H}px" `)}</body>`);
  const o=`${process.argv[3]}/${d}`;fs.mkdirSync(o,{recursive:true});await p.screenshot({path:o+'/'+f.replace('.svg','.png'),omitBackground:true})}
await b.close()})()
