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

/* instantané embarqué : balise JSON (app autonome) ou fichiers data/*.json */
function loadSnapshot(){
  var el=document.getElementById('opsis-data');
  var base=(CFG.dataUrl||'data/');
  var core=el?Promise.resolve(JSON.parse(el.textContent)):Promise.all([fetch(base+'content.json'),fetch(base+'covers.json')]).then(function(r){
    if(!r[0].ok||!r[1].ok)throw new Error('données introuvables');
    return Promise.all([r[0].json(),r[1].json()]).then(function(a){a[0].COVERS=a[1];return a[0];});
  });
  return core.then(function(c){
    c.TH=c.TH||{}; Object.assign(c.TH,{pn28:'science',ce06:'science',sv29:'science',es21:'histoire',di23:'histoire',sv16:'histoire',sv30:'histoire',es11:'histoire',es13:'histoire',es14:'histoire',es15:'histoire',es16:'histoire',es17:'histoire',es18:'histoire',es29:'histoire',es30:'histoire',pr22:'crimes',lc02:'marques',lc03:'marques',lc05:'marques',lc06:'marques',lc07:'marques',lc14:'marques',lc16:'marques'});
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
  return OPSIS.timeout(get(url),CFG.contentTimeoutMs||2500).then(function(j){
    var rows=(j&&j.rows)||[];OPSIS.idb.set('feed',{builtAt:DATA.builtAt,rows:rows});return rows;
  },function(){return OPSIS.idb.get('feed').then(function(c){return c&&c.builtAt===DATA.builtAt?c.rows:null;}).catch(function(){return null;}).then(function(rows){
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
  return loadSnapshot().then(function(DATA){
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
