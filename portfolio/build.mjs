// Copy only reviewed public assets into the deployment tree.
import {readFileSync, writeFileSync, mkdirSync, copyFileSync} from 'node:fs'
import {dirname} from 'node:path'
import {fileURLToPath} from 'node:url'
process.chdir(dirname(fileURLToPath(import.meta.url)))
const out='dist/'
function copy(src, dest=src){
  mkdirSync(dirname(out+dest),{recursive:true})
  copyFileSync(src,out+dest)
}
const html=readFileSync('index.html','utf8')
for(const [,asset] of html.matchAll(/node_modules\/([\w@./-]+\.(?:js|woff2))/g)){
  copy('node_modules/'+asset,'vendor/'+asset)
}
for(const font of ['bodoni-moda','manrope']){
  copy('node_modules/@fontsource/'+font+'/LICENSE','vendor/@fontsource/'+font+'/LICENSE.txt')
}
copy('boulevard.mp3')
copy('motion.js')
for(const slug of ['the-art-of-chance','a-matter-of-time']){
  const base='projects/'+slug+'/'
  for(const item of ['REPORT.html','REPORT.pdf','notebooks/Investigation.ipynb']){
    copy('../'+base+item,base+item)
  }
  copy('../submissions/v2/VITMAS-'+slug+'.zip',base+'submission.zip')
}
const github=process.env.SOURCE_PUBLIC==='1'
writeFileSync(out+'index.html',html.replaceAll('node_modules/','vendor/')
  .replaceAll('../projects/','projects/').replace('<html lang="en">','<html lang="en" data-build="static" data-public="'+github+'">'))
console.log('Static site in portfolio/dist/ • GitHub project links '+(github?'enabled':'deferred until publication'))
