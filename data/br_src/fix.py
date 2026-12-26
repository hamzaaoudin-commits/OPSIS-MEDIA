from ex import count
def rep(p,a,b):
    t=open(p).read(); assert a in t,(p,a[:50]); open(p,'w').write(t.replace(a,b,1))
P='mq26.txt'
rep(P,"personne en dehors du milieu ne le sait encore. La petite","personne en dehors du milieu ne le sait encore.\n\nLa petite")
rep(P," Au cimetière de Herzogenaurach, on les enterre aux deux extrémités, aussi loin l'un de l'autre que le terrain le permet.","")
rep(P,"ses fils qui reprenaient la bataille.","ses fils qui reprenaient la bataille. Au cimetière de Herzogenaurach, on les enterre aux deux extrémités, aussi loin l'un de l'autre que le terrain le permet.")
P='mq27.txt'
rep(P,"Il devient menuisier.\n\nIl apprend","Il devient menuisier. Il apprend")
rep(P,"Godtfred, devenu adulte, part voir les clients. Il veut","Godtfred va aussi voir les clients sur place. Il veut")
rep(P,"Le village où l'on allait en carriole a maintenant","Le village aux quelques fermes a maintenant")
P='mq28.txt'
rep(P,"correspondances.\n\nCelui","correspondances. Celui")
rep(P," Et une seule opération de tri suffit à relier n'importe quel point à n'importe quel autre.","")
rep(P,"mais il arrive le matin.","mais il arrive le matin. Et une seule opération de tri suffit à relier n'importe quel point à n'importe quel autre.")
t=open(P).read()
i=t.index("On peut avoir raison"); j=t.index("\n\n",i); a=t[i:j]; t=t[:i]+t[j+2:]
k=t.index("Le calcul a quelque chose"); m=t.index("\n\n",k); t=t[:m+2]+a+"\n\n"+t[m+2:]
i=t.index("À partir de 1978"); j=t.index("\n\n",i); a=t[i:j]; t=t[:i]+t[j+2:]
k=t.index("Il reste une entrave"); m=t.index("\n\n",k); t=t[:m+2]+a+"\n\n"+t[m+2:]
t=t.replace("# Trois cents kilos et quelques","# Trois tonnes et demie").replace("né à quelques dizaines de kilomètres de là","né à une centaine de kilomètres de là")
open(P,'w').write(t)
P='mq29.txt'
t=open(P).read()
i=t.index("Le choix n'a rien d'une coquetterie"); j=t.index("\n\n",i); t=t[:i]+t[j+2:]; open(P,'w').write(t)
rep(P," Une campagne habile, des restaurants à la mode, une génération qui se met à courir le matin et à surveiller ce qu'elle avale :","")
rep(P,"sans avoir l'air de s'abstenir. Au comptoir,","sans avoir l'air de s'abstenir. Une campagne habile, des restaurants à la mode, une génération qui se met à courir le matin et à surveiller ce qu'elle avale font le reste. Au comptoir,")
rep(P,"Leven est un homme d'argent avant d'être un homme d'eau, il avait grandi loin des vignes, et il dirige","Leven dirige")
rep(P,"faites. L'un d'eux","faites. Or l'un d'eux")
rep(P,"détient à elle seule quelques pour cent","détient à elle seule environ six pour cent")
rep(P," Le monde découvre à la télévision l'envers de la source : des cuves, des tuyaux, des cadrans. Au début du printemps,"," Début mars,")
def after(x,add):
    rep(P,x,x+"\n\n"+add)
after("très loin du pays où l'eau jaillit.\n\nC'est une idée neuve à l'époque. Ce que Harmsworth met en caisses ne vaut presque rien à la source : de l'eau et du gaz. Tout le prix vient de ce qu'on raconte autour, de la forme du verre, de la couleur verte qu'on reconnaît de l'autre bout d'une salle, du nom français qui sonne bien dans un club de Londres ou sur la terrasse d'un hôtel des colonies. Il a compris qu'on pouvait vendre à des gens qui ont déjà de l'eau une raison d'en acheter une autre.","La cour d'Angleterre lui accorde sa caution, et l'on peut l'imprimer sur les réclames : ce que boit le roi, le pays veut le boire. Pendant des années, une petite commune du Gard envoie ainsi des caisses jusqu'aux Indes, sans que beaucoup de Français sachent qu'ils possèdent chez eux une eau célèbre. Harmsworth meurt en 1933. La bouteille en forme de massue lui survit.")
after("en achetant au passage d'autres sources. Il fait dessiner des affiches par des artistes, dont Salvador Dalí. Il fait de la petite eau des Anglais une affaire qui vend jusqu'à cent trente millions de bouteilles par an.","La publicité devient une de ses grandes affaires. La maison ne se contente pas d'affirmer que son eau est bonne : elle lui donne un caractère, une couleur, un bruit, celui des bulles qui montent quand on verse. En France, la bouteille passe dans les cafés et sur les tables de famille. Puis les autres sources rachetées par le groupe, en France d'abord et plus tard aux États-Unis, font de l'homme de Vergèze un marchand d'eaux au pluriel, qui vend aussi de l'eau plate sous d'autres noms. La bouteille verte reste le drapeau de l'ensemble.")
after("On l'achète parce qu'on croit qu'elle ne contient rien.","Il faut pourtant répondre, et vite. Du côté américain, la filiale a ses propres dirigeants, son président Ronald Davis, ses distributeurs, des journalistes qui appellent et des rayons entiers remplis de bouteilles dont on ne sait plus quoi dire. Du côté français, on a une source dont on est sûr et une réputation vieille de près d'un siècle. Chacun parle depuis son bord de l'océan, avec les informations qu'il a ce jour-là.")
after("doit désormais prouver chacune de ses phrases.","Il y a une ironie particulière dans ce moment. La bouteille avait servi à des chimistes à vérifier leurs instruments, et c'est désormais chacune de ses affirmations qu'on passe au laboratoire. Des autorités de plusieurs pays font leurs propres analyses. Les journaux publient des chiffres en parties par milliard, une unité que leurs lecteurs n'avaient jamais eu à connaître.")
after("Le cours continue de baisser.","Détruire cent soixante millions de bouteilles n'est pas une image. Il faut les reprendre dans les magasins, dans les caves des restaurants, dans les entrepôts, dans les bars des hôtels et les chariots des compagnies aériennes, sur plusieurs continents, puis vider, broyer le verre et recommencer. Le produit d'une usine entière repart en sens inverse. Pour une entreprise qui ne vend pratiquement que ce qu'elle met en bouteilles, chaque semaine sans livraison est une semaine sans recettes.")
for f in ['mq26.txt','mq27.txt','mq28.txt','mq29.txt']: count(f)
