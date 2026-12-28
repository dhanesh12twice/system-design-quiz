// Keeps a copy of the app on the phone so it opens without internet.
// Online, the newest files always win. If the network takes over 4 seconds, the saved copy is shown.
const NAME='design-quiz-1',FILES=['./','index.html','data.js','config.js','manifest.webmanifest','fonts/outfit.woff2','fonts/inter.woff2','icons/icon-192.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(NAME).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==NAME&&x.startsWith('design-quiz-')).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.origin!==location.origin||u.pathname.endsWith('/questions.json'))return; // the page keeps its own copy of the questions
  e.respondWith((async()=>{
    const c=await caches.open(NAME),old=await c.match(e.request,{ignoreSearch:true});
    const net=fetch(e.request,{cache:'no-cache'}).then(r=>{if(r.ok)c.put(e.request,r.clone());return r});
    if(!old)return net;
    net.catch(()=>{});
    return Promise.race([net.then(r=>r.ok?r:old).catch(()=>old),new Promise(r=>setTimeout(()=>r(old),4000))]);
  })());
});
