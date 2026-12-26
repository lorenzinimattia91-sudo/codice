const {chromium}=require('playwright'),fs=require('fs');(async()=>{const [h,d,a,s,n]=process.argv.slice(2);const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/cta2.html#'+encodeURIComponent(h));await p.evaluate(()=>document.fonts.ready);fs.mkdirSync(d,{recursive:true});
for(let i=+a;i<+n;i+=+s){await p.evaluate(t=>F(t),i/30);await p.screenshot({path:`${d}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:96})}await b.close()})()
