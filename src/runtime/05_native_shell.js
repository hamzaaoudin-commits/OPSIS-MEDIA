/* Coque native : partage, liens externes, mailto. Sans effet sur le web. */
(function(){
  var C=window.Capacitor;if(!C||!C.isNativePlatform||!C.isNativePlatform())return;
  function abort(){var e=new Error('Partage annulé');e.name='AbortError';return e;}
  function toB64(file){return new Promise(function(ok,ko){var r=new FileReader();r.onload=function(){ok(String(r.result).split(',')[1]||'');};r.onerror=function(){ko(r.error);};r.readAsDataURL(file);});}
  function safe(n){return String(n||'opsis').replace(/[^\w.\-]+/g,'_').slice(0,60)||'opsis';}
  /* navigator.share : le WebView Android ne l'a pas, et les fichiers passent par le cache de l'app */
  navigator.canShare=function(d){return !!(d&&(d.files&&d.files.length||d.url||d.text||d.title));};
  navigator.share=function(d){
    d=d||{};var S=OPSIS.plugin('Share');if(!S)return Promise.reject(new Error('Partage indisponible'));
    var go=function(url){var o={title:d.title||'OPSIS',dialogTitle:d.title||'OPSIS'};if(d.text)o.text=d.text;if(url||d.url)o.url=url||d.url;
      return S.share(o).catch(function(e){var m=String(e&&e.message||e||'');if(/cancel|annul|dismiss/i.test(m))throw abort();throw e;});};
    var f=d.files&&d.files[0];if(!f)return go();
    var F=OPSIS.plugin('Filesystem');if(!F)return go();
    return toB64(f).then(function(b){return F.writeFile({path:'share/'+Date.now()+'-'+safe(f.name),data:b,directory:'CACHE',recursive:true});}).then(function(r){return go(r.uri);});
  };
  /* widget : opsis://histoire/ID ou opsis://jour ouvre l'histoire, que l'app soit ouverte, en arrière-plan ou fermée */
  (function(){
    var A=OPSIS.plugin('App'),last='',at=0;if(!A)return;
    function go(u){u=String(u||'');if(u.indexOf('opsis://')!==0)return;
      var now=Date.now();if(u===last&&now-at<4000)return;last=u;at=now;   /* le même toucher peut être annoncé deux fois au lancement */
      var m=/^opsis:\/\/histoire\/([\w-]+)/.exec(u),run=function(){try{OPSIS.ui.openStory(m?m[1]:null);}catch(e){}};
      if(OPSIS.data&&OPSIS.ui)run();else OPSIS.on('ready',run);}
    if(A.addListener)A.addListener('appUrlOpen',function(e){go(e&&e.url);});
    /* une seule fois par lancement : un simple rechargement de la page ne doit pas rouvrir l'histoire */
    var done=false;try{done=!!sessionStorage.getItem('opsis.launchurl');sessionStorage.setItem('opsis.launchurl','1');}catch(e){}
    if(!done&&A.getLaunchUrl)A.getLaunchUrl().then(function(r){go(r&&r.url);}).catch(function(){});
  })();
  /* liens externes et mailto */
  var wo=window.open;
  window.open=function(u){u=String(u||'');
    if(/^mailto:|^tel:/i.test(u)){location.href=u;return null;}
    if(/^https?:/i.test(u)&&u.indexOf(location.origin)!==0){var B=OPSIS.plugin('Browser');if(B){B.open({url:u});return null;}}
    return wo?wo.apply(window,arguments):null;};
  document.addEventListener('click',function(e){var a=e.target&&e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href')||'';
    if(/^https?:/i.test(h)&&a.href.indexOf(location.origin)!==0){var B=OPSIS.plugin('Browser');if(B){e.preventDefault();B.open({url:a.href});}}},true);
})();
