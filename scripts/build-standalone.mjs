import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';
const dist=resolve('dist');
let html=readFileSync(resolve(dist,'index.html'),'utf8');
html=html.replace(/<script\b[^>]*\bsrc="([^"]+)"[^>]*><\/script>/g, (_,path)=>{
  const code=readFileSync(resolve(dist,path.replace(/^\//,'')),'utf8').replace(/<\/script/gi,'<\\/script');
  return '<script type="module">\n'+code+'\n</script>';
});
html=html.replace(/<link\b[^>]*\bhref="([^"]+\.css)"[^>]*>/g,(_,path)=>{
  const css=readFileSync(resolve(dist,path.replace(/^\//,'')),'utf8');
  return '<style>\n'+css+'\n</style>';
});
if (!html.includes('<script type="module">') || !html.includes('<style>') || /<(?:script|link)\b[^>]*(?:src|href)="\/assets\//.test(html)) throw new Error('Failed to inline the built app assets');
writeFileSync('Plant_Clinic_Closed_Loop.html',html);
console.log('Generated self-contained Plant_Clinic_Closed_Loop.html');
