/* OPSIS native — mise à jour automatique du design. Injecté tout en haut de www/index.html par sync-web.js.
   Sans mise à jour reçue : ne fait rien, la version livrée avec l'app s'ouvre normalement.
   Avec une mise à jour plus récente : on neutralise la page livrée et on écrit la nouvelle à sa place.
   Garde-fous : une version qui n'a pas démarré deux fois est écartée, et l'app revient à la précédente, sinon à celle livrée. */
(function(){
  var EMB=__EMB__,API=__API__,K='opsis.shells',TRY='opsis.shelltry',BAD='opsis.shellbad',SKIP='opsis.shellskip';
  function get(k){try{return JSON.parse(localStorage.getItem(k));}catch(e){return null;}}
  function set(k,v){try{if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
  window.OPSIS_SHELL={t:EMB.t,v:EMB.v,slot:null};
  try{if(sessionStorage.getItem(SKIP)){sessionStorage.removeItem(SKIP);return;}}catch(e){return;}
  var bad=get(BAD)||[],tr=get(TRY);
  function ban(v){bad=(get(BAD)||[]).filter(function(x){return x!==v;}).concat(v).slice(-6);set(BAD,bad);set(TRY,null);}
  if(tr&&tr.n>=2)ban(tr.v),tr=null;
  var c=(get(K)||[]).filter(function(s){return s&&s.slot&&s.v&&s.t>EMB.t&&s.api<=API&&bad.indexOf(s.v)<0;}).sort(function(a,b){return b.t-a.t;})[0];
  if(!c)return;
  function back(){try{sessionStorage.setItem(SKIP,'1');}catch(e){}location.reload();}
  document.write('<style>html,body{background:#000}</style><plaintext style="display:none">');   /* le reste de la page livrée devient du texte inerte */
  var done=false,to=setTimeout(function(){if(!done){done=true;back();}},6000);
  function open(html){
    if(done)return;
    if(!html||html.length!==c.len||html.slice(-20).indexOf('</html>')<0){done=true;clearTimeout(to);set(K,(get(K)||[]).filter(function(x){return x.v!==c.v;}));back();return;}   /* copie effacée par le téléphone : elle sera retéléchargée */
    done=true;clearTimeout(to);
    set(TRY,{v:c.v,n:(tr&&tr.v===c.v?tr.n:0)+1});
    window.OPSIS_SHELL={t:c.t,v:c.v,slot:c.slot};
    document.open();document.write(html);document.close();
    /* surveillance : effacée dès que l'accueil est là ; après 20 s à l'écran sans accueil, on revient en arrière */
    var n=0,iv=setInterval(function(){
      if(window.OPSIS&&window.OPSIS.data&&!document.getElementById('boot')){clearInterval(iv);set(TRY,null);return;}
      if(!document.hidden&&++n>=20){clearInterval(iv);ban(c.v);location.reload();}
    },1000);
  }
  try{
    var r=indexedDB.open('opsis',1);
    r.onupgradeneeded=function(){r.result.createObjectStore('kv');};
    r.onerror=function(){open(null);};
    r.onsuccess=function(){var q=r.result.transaction('kv').objectStore('kv').get(c.slot);q.onsuccess=function(){r.result.close();open(q.result&&q.result.v===c.v?q.result.html:null);};q.onerror=function(){open(null);};};
  }catch(e){open(null);}
})();
