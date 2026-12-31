import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { execFileSync } from 'node:child_process';
import { build } from 'esbuild';

const root = fileURLToPath(new URL('../', import.meta.url));
const cpmo = path.resolve(process.argv[2] || '');
const pin = '156932f8790d90b445ed374a42436170db17ccaf534a4a068a2041c3102d3982';
if (!process.argv[2] || !process.argv[3]) throw Error('Usage: npm run install-demo -- /path/to/isolated/CPM-o-Desktop /path/to/public-LCLive2D-checkout');
const studio=path.resolve(process.argv[3]);
const source=path.join(studio,'public/characters/ai-deepseek');
const packFile=path.join(studio,'src/characters/ai-deepseek/pack.json');
const expected = [[path.join(source,'rig.json'),'7806eba1b8c15bc0402e750e9576ef33a45dc4f1'],[path.join(source,'LICENSE.md'),'b5404d7d78ed9f0a8d431d06ae415da6606f6cbf'],[packFile,'e196ec75688269e7abf092bde4572bb021926e76']];
for(const [file,sha] of expected){
 const actual=execFileSync('git',['hash-object',file],{encoding:'utf8'}).trim();
 if(actual!==sha)throw Error('Unexpected original DeepSeek-chan pack revision; see README: '+path.basename(file));
}
const head = execFileSync('git', ['rev-parse','HEAD'], { cwd:cpmo, encoding:'utf8' }).trim();
if (head !== pin) throw Error('Expected pinned renderer-contract commit ' + pin + '; use a separate checkout.');
if (execFileSync('git',['status','--porcelain','--untracked-files=no'],{cwd:cpmo,encoding:'utf8'}).trim()) throw Error('Use a clean, isolated checkout; this only edits local demo files.');
const stageDir=path.join(cpmo,'apps/admin-web/src/pet/live2d');
const registry=path.join(stageDir,'stage-registry.ts');
const roleDir=path.join(cpmo,'apps/admin-web/public/pet/role-packages');
const dest=path.join(roleDir,'banana-demo');
const index=path.join(roleDir,'index.json');
const data=JSON.parse(await fs.readFile(index,'utf8'));
if(data.roles.some(r=>r.id==='banana-demo')) throw Error('Demo role already exists');
const old=await fs.readFile(registry,'utf8');
const marker="  // ['example', async (host) => (await import('./example-stage')).createStage(host)],";
if(!old.includes(marker)) throw Error('Unexpected registry; no changes made');
// Copy original asset bytes unchanged into this local checkout only. Never commit the copied role.
await fs.mkdir(dest);
await fs.cp(path.join(source,'parts'),path.join(dest,'parts'),{recursive:true});
await fs.copyFile(path.join(source,'rig.json'),path.join(dest,'rig.json'));
await fs.copyFile(path.join(source,'LICENSE.md'),path.join(dest,'LICENSE.md'));
await fs.copyFile(packFile,path.join(dest,'pack.json'));
await build({entryPoints:[path.join(root,'src/stage.ts')],bundle:true,format:'esm',platform:'browser',outfile:path.join(stageDir,'banana-demo-stage.js')});
await fs.writeFile(path.join(stageDir,'banana-demo-stage.d.ts'),"import type { PetStageFactory } from './stage-contract';\nexport const createStage: PetStageFactory;\n",{flag:'wx'});
await fs.writeFile(registry,old.replace(marker,"  ['banana-demo', async (host) => (await import('./banana-demo-stage.js')).createStage(host)],"));
data.roles.push({id:'banana-demo', name:'DeepSeek 娘 · DeepSeek-chan',version:'0.1.0',renderer:'custom',custom:{adapter:'banana-demo',model:'rig.json'},author:'上善无形 · ZipZipPipe',license:'CC BY-NC-SA 4.0'});
await fs.writeFile(index,JSON.stringify(data,null,2)+'\n');
console.log('Installed only the local development fixture. No source or assets were pushed. Select DeepSeek-chan using the desktop pet role menu.');
