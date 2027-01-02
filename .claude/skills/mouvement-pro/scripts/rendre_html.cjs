// Rend une page HTML qui possède window.seek(secondes) en images PNG.
// Usage : node rendre_html.cjs page.html dossier duree [fps=30] [largeur=1080] [hauteur=1920]
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
(async()=>{const [,,p,d,T,f=30,w=1080,h=1920]=process.argv;fs.mkdirSync(d,{recursive:true});
const b=await chromium.launch(),g=await b.newPage({viewport:{width:+w,height:+h}});
g.on('pageerror',e=>{console.error('ERREUR',e.message);process.exit(1)});
await g.goto('file://'+path.resolve(p)+'?render');await g.evaluate(()=>document.fonts.ready);
const n=Math.round(T*f);for(let i=0;i<n;i++){await g.evaluate(t=>window.seek(t),i/f);await g.screenshot({path:`${d}/${String(i).padStart(5,'0')}.png`})}
console.log(n,'images');await b.close()})();
