// SPDX-License-Identifier: AGPL-3.0-only
import fs from 'node:fs/promises';
import path from 'node:path';
import { chromium } from 'playwright-core';
const dir=path.resolve('fixture-human');
await fs.mkdir(dir+'/rendered',{recursive:true});
const browser=await chromium.launch({executablePath:process.env.CHROME_PATH,headless:true});
try{
  const p=await browser.newPage({viewport:{width:800,height:1000},deviceScaleFactor:1});
  for(const l of JSON.parse(await fs.readFile(dir+'/layers.json','utf8'))){
    const svg=await fs.readFile(dir+'/svg/'+l.id+'.svg','utf8');
    await p.setContent('<html><body style="margin:0;overflow:hidden">'+svg+'</body></html>');
    await p.screenshot({path:dir+'/rendered/'+l.id+'.png',omitBackground:true});
  }
}finally{await browser.close()}
