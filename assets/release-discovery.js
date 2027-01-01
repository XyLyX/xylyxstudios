/* Public-only discovery feed; no account/session/audio data is consumed. Static cards remain usable on feed failure. */
(() => {
  'use strict';
  const origin='https://hummm.xylyxstudios.com';
  const idOK=id=>typeof id==='string'&&/^[\w-]{1,80}$/.test(id);
  const urlFor=id=>origin+'/song/'+encodeURIComponent(id)+'?utm_source=xylyxstudios&utm_medium=referral&utm_campaign=release_discovery';
  const artFor=art=>{
    if(typeof art!=='string')return '/assets/logo.webp';
    if(/^\/art\/cover\/[\w-]+\/[a-f0-9]{64}\.(webp|png|jpg)$/.test(art))return origin+art;
    if(/^\/?assets\/[\w./-]+\.(webp|png|jpg)$/.test(art)&&!art.includes('..'))return origin+'/'+art.replace(/^\//,'');
    try{const u=new URL(art);if(u.protocol==='https:'&&u.hostname.endsWith('.supabase.co')&&u.pathname.startsWith('/storage/v1/object/public/hummm-public-covers/'))return u.href;}catch{}
    return '/assets/logo.webp';
  };
  const elem=(tag,cls,txt)=>{const el=document.createElement(tag);if(cls)el.className=cls;if(txt)el.textContent=txt;return el;};
  const link=(label,url,destination)=>{const a=elem('a','editorial-link',label);a.href=url;a.dataset.destination=destination;return a;};
  const grid=document.querySelector('[data-release-grid]');
  if(grid) {
    const original=new Map([...grid.children].filter(e=>idOK(e.dataset.releaseId)).map((e,i)=>[e.dataset.releaseId,{element:e,order:i}]));
    const card=(t)=>{
      const article=elem('article','release-card');article.dataset.releaseId=t.id;
      const cover=link('',urlFor(t.id),'hummm');cover.className='';const img=elem('img');img.src=artFor(t.art);img.alt=t.title+' artwork';img.width=800;img.height=800;img.loading='lazy';img.decoding='async';cover.append(img);
      const copy=elem('div','release-copy'),meta=[t.collection,...(Array.isArray(t.languages)?t.languages.slice(0,2):[])].filter(Boolean).join(' · ');
      copy.append(elem('p','collection-label',meta),elem('h3','',t.title),elem('p','',typeof t.description==='string'?t.description:''));
      const actions=elem('div','release-actions');actions.append(link('Listen on Hummm ↗',urlFor(t.id),'hummm'));copy.append(actions);article.append(cover,copy);return article;
    };
    const refresh=async()=>{
      try{
        const response=await fetch('/catalogue-feed.json',{cache:'no-store',signal:AbortSignal.timeout(8000),credentials:'omit'});
        if(!response.ok)throw Error('Feed unavailable');
        const live=await response.json();
        if(!Array.isArray(live.tracks)||!live.tracks.length)throw Error('Unexpected feed');
        const held=new Set(Array.isArray(live.onHold)?live.onHold:[]);
        const tracks=live.tracks.filter(t=>idOK(t.id)&&typeof t.title==='string'&&!held.has(t.id));
        if(!tracks.length)return;
        const count=document.querySelector('[data-catalogue-count]');if(count)count.textContent=tracks.length+' published tracks';
        const recent=tracks.filter(t=>typeof t.publishedAt==='string'&&Number.isFinite(Date.parse(t.publishedAt))).sort((a,b)=>Date.parse(b.publishedAt)-Date.parse(a.publishedAt)||(original.get(a.id)?.order??1000)-(original.get(b.id)?.order??1000)).slice(0,11);
        if(!recent.length)return;
        const next=recent.map(t=>{
          const old=original.get(t.id)?.element;
          if(!old)return card(t);
          const img=old.querySelector('img');if(img&&t.art)img.src=artFor(t.art);
          const title=old.querySelector('h3');if(title)title.textContent=t.title;
          const desc=old.querySelector('.release-copy p:not(.collection-label)');if(desc&&typeof t.description==='string')desc.textContent=t.description;
          return old;
        });
        grid.replaceChildren(...next);grid.dataset.feedStatus='live';
      }catch{grid.dataset.feedStatus='fallback';}
    };
    refresh();
  }
  /* Ready for an approved analytics tag. No cookies, identifiers, or third-party analytics script are installed. */
  window.dataLayer=window.dataLayer||[];
  document.addEventListener('click',e=>{
    const a=e.target instanceof Element?e.target.closest('a[href]'):null;if(!a)return;
    let u;try{u=new URL(a.href)}catch{return;}
    const platform=u.hostname==='hummm.xylyxstudios.com'?'hummm':['youtu.be','youtube.com','www.youtube.com'].includes(u.hostname)?'youtube':null;
    if(!platform)return;
    window.dataLayer.push({event:'release_outbound_click',platform,page_path:location.pathname,release_id:a.closest('[data-release-id]')?.dataset.releaseId||null});
  },{capture:true});
})();
