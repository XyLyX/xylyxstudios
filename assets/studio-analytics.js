/* Studio-only basic consent mode; no third-party analytics requests until opt-in. */
(() => {
  'use strict';
  if (location.hostname !== 'xylyxstudios.com') return;
  const ID = 'G-N5CH32KSMB', KEY = 'xylyx_analytics_consent_v1';
  const COOKIE_PREFIX = 'xylyxstudio', TTL = 180 * 864e5;
  let granted = false, loaded = false, remembered = null;
  const disabled = 'ga-disable-' + ID;
  const defaults = {analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'};
  const clearOwnCookies = () => {
    for (const part of document.cookie.split(';')) {
      const name = part.split('=')[0].trim();
      if (name.startsWith(COOKIE_PREFIX + '_')) document.cookie = name + '=; Max-Age=0; Path=/; Secure; SameSite=Lax';
    }
  };
  try {
    const value = JSON.parse(localStorage.getItem(KEY) || 'null');
    if (value && Number.isFinite(value.at) && Date.now() - value.at < TTL && Date.now() >= value.at && ['yes','no'].includes(value.choice)) remembered = value.choice;
  } catch {}
  function gtag(){window.dataLayer.push(arguments);}
  function start() {
    if (loaded || !granted) return;
    loaded = true;
    window[disabled] = false;
    window.dataLayer = window.dataLayer || [];
    window.gtag = gtag;
    gtag('consent','default',defaults);
    gtag('consent','update',{...defaults,analytics_storage:'granted'});
    gtag('js',new Date());
    let referrer = '';
    try { if(document.referrer) referrer = new URL(document.referrer).origin + '/'; } catch {}
    gtag('set',{
      allow_google_signals:false,allow_ad_personalization_signals:false,
      cookie_domain:'none',cookie_prefix:COOKIE_PREFIX,cookie_expires:180*86400,
      cookie_update:false,cookie_flags:'SameSite=Lax;Secure',
      page_location:location.origin+location.pathname,page_referrer:referrer
    });
    gtag('config',ID,{send_page_view:true});
    const script=document.createElement('script');
    script.async=true;
    script.src='https://www.googletagmanager.com/gtag/js?id='+ID;
    document.head.append(script);
  }
  window[disabled] = true;
  if (remembered==='yes') { granted=true;start(); }
  else clearOwnCookies();
  const banner=document.createElement('section');
  banner.id='studio-analytics-consent';
  banner.className='studio-consent';
  banner.setAttribute('aria-labelledby','studio-consent-title');
  banner.hidden=true;
  banner.innerHTML='<div><h2 id="studio-consent-title">Analytics preferences</h2><p>Help us understand which releases visitors discover. Optional Google Analytics measures visits and links to Hummm or YouTube. No advertising tracking. <a href="/analytics-privacy/">Learn more</a>.</p></div><div class="studio-consent-actions"><button type="button" data-analytics-choice="no">Reject analytics</button><button type="button" data-analytics-choice="yes">Allow analytics</button></div>';
  document.body.append(banner);
  const settings = [...document.querySelectorAll('[data-analytics-preferences]')];
  function show() {banner.hidden=false;settings.forEach(b=>b.setAttribute('aria-expanded','true'));}
  function hide() {banner.hidden=true;settings.forEach(b=>b.setAttribute('aria-expanded','false'));}
  settings.forEach(b=>b.addEventListener('click',()=>{show();banner.querySelector('button').focus();}));
  function choose(choice) {
    const previous=granted;
    remembered=choice;granted=choice==='yes';
    try {localStorage.setItem(KEY,JSON.stringify({choice,at:Date.now()}));} catch {}
    hide();
    if (granted) start();
    else {
      window[disabled]=true;
      if (loaded) gtag('consent','update',defaults);
      clearOwnCookies();
      if(previous && loaded) location.reload();
    }
  }
  banner.addEventListener('click',e=>{const choice=e.target.closest('[data-analytics-choice]')?.dataset.analyticsChoice;if(['yes','no'].includes(choice))choose(choice);});
  window.addEventListener('storage',e=>{if(e.key===KEY||e.key===null)location.reload();});
  if(!remembered) show();
  document.addEventListener('click',e=>{
    if(!granted||!loaded)return;
    const a=e.target instanceof Element?e.target.closest('a[href]'):null;
    if(!a)return;
    let u;try{u=new URL(a.href);}catch{return;}
    const platform=u.hostname==='hummm.xylyxstudios.com'?'hummm':['youtu.be','youtube.com','www.youtube.com','music.youtube.com'].includes(u.hostname)?'youtube':null;
    if(!platform||u.protocol!=='https:')return;
    const release=a.closest('[data-release-id]')?.dataset.releaseId;
    gtag('event','release_outbound_click',{
      platform,page_path:location.pathname,
      ...(release && /^[\w-]{1,80}$/.test(release)?{release_id:release}:{}),
      transport_type:'beacon'
    });
  },{capture:true});
})();
