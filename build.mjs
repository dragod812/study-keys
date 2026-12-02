import {buildDrawing} from './drawing-build.mjs';
import {auditPackage} from './mv3-audit.mjs';
import {mkdir,copyFile,readFile,readdir,writeFile,cp,rm} from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {build} from 'esbuild';
const root=path.dirname(fileURLToPath(import.meta.url));process.chdir(root);
await mkdir('dist',{recursive:true});
await mkdir('dist/icons',{recursive:true});
for(const size of [16,32,48,128])await copyFile(`icons/${size}.png`,`dist/icons/${size}.png`);
for(const name of ['manifest.json','highlights.css','library.html','library.css','popup.html','panel.html','panel.css','notebook.html','setup.html','setup.css','privacy.html','review.html','review.css'])await copyFile(name,'dist/'+name);
await build({entryPoints:['src/content.js'],bundle:true,format:'iife',target:'chrome131',outfile:'dist/content.js',loader:{'.css':'text'},logLevel:'warning'});
await build({entryPoints:['src/review-media.js'],bundle:true,format:'esm',target:'chrome131',outfile:'dist/review-media.js',minify:true,logLevel:'warning'});
for(const name of ['background','library','popup','panel','setup'])await build({entryPoints:['src/'+name+'.js'],bundle:true,format:'esm',target:'chrome131',outfile:'dist/'+name+'.js',logLevel:'warning'});
await buildDrawing('dist/drawing');
await mkdir('dist/native',{recursive:true});
const companionFiles=['host.py','install.py','install_skill.py','install_cli.py','cli.py','bridge.py','mcp_server.py','setup_clients.py','review.py','library-README.md','library-gitignore'];
for(const name of companionFiles)await copyFile('native/'+name,'dist/native/'+name);
const {zipSync}=await import('fflate');const helperFiles={};
for(const name of companionFiles)helperFiles[name]=new Uint8Array(await readFile('native/'+name));
helperFiles['README.md']=new Uint8Array(await readFile('native/setup-README.md'));
async function bundleSkill(dir,prefix='skills/'+path.basename(dir)+'/'){
  for(const entry of await readdir(dir,{withFileTypes:true})){
    if(entry.isDirectory())await bundleSkill(path.join(dir,entry.name),prefix+entry.name+'/');
    else if(entry.isFile())helperFiles[prefix+entry.name]=new Uint8Array(await readFile(path.join(dir,entry.name)));
    else throw Error('Unsupported entry in bundled skill: '+entry.name);
  }
}
for(const name of ['study-keys','learn-by-layers']){
  await rm('dist/native/skills/'+name,{recursive:true,force:true});
  await cp('skills/'+name,'dist/native/skills/'+name,{recursive:true});
  await bundleSkill('skills/'+name);
}
const {execFileSync}=await import('node:child_process');
execFileSync('python3',['native/install_cli.py','--output','dist/study-keys'],{stdio:'inherit'});
helperFiles['study-keys']=[new Uint8Array(await readFile('dist/study-keys')),{os:3,attrs:0o100755<<16}];
await writeFile('dist/study-keys-local-helper.zip',zipSync(helperFiles));
await copyFile('README.md','dist/README.md');
await cp('third-party','dist/third-party',{recursive:true});
await copyFile('THIRD-PARTY-NOTICES.txt','dist/THIRD-PARTY-NOTICES.txt');
await auditPackage('dist');
if(process.argv.includes('--zip')){
  const files={};
  async function collect(dir,prefix=''){for(const file of await readdir(dir,{withFileTypes:true})){if(file.isDirectory())await collect(path.join(dir,file.name),prefix+file.name+'/');else files[prefix+file.name]=new Uint8Array(await readFile(path.join(dir,file.name)));}}
  await collect('dist');
  await writeFile('study-keys-chrome.zip',zipSync(files));
}
console.log('Study Keys built: '+path.join(root,'dist'));
