import json
G={
'icons':[('Musique et scène','pt01 pt02 pt03 pt11 pt12 pt13 pt14 pt17 pt18 pt20 pt22 pt50 pt52 pt53'),
 ('Cinéma et télévision','pt04 pt05 pt15 pt23 pt24 pt48 pt49'),
 ('Champions','pt06 pt08 pt09 pt10 pt29 pt30 pt31 pt32 pt43 pt47 pt51 sp08 sp09 sp15 sp19 ld25'),
 ('Art, mode et lettres','pt25 pt26 pt27 pr13 fa11 im23 lc07'),
 ('Fortunes','pt19 pt21 pt35 pt36 pt37 pt40'),
 ('Figures de l\'Histoire','pr01 pr02 pr04 pr19 ld21 ld23 di23 ev08 ev20 ev24 fa22 es01 es09 es10 pt16'),
 ('Savants et pionniers','sc13 pt28')],
'brands':[('Naissances et paris','pt00 lc03'),('Crises et chutes','mq22 lc06 pt38')],
'discovery':[('Médecine et vivant','sc01 sc02 sc05 sc08 sc10'),('Matière, Terre et écritures','sc03 sc12 ce06'),('Machines qui pensent','du21 du23')],
'culture':[('Tournages','tm01 tm06 tm07 tm16 tm17 tm18 lc05 lc16'),('Héros et jeux','lc02 lc14'),('Livres','pr29')],
'crime':[('Escroqueries','ar01 ar04 ar06 ar07 ar15 ar28 ar29 pe01 pt33 pt34 pt39 pt41 pt42'),
 ('Imposteurs','ar10 ar13 ar24 ar25 im01 im02 im10 im16 im25 im27 im30'),
 ('Faussaires','ar18 ar19 fa01 fa03 fa04 fa12 fa15 fa18'),
 ('Casses et vols','cs01 cs04 cs05 cs06 cs21 cs29 cs30 ev03'),
 ('Meurtres et procès','pr14 pr22 pt44 pt45 pt46')],
'power':[('Espions et traîtres','es03 es05 es06 es08 es11 es13 es15 es16 es17 es18 es30'),
 ('Opérations secrètes','es07 es14 es21 es29 fa21'),('Au bord du gouffre','pn28 pr09')],
'adventure':[('Glace et sommets','ex03 ex08 ex09 ex10 ex23 sv01 sv06 sv07 sv08 sv09 sv10 sv15'),
 ('En mer','ex11 ex12 sv02 sv03 sv04 sv05 sv17 vh01 vh11'),
 ('Ciel et espace','ex24 pn25 sv29 sv30 sv14'),
 ('Déserts, forêts et grottes','ex17 ex19 ex27 sv16 sv18 sv28 vh17'),
 ('Évasions','ev01 ev02 ev04 ev06 ev16 ev19 ev21 ev22 ev23 ev28'),
 ('Exploits sportifs','sp11 vc01 vc06')],
'history':[('Batailles et révoltes','vc14 ev29'),('Droits et libertés','vc17 sp10 pr23 pr24'),('Affaires et catastrophes','es02 es25 pr05 ld30')],
}
G['adventure'].append(('Seuls contre tout','sv20 sv22 sv02 sv10 sv14 sv28'))
TH={}
for k,l in G.items():
    for n,ids in l:
        for i in ids.split():
            assert TH.get(i,k)==k,(i,TH[i],k); TH[i]=k
new=json.load(open('/tmp/p3/new.json'))
print([i for i in new if i not in TH],[i for i in TH if i not in new])
import collections;print(collections.Counter(TH.values()))
