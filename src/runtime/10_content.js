/* OPSIS runtime — contenu : instantané embarqué + mises à jour incrémentales depuis la base */
(function(){
var OPSIS=window.OPSIS,CFG=OPSIS.cfg;
var SERIES=['ar','cs','fa','pa','sv','cb','ev','im','es','pn','ex','ce','fi','di','pr','ld','vc','du','tm'];
function dname(s){return s.toUpperCase()+'D';}

function headers(extra){var h={apikey:CFG.supabaseAnonKey,Authorization:'Bearer '+((OPSIS.auth&&OPSIS.auth.token())||CFG.supabaseAnonKey)};for(var k in extra)h[k]=extra[k];return h;}
OPSIS.api=function(path,opts){
  opts=opts||{};
  var h=headers(opts.headers||{});if(opts.body&&!h['Content-Type'])h['Content-Type']='application/json';
  return fetch(CFG.supabaseUrl+path,{method:opts.method||'GET',headers:h,body:opts.body?JSON.stringify(opts.body):undefined}).then(function(r){
    if(!r.ok)return r.text().then(function(t){var e=new Error('HTTP '+r.status+' '+t.slice(0,200));e.status=r.status;throw e;});
    if(r.status===204)return null;
    return r.text().then(function(t){return t?JSON.parse(t):null;});
  });
};

/* ---------- mise à jour des textes sans mise à jour de l'app (version native) ----------
   Le site publie data/version.json {schema,t,v,covers,n} et data/pack.json (toutes les histoires, déjà fusionnées).
   À l'ouverture : dernier paquet reçu s'il est plus récent que celui de l'app, sinon contenu embarqué. Jamais d'attente réseau.
   En arrière-plan : si la version du site est plus récente, on la télécharge, on la vérifie et on la garde pour l'ouverture suivante. */
var PACK={schema:1,active:null,t:0,covers:'',ready:false,last:0,hiddenAt:0};
OPSIS.pack=PACK;
function jget(u,o){return fetch(u,o).then(function(r){if(!r.ok)throw new Error('HTTP '+r.status+' '+u);return r.json();});}
function packCount(d){var n=0;Object.keys(d&&d.D||{}).forEach(function(k){n+=(d.D[k]||[]).filter(function(s){return s&&s.id&&Array.isArray(s.body)&&s.body.length;}).length;});return n+((d&&d.BOOK&&d.BOOK.portraits)||[]).length;}
function packOpen(){
  if(!CFG.packUrl||document.getElementById('opsis-data'))return Promise.resolve();
  /* garde-fou : un paquet qui a empêché l'app de démarrer n'est pas réessayé */
  var tried=OPSIS.kv.get('opsis.packtry');
  if(tried){OPSIS.kv.set('opsis.packbad',tried);OPSIS.kv.del('opsis.packtry');}
  return jget((CFG.dataUrl||'data/')+'version.json').catch(function(){return {t:0,covers:''};}).then(function(emb){
    PACK.emb=PACK.t=emb.t||0;PACK.v=emb.v||'';PACK.covers=emb.covers||'';
    return OPSIS.idb.get('pack').then(function(p){
      if(!p||p.schema!==PACK.schema||!(p.t>PACK.t)||!p.data||!p.data.COVERS||OPSIS.kv.get('opsis.packbad')===p.v)return;
      OPSIS.kv.set('opsis.packtry',p.v);
      PACK.active=p.data;PACK.t=p.t;PACK.v=p.v;PACK.covers=p.covers;
    });
  }).catch(function(){});
}
function packCheck(){
  if(!CFG.packUrl||PACK.busy||PACK.ready||!OPSIS.data)return Promise.resolve(false);
  PACK.busy=true;PACK.last=OPSIS.now();
  var base=CFG.packUrl;
  return jget(base+'version.json',{cache:'no-store'}).then(function(m){
    if(!m||m.schema!==PACK.schema||!(m.t>PACK.t)||m.v===PACK.v||OPSIS.kv.get('opsis.packbad')===m.v)return false;
    return Promise.all([jget(base+'pack.json?v='+m.v),m.covers===PACK.covers?OPSIS.data.COVERS:jget(base+'covers.json?v='+m.covers)]).then(function(r){
      var d=r[0];
      if(!d||d.v!==m.v||packCount(d)!==m.n||!r[1]||!Object.keys(r[1]).length)throw new Error('paquet incomplet');
      d.COVERS=r[1];
      return OPSIS.idb.set('pack',{schema:m.schema,t:m.t,v:m.v,covers:m.covers,data:d}).then(function(ok){PACK.ready=!!ok;return PACK.ready;});
    });
  }).catch(function(){return false;}).then(function(x){PACK.busy=false;return x;});
}
PACK.check=packCheck;
/* ---------- mise à jour du design sans mise à jour de l'app (version native) ----------
   Le site publie data/shell.json {schema,api,t,v,len,h} et data/shell.txt (la page complète). On la garde pour l'ouverture suivante ;
   c'est native/scripts/shell-boot.js, en tête de la page livrée, qui l'ouvre et revient en arrière si elle ne démarre pas. */
var SH={ready:false,busy:false};
OPSIS.shellUpdate=SH;
function shash(s){var a=0xdeadbeef,b=0x41c6ce57;for(var i=0;i<s.length;i++){var c=s.charCodeAt(i);a=Math.imul(a^c,2654435761);b=Math.imul(b^c,1597334677);}return (a>>>0).toString(16)+'-'+(b>>>0).toString(16);}
function shellCheck(){
  var cur=window.OPSIS_SHELL;
  if(!CFG.packUrl||!CFG.shellApi||!cur||SH.busy||SH.ready||!OPSIS.data)return Promise.resolve(false);
  SH.busy=true;
  return jget(CFG.packUrl+'shell.json',{cache:'no-store'}).then(function(m){
    var list=OPSIS.kv.get('opsis.shells')||[];
    if(!m||m.schema!==1||m.api>CFG.shellApi||!(m.t>cur.t)||m.v===cur.v||(OPSIS.kv.get('opsis.shellbad')||[]).indexOf(m.v)>=0)return false;
    if(list.some(function(s){return s.v===m.v;}))return SH.ready=true;
    return fetch(CFG.packUrl+'shell.txt?v='+m.v).then(function(r){if(!r.ok)throw new Error('HTTP '+r.status);return r.text();}).then(function(html){
      if(html.length!==m.len||shash(html)!==m.h)throw new Error('page incomplète');
      var slot=cur.slot==='shell_a'?'shell_b':'shell_a';   /* on n'écrase jamais la version en cours : elle reste le repli */
      OPSIS.kv.set('opsis.shells',list.filter(function(s){return s.slot!==slot;}));
      return OPSIS.idb.set(slot,{v:m.v,html:html}).then(function(ok){
        if(!ok)return false;
        SH.ready=OPSIS.kv.set('opsis.shells',list.filter(function(s){return s.slot!==slot;}).concat({slot:slot,v:m.v,t:m.t,api:m.api,len:m.len}));
        return SH.ready;
      });
    });
  }).catch(function(){return false;}).then(function(x){SH.busy=false;return x;});
}
SH.check=shellCheck;
if(CFG.packUrl){
  OPSIS.on('ready',function(){OPSIS.kv.del('opsis.packtry');OPSIS.kv.del('opsis.shelltry');setTimeout(function(){packCheck().then(shellCheck);},3000);});
  /* l'app reste souvent ouverte en arrière-plan : au retour, on revérifie, et on recharge si l'accueil est affiché */
  document.addEventListener('visibilitychange',function(){
    var now=OPSIS.now();
    if(document.hidden){PACK.hiddenAt=now;return;}
    var away=PACK.hiddenAt?now-PACK.hiddenAt:0,newDay=PACK.hiddenAt&&OPSIS.day(PACK.hiddenAt)!==OPSIS.day(now);
    if((newDay||((PACK.ready||SH.ready)&&away>600000))&&OPSIS.idle&&OPSIS.idle()){location.reload();return;}
    if(now-PACK.last>3600000){PACK.last=now;packCheck().then(shellCheck);}
  });
}

/* instantané embarqué : balise JSON (app autonome) ou fichiers data/*.json */
function loadSnapshot(){
  if(PACK.active)return Promise.resolve(PACK.active);
  var el=document.getElementById('opsis-data');
  var base=(CFG.dataUrl||'data/');
  var core=el?Promise.resolve(JSON.parse(el.textContent)):Promise.all([fetch(base+'content.json'),fetch(base+'covers.json')]).then(function(r){
    if(!r[0].ok||!r[1].ok)throw new Error('données introuvables');
    return Promise.all([r[0].json(),r[1].json()]).then(function(a){a[0].COVERS=a[1];return a[0];});
  });
  return core.then(function(c){
    c.TH=c.TH||{};
    return fetch(base+'adventure_stories_15m.json').then(function(r){if(!r.ok)throw 0;return r.json();}).catch(function(){return null;}).then(function(long){
      if(long){
        var entries=long.stories||{};
        Object.keys(entries).forEach(function(id){
          Object.keys(c.D||{}).forEach(function(k){
            var a=c.D[k]||[];
            for(var i=0;i<a.length;i++){
              if(a[i]&&a[i].id===id){
                a[i].body=entries[id].body;
                if(entries[id].src)a[i].src=entries[id].src;
                break;
              }
            }
          });
        });
        c.FMT=Object.assign(c.FMT||{},long.FMT||{});
      }
      return fetch(base+'crime_mystery_15m.json').then(function(r){if(!r.ok)throw 0;return r.json();}).catch(function(){return null;}).then(function(crime){
        if(crime){
          Object.keys(crime.stories||{}).forEach(function(id){
            var item=crime.stories[id];
            Object.keys(c.D||{}).forEach(function(k){
              var a=c.D[k]||[];
              for(var i=0;i<a.length;i++)if(a[i]&&a[i].id===id){
                if(item.append)a[i].body=(a[i].body||[]).concat(item.append);
                if(item.body)a[i].body=item.body;
                break;
              }
            });
          });
          c.FMT=Object.assign(c.FMT||{},crime.FMT||{});
        }
        function mergePeoplePack(pack){
          if(!pack)return;
          Object.keys(pack.stories||{}).forEach(function(id){
            var item=pack.stories[id],found=false;
            Object.keys(c.D||{}).forEach(function(k){
              var a=c.D[k]||[];
              for(var i=0;i<a.length;i++)if(a[i]&&a[i].id===id){
                if(item.append)a[i].body=(a[i].body||[]).concat(item.append);
                if(item.body)a[i].body=item.body;
                if(item.src)a[i].src=item.src;
                found=true;break;
              }
            });
            if(!found&&item.data&&item.series){c.D[item.series]=c.D[item.series]||[];c.D[item.series].push(item.data);}
          });
          c.FMT=Object.assign(c.FMT||{},pack.FMT||{});
          Object.keys(pack.FIN||{}).forEach(function(id){c.FIN=c.FIN||{};c.FIN[id]=Object.assign(c.FIN[id]||{},pack.FIN[id]);});
        }
        return fetch(base+'personnes_finance_15m.json').then(function(r){if(!r.ok)throw 0;return r.json();}).catch(function(){return null;}).then(function(finance){
          mergePeoplePack(finance);
          return fetch(base+'personnes_identites_15m.json').then(function(r){if(!r.ok)throw 0;return r.json();}).catch(function(){return null;}).then(function(identites){
            mergePeoplePack(identites);
            return fetch(base+'histoire_15m_extension.json').then(function(r){if(!r.ok)throw 0;return r.json();}).catch(function(){return null;}).then(function(pack){
              if(pack&&pack.stories){Object.keys(pack.stories).forEach(function(id){Object.keys(c.D||{}).some(function(k){var a=c.D[k];if(!Array.isArray(a))return false;var st=a.find(function(x){return x&&x.id===id;});if(st&&Array.isArray(st.body)){st.body=st.body.concat(pack.stories[id]||[]);return true;}return false;});});}
              c.FMT=Object.assign(c.FMT||{},pack&&pack.FMT||{});
              if(pack&&pack.rewrites){Object.keys(pack.rewrites).forEach(function(id){Object.keys(c.D||{}).some(function(k){var a=c.D[k];if(!Array.isArray(a))return false;var st=a.find(function(x){return x&&x.id===id;});if(st){var rw=pack.rewrites[id],wc=function(b){return (b||[]).join(' ').split(/\s+/).length;};if(Array.isArray(rw.body)&&wc(rw.body)<wc(st.body))return true;if(rw.name)st.name=rw.name;if(rw.sub)st.sub=rw.sub;if(Array.isArray(rw.body))st.body=rw.body;if(rw.src)st.src=rw.src;return true;}return false;});});}
              return fetch(base+'lives_15m.json').then(function(r){if(!r.ok)throw 0;return r.json();}).catch(function(){return null;}).then(function(lifePack){
                if(lifePack&&lifePack.stories){Object.keys(lifePack.stories).forEach(function(id){
                  var life=(c.LIVES||{})[id];
                  if(!life||!Array.isArray(life.eps))return;
                  (lifePack.stories[id]||[]).forEach(function(ep){
                    if(!life.eps.some(function(existing){return existing.t===ep.t;}))life.eps.push(ep);
                  });
                });}
                return fetch(base+'15m_three_stories.json').then(function(r){if(!r.ok)throw 0;return r.json();}).catch(function(){return null;}).then(function(longPack){
                  if(longPack){
                    function insertAt(target,item){
                      if(!target||!Array.isArray(target.body))return;
                      if(item.before&&Array.isArray(item.append)){
                        var bi=target.body.indexOf(item.before);
                        if(bi>=0)target.body.splice.apply(target.body,[bi,0].concat(item.append));
                        else target.body=target.body.concat(item.append);
                      }
                      if(item.replaceFrom&&Array.isArray(item.tail)){
                        var ri=target.body.indexOf(item.replaceFrom);
                        if(ri>=0)target.body.splice.apply(target.body,[ri,target.body.length-ri].concat(item.tail));
                      }
                    }
                    var entries=longPack.stories||{};
                    Object.keys(entries).forEach(function(id){
                      var item=entries[id],target=null;
                      if(id==='pe01'){
                        Object.keys(c.D||{}).some(function(k){
                          var a=c.D[k]||[];
                          for(var i=0;i<a.length;i++)if(a[i]&&a[i].id===id){target=a[i];return true;}
                          return false;
                        });
                      }else if(id==='pt00')target=c.BOOK&&c.BOOK.prologue;
                      else if(id==='pt53')target=c.BOOK&&c.BOOK.kanye;
                      if(target){
                        insertAt(target,item);
                        if(item.src&&id==='pe01')target.src=item.src;
                        if(item.src&&id==='pt00'&&c.BSRC)c.BSRC.pro=item.src;
                        if(item.src&&id==='pt53'&&c.BSRC)c.BSRC['Kanye West']=item.src;
                        if(id==='pt00'&&target.body)target.words=target.body.join(' ').split(/\s+/).filter(Boolean).length;
                        if(id==='pt53'&&target.body)target.words=target.body.join(' ').split(/\s+/).filter(Boolean).length;
                      }
                    });
                    c.FMT=Object.assign(c.FMT||{},longPack.FMT||{});
                  }
                  return fetch(base+'long15.json').then(function(r){if(!r.ok)throw 0;return r.json();}).catch(function(){return null;}).then(function(L){
                    if(L&&L.stories){
                      Object.keys(L.stories).forEach(function(id){
                        var it=L.stories[id],tg=null,por=null;
                        Object.keys(c.D||{}).some(function(k){var a=c.D[k]||[];for(var i=0;i<a.length;i++)if(a[i]&&a[i].id===id){tg=a[i];return true;}return false;});
                        if(!tg&&c.BOOK&&c.BOOK.portraits)for(var j=0;j<c.BOOK.portraits.length;j++)if(c.BOOK.portraits[j].id===id){tg=por=c.BOOK.portraits[j];break;}
                        if(!tg)return;
                        if(Array.isArray(it.body)){tg.body=it.body;if(por||tg.words!=null)tg.words=it.body.join(' ').split(/\s+/).filter(Boolean).length;}
                        if(it.src){if(por&&c.BSRC)c.BSRC[por.name]=it.src;else tg.src=it.src;}
                      });
                      c.FMT=Object.assign(c.FMT||{},L.FMT||{});
                    }
                    return c;
                  });
                });
              });
            });
          });
        });
      });

    });
  });
}

/* applique des lignes {id,series,pos,status,data,lens,cover} au contenu */
function applyRows(DATA,rows){
  var touched={};
  rows.forEach(function(r){
    var n=dname(r.series),arr=DATA.D[n]||(n==='DJD'?(DATA.D[n]=[]):null);if(!arr)return;
    var pos=DATA._pos[n]||(DATA._pos[n]=arr.map(function(_,i){return i;}));
    var i=-1;for(var k=0;k<arr.length;k++)if(arr[k].id===r.id){i=k;break;}
    if(r.status==='archived'){if(i>=0){arr.splice(i,1);pos.splice(i,1);}delete DATA.LENS[r.id];return;}
    if(i>=0){arr[i]=r.data;pos[i]=r.pos;}
    else if(n!=='DJD'&&arr.length>=30){if(window.console)console.warn('OPSIS : série '+r.series+' complète (30), '+r.id+' ignorée — utilisez la série « dj »');return;}
    else{var j=0;while(j<pos.length&&pos[j]<=r.pos)j++;arr.splice(j,0,r.data);pos.splice(j,0,r.pos);}
    if(r.lens)DATA.LENS[r.id]=r.lens;
    if(r.duration){DATA.FMT=DATA.FMT||{};DATA.FMT[r.id]=r.duration;}
    if(n==='DJD'){var di=arr.indexOf(r.data);if(di>=0)arr[di].published_at=arr[di].published_at||r.published_at;}
    if(r.cover)DATA.COVERS[r.id]=r.cover;
    touched[r.id]=1;
  });
  return touched;
}

function fetchDelta(cursor){
  var out=[],page=500;
  function next(off){
    var q='/rest/v1/stories?select=id,series,pos,status,data,lens,cover,sync_at,published_at&sync_at=gt.'+encodeURIComponent(cursor)+'&order=sync_at.asc&limit='+page+'&offset='+off;
    return OPSIS.api(q).then(function(rows){out=out.concat(rows||[]);return rows&&rows.length===page?next(off+page):out;});
  }
  return next(0);
}

/* flux de publication : data/feed.json (hébergé avec le site) = les histoires publiées depuis l'instantané.
   Une histoire du jour n'apparaît qu'à sa date (published_at). Copie locale gardée pour lire hors connexion. */
function loadFeed(DATA){
  var url=CFG.feedUrl||'data/feed.json';
  var get=function(u){return fetch(u,{cache:'no-cache'}).then(function(r){if(!r.ok)throw new Error('feed');return r.json();});};
  /* 1) flux en ligne (copie gardée sur l'appareil) ; 2) sinon dernière copie gardée ; 3) sinon copie embarquée dans l'app, sans écraser la précédente */
  /* la copie est gardée même si la réponse arrive après le délai ; dans l'app native elle reste valable tant qu'elle est plus récente que l'app installée */
  return OPSIS.timeout(get(url).then(function(j){var rows=(j&&j.rows)||[];OPSIS.idb.set('feed',{builtAt:DATA.builtAt,at:OPSIS.now(),rows:rows});return rows;}),CFG.contentTimeoutMs||2500).then(function(rows){return rows;},function(){return OPSIS.idb.get('feed').then(function(c){return c&&(CFG.packUrl?c.at>(PACK.emb||0):c.builtAt===DATA.builtAt)?c.rows:null;}).catch(function(){return null;}).then(function(rows){
    if(rows)return rows;
    if(url==='data/feed.json')return [];
    return get('data/feed.json').then(function(j){return (j&&j.rows)||[];}).catch(function(){return [];});
  });}).then(function(rows){
    var t=new Date(OPSIS.now()).toISOString();
    rows=rows.filter(function(r){return r&&r.id&&r.data&&r.series&&(!r.published_at||r.published_at<=t);});
    if(rows.length){applyRows(DATA,rows);DATA.source='feed';DATA.fresh=rows.length;}
    return DATA;
  });
}
OPSIS.loadContent=function(){
  return packOpen().then(loadSnapshot).then(function(DATA){
    DATA._pos={};DATA.builtAt=DATA.builtAt||'2000-01-01T00:00:00Z';DATA.meta=DATA.meta||{};
    DATA.source='snapshot';
    return loadFeed(DATA);
  }).then(function(DATA){
    if(!OPSIS.live)return DATA;
    return OPSIS.idb.get('delta').then(function(cache){
      cache=cache&&cache.builtAt===DATA.builtAt?cache:{builtAt:DATA.builtAt,cursor:DATA.builtAt,rows:{},meta:{}};
      var rows=Object.keys(cache.rows).map(function(k){return cache.rows[k];});
      if(rows.length){applyRows(DATA,rows);DATA.source='cache';}
      Object.keys(cache.meta||{}).forEach(function(k){DATA[k]=cache.meta[k];});
      return OPSIS.timeout(Promise.all([fetchDelta(cache.cursor),OPSIS.api('/rest/v1/content_meta?select=key,value,updated_at&updated_at=gt.'+encodeURIComponent(cache.cursor))]),CFG.contentTimeoutMs||2500).then(function(res){
        var fresh=res[0]||[],meta=res[1]||[];
        if(fresh.length||meta.length){
          applyRows(DATA,fresh);
          meta.forEach(function(m){DATA[m.key]=m.value;cache.meta[m.key]=m.value;});
          fresh.forEach(function(r){cache.rows[r.id]=r;if(r.sync_at>cache.cursor)cache.cursor=r.sync_at;});
          meta.forEach(function(m){if(m.updated_at>cache.cursor)cache.cursor=m.updated_at;});
          DATA.source='live';DATA.fresh=fresh.length;
          OPSIS.idb.set('delta',cache);
        }
        return DATA;
      },function(){return DATA;});
    });
  });
};
})();
