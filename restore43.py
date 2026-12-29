import fitz, shutil, re, json, pathlib
P=pathlib.Path
src=P('out/KOTZA_6_001-689_V42.pdf');dst=P('out/KOTZA_6_001-689_V43.pdf')
shutil.copyfile(src,dst);d=fitz.open(dst)
base='/usr/share/fonts/truetype/liberation/'
fonts={k:base+'LiberationSerif-'+v+'.ttf' for k,v in {'R':'Regular','B':'Bold','I':'Italic','BI':'BoldItalic'}.items()}
f={k:fitz.Font(fontfile=v) for k,v in fonts.items()}
colors={'black':(.06,.06,.06),'red':(.64,.07,.10),'green':(.02,.39,.19),'blue':(.10,.24,.47),'pink':(.65,.06,.34),'orange':(.72,.37,.09)}
groups={
657:[
((67,72,349,173),89,20,9.3,'R','black',[
"L'électrovanne ({B:black|repère 1}) étant fermée, nous",
"avons vu que l'huile sous pression qui arrive",
"au cœur de la bobine ({B:black|repère 2}) est aussitôt",
"évacuée par l'orifice de décharge ({B:black|repère 3})",
"de plus gros diamètre."],True),
((68,193,349,255),209,20,9.3,'R','black',[
"La pression ne pouvant pas augmenter au","cœur de la bobine, celle-ci reste en butée sur","la gauche, poussée par son ressort de rappel."],True),
((68,273,349,353),288,20,9.3,'R','black',[
"Aucune pression ne s'exerçant sous le piston","de commande ({B:black|repère 4}) du balancier, il reste","en position basse, repoussé par le ressort de","rappel ({B:black|repère 5})."],True),
((69,370,350,435),387,20,9.3,'R','black',[
"Le balancier pousse donc vers le haut le","plateau annulaire ({B:black|repère 6}) qui supporte les","tiges poussoir."],True),
((387,527,667,628),542,20,9.3,'R','black',[
"Lorsqu'on alimente l'électrovanne, un gros","afflux d'huile sous pression arrive à gauche de","la bobine, en quantité bien plus importante que","celle qui est évacuée par l'orifice de décharge","({B:black|repère 3})."],True)],
658:[
((91,58,376,98),74,20,9.3,'R','black',[
"Nous avons représenté ci-contre les 4 cylindres","de notre compresseur."],True),
((91,114,376,174),130,20,9.3,'R','black',[
"Chaque cylindre est équipé du dispositif de","réduction de puissance par levée du clapet","d'aspiration que nous venons de décrire."],True),
((92,190,376,250),206,20,9.3,'R','black',[
"Une électrovanne pilote ({B:black|repère 1}) commande","l'admission de l'huile sous pression qui arrive","du refoulement de la pompe à huile."],True),
((92,266,376,344),282,20,9.3,'R','black',[
"Sur le schéma, l'électrovanne pilote est sous","tension et elle est donc ouverte. Cela permet à","l'huile sous pression de passer dans les canaux","du dispositif de régulation de puissance."],True),
((92,362,376,438),377,19.5,9.3,'R','black',[
"Tandis que les cylindres {B:black|2, 3} et {B:black|4} disposent","chacun d'une électrovanne de commande, le","cylindre {B:black|1} n'en est pas équipé. Il devient donc","actif dès que l'électrovanne pilote s'ouvre."],True),
((94,962,376,1038),978,19.5,9.3,'I','black',[
"En résumé, tel que le système est actuellement","représenté, le compresseur n'a que 3 cylindres","actifs sur 4 et il ne fournit donc que 75% de sa","puissance."],True)],
659:[
((73,71,670,111),87,20,9.3,'R','black',[
"Enfin, l'auteur vous invite à être d'une très grande prudence lorsque vous envisagez ‘d'ouvrir’ un","modèle de compresseur que vous ne connaissez pas."],True),
((154,127,669,176),143,22,10,'BI','red',[
"Tout d'abord, ouvrir un compresseur ne se fait pas sans raisons, cela","se prépare et nécessite du matériel et des compétences."],False),
((154,179,669,224),195,22,10,'BI','red',[
"Imaginez simplement qu'un joint s'arrache au démontage : vous","auriez bonne mine !"],False),
((74,251,421,290),266,20,9.3,'R','black',[
"Reprenons notre compresseur équipé de réductions de","puissance par action sur les clapets d'aspiration."],True),
((75,310,423,408),325,20,9.3,'R','black',[
"Si vous commencez à déculasser un compresseur de ce","type sans connaître la procédure, les très gros ressorts","placés au-dessus des clapets de refoulement vont pousser","la culasse vers l'extérieur avec une force très importante","et vous risquez un accident (selon les modèles, il faut"],True),
((75,409,668,433),425,20,9.3,'R','black',[
"utiliser au moins 2 vis plus longues pour débander les ressorts.)."],False)],
660:[],
661:[
((90,151,682,215),168,21,9.3,'R','black',[
"S'il est un appareil très méconnu (et souvent redouté par de nombreux techniciens), c'est bien le",
"pressostat différentiel d'huile, communément appelé \" pressostat d'huile \", qui équipe la plupart des",
"compresseurs lorsque leur puissance est supérieure à une dizaine de kW."],True),
((90,231,682,275),247,21,9.3,'R','black',[
"Le rôle de cet appareil est d'arrêter le compresseur si la pression d'huile devient insuffisante pour",
"assurer une lubrification correcte, afin d'éviter la \" casse mécanique \" par manque de lubrification."],True),
((90,290,682,329),305,20,9.3,'R','black',[
"Un pressostat d'huile est facilement reconnaissable par ses 2 soufflets généralement installés face","à face, comme représenté ci-dessous."],True),
((114,683,681,725),700,20,9.3,'R','black',[
"{B:black|Repère 1 :} Le soufflet supérieur est repéré \" LP \" ou \" BP \" et il doit être raccordé de sorte","à mesurer la pression qui règne dans le carter du compresseur."],True),
((114,729,681,770),745,20,9.3,'R','black',[
"{B:black|Repère 2 :} Nous verrons qu'il est recommandé de raccorder le soufflet \" LP \" directement sur","le carter."],True)],
662:[
((445,129,668,305),145,19.5,9.3,'R','black',[
"{B:black|Figure 1 :} Le compresseur étant à","l'arrêt, il n'y a pas de pression","d'huile et c'est la {B:blue|BP} qui exerce sa","force {B:blue|Fo} sur les 2 soufflets (ces 2","forces étant en opposition, elles","s'annulent). La Force {B:orange|Fr} due au","ressort de réglage, pousse le soufflet","‘LP’ vers le bas et maintient donc","le contact A fermé."],True),
((445,321,668,436),336,19.5,9.3,'R','black',[
"{B:black|Figure 2 :} Le compresseur étant en","service, la pression d'huile vient","exercer sa force {B:green|Fh} dans le soufflet","inférieur. A ce moment, si {B:green|Fh} est","supérieure à {B:blue|Fo} + {B:orange|Fr} le contact A","s'ouvre."],True),
((76,463,365,520),479,20,9.3,'R','black',[
"Nous verrons très bientôt ce que commande le","contact A. Auparavant, il est très important de","bien comprendre que :"],True)],
663:[
((330,110,662,172),126,20,9.3,'R','black',[
"A l'aspiration de la pompe à huile, la pression est égale","à la pression régnant dans le carter, c'est à dire {B:blue|5 bar}","dans notre exemple."],True),
((330,191,664,277),207,21,9.3,'R','black',[
"Au refoulement de la pompe, on mesure une pression","de {B:green|8 bar}. L'augmentation de pression fournie par","la pompe (qu'on appelle la {B:black|HMT}, ou Hauteur","Manométrique Totale) est donc égale à {B:green|8} - {B:blue|5} = {B:black|3 bar}."],True),
((330,290,665,335),306,22,9.3,'B','pink',[
"La HMT d'une pompe à huile est égale à la","Pression de refoulement de la pompe - la BP."],True),
((65,346,663,388),362,20,9.3,'R','black',[
"A présent, reprenons ci-dessous l'exemple précédent avec une {B:blue|BP} de {B:blue|5 bar} en admettant que le res-","sort de réglage exerce une pression de {B:orange|2,5 bar}."],True)],
664:[
((357,107,706,148),123,20,9.3,'R','black',[
"Si le contact {B:black|A} était câblé en série avec la bobine du","contacteur {B:black|K}, dès que le compresseur aurait démarré :"],True),
((401,170,706,229),187,20,9.3,'R','black',[
"Si la pression d'huile est trop faible, le contact {B:black|A}","resterait fermé et le compresseur tournerait sans","lubrification : ce serait la casse assurée !"],True),
((401,241,706,280),256,20,9.3,'R','black',[
"Si la pression d'huile est correcte, le contact {B:black|A}","s'ouvrirait et le compresseur s'arrêterait aussitôt !"],True),
((357,300,706,358),315,20,9.3,'R','black',[
"Notez que si on utilisait un contact à fermeture, le","compresseur ne pourrait pas démarrer puisqu'il n'y a pas","de pression à l'arrêt !"],True),
((113,773,704,851),789,20,9.3,'R','black',[
"Le contacteur du compresseur (bobine {B:black|K}) est câblé en série avec le contact {B:black|L-M} (contact à","ouverture) du pressostat, en passant par le contact repéré {B:black|C}. Si le compresseur est en demande de","froid et si les contacts de commande, de sécurités (pressostat HP, BP, etc.) et d'asservissements","(contrôleur de débit, pompes, etc.) sont fermés, le compresseur peut démarrer. A ce moment :"],True)],
665:[
((82,78,666,128),95,22,9.3,'R','black',[
"La durée de cette temporisation (indiquée dans l'appareil) doit être spécifiée à la commande. En","version standard, les pressostats d'huile peuvent être temporisés à 45, 60, 90 ou 120 secondes."],True),
((81,139,667,207),156,20,9.3,'R','black',[
"De plus, après une coupure, le bilame reste bloqué mécaniquement en position {B:black|L-S} ce qui interdit","le redémarrage du compresseur. L'intervention d'un technicien est donc indispensable pour réarmer","l'appareil (repère {B:black|D} page ci-contre), déterminer l'origine du dysfonctionnement et y remédier."],True),
((79,497,368,600),513,20,9.3,'R','black',[
"La résistance qui chauffe le bilame quand la","pression d'huile est insuffisante est conçue pour","fonctionner soit en 220V, soit en 110 V (cette","dernière tension est encore utilisée dans de","nombreux pays)."],True),
((78,620,368,703),636,20,9.3,'R','black',[
"Elle peut donc être alimentée en 110 V (entre les","bornes 0 et 110) ou en 220 V (entre les bornes 0","et 220). Dans ce dernier cas, l'alimentation","traverse une petite résistance chutrice."],True)],
666:[
((79,76,254,194),91,20,9.3,'R','black',[
"Sur les schémas électriques","que l'on trouve habituelle-","ment sur nos installations,","il est évident que le pres-","sostat d'huile est représenté","de façon simplifié."],True),
((79,213,254,312),229,20,9.3,'R','black',[
"Nous avons utilisé à droite","une façon courante de sym-","boliser l'appareil, afin de","simplifier au maximum la","lecture des schémas."],True),
((80,330,254,430),346,20,9.3,'R','black',[
"Entre {B:black|0} et {B:black|220}, on retrouve","{I:black|le contact pressostatique} {B:black|A}","qui coupe l'alimentation de","la résistance chauffante {B:black|B}","par montée de pression."],True),
((81,449,689,490),465,20,9.3,'R','black',[
"Entre {B:black|L} et {B:black|M}, on trouve {I:black|le contact thermostatique} {B:black|C} qui ouvre par montée de température (c'est la","fonction assurée par le bilame) et le réarmement manuel {B:black|D}."],True)],
667:[
((95,27,684,67),43,20,9.3,'R','black',[
"Reprenons le schéma précédent. Imaginons que le compresseur soit en service et qu'il se produise","un défaut d'huile suffisamment long pour provoquer la coupure par le pressostat."],True),
((94,88,684,167),104,20,9.3,'R','black',[
"L'ouverture du contact {B:black|L-M} arrêterait immédiatement le compresseur, ce qui est effectivement","parfait. Cependant, la phase restant présente sur {B:black|2} (et donc sur {B:black|0}), elle continuerait d'alimenter","la résistance chauffante et celle-ci resterait alors en permanence sous tension malgré que le","compresseur soit à l'arrêt."],True),
((94,187,684,246),203,20,9.3,'I','black',[
"D'une part, la résistance chaufferait exagérément (au risque de “ griller ”) et d'autre part, elle","continuerait de chauffer en permanence le bilame et tout appui sur le bouton \" Reset \" resterait sans","effet, car on ne peut réarmer l'appareil que si le bilame est \" froid \"."],True),
((176,261,678,326),278,22,10,'BI','red',[
"Après une coupure par un pressostat d'huile, la résistance chauffante","n'étant plus alimentée, il faut généralement compter entre 4 et 6 mn","avant de pouvoir réarmer l'appareil."],False)],
668:[
((83,94,686,134),110,20,9.3,'R','black',[
"Trouver la cause d'une coupure par le pressostat de sécurité d'huile peut parfois se révéler très","complexe, comme vous le découvrirez au fur et à mesure de ce chapitre."],True),
((305,153,686,234),169,20,9.3,'R','black',[
"C'est pourquoi l'auteur vous recommande, dans la mesure du","possible, de toujours asservir la résistance chauffante du","pressostat à un contact à fermeture du compresseur, comme","représenté ci-contre."],True),
((305,254,686,314),269,20,9.3,'R','black',[
"Avec ce câblage, dès que le compresseur s'arrête, quelle qu'en","soit la raison, on interdit radicalement toute possibilité","d'alimentation parasite de la résistance."],True),
((305,333,686,373),350,20,9.3,'BI','pink',[
"Cette petite précaution de câblage pourra vous éviter bien","des ennuis."],True),
((84,476,555,535),492,20,9.3,'R','black',[
"Dans le cadre de la maintenance d'un compresseur équipé d'un pressostat","d'huile, il est fortement recommandé de vérifier périodiquement le bon","fonctionnement de celui-ci."],True)]
}
margins={
657:[(0,0,40,1125),(716,0,750,1125)],
658:[(695,0,750,1104),(82,0,750,19),(0,1106,750,1125)],
659:[(0,0,50,1125),(721,0,750,1125),(0,0,675,23)],
660:[(717,0,750,1125),(0,0,17,1125),(0,885,62,1125)],
661:[(0,0,62,1125),(732,0,750,1125)],
662:[(670,0,750,1125),(70,0,750,22),(0,1109,750,1125)],
663:[(720,0,750,1125),(0,0,40,1125),(0,1101,750,1125)],
664:[(0,0,27,1125),(708,0,750,1125)],
665:[(0,0,45,1125),(716,0,750,1125)],
666:[(0,0,17,1125),(695,0,750,1125)],
667:[(0,0,60,1125),(737,0,750,1125)],
668:[(694,0,750,1125),(85,0,750,20),(0,1110,750,1125)]
}
hidden={660:[((106,746,688,1060),[
"1. : Vrai. Il y a toujours dans ce cas 2 cylindres par culasse et l'électrovanne élimine la culasse",
"entière. - 2 : Vrai. Cela permet, en cas de panne de l'électrovanne, de conserver au",
"compresseur sa puissance maximum. - 3 : Vrai. Tout se passe comme si on était en présence",
"de la panne du compresseur trop petit. - 4 : Vrai. Chaque culasse représentant environ 33%",
"de la puissance totale il peut fournir 100% (3 culasses actives), 66% (2 culasses actives) ou",
"33% avec une seule culasse active. - 5 : Faux. Chaque clapet s'ouvre et se ferme environ",
"24 fois par seconde, ce qui est déjà énorme. - 6 : Vrai. Cela permet d'obtenir 25%, 50%, 75%",
"ou 100% de la puissance totale. - 7 : Faux. L'électrovanne n'agit que sur un cylindre et en",
"aucun cas sur une culasse (sur notre compresseur, chaque culasse contient 2 cylindres et",
"chaque cylindre est équipé de son propre système). - 8 : Vrai. Ainsi, le compresseur peut",
"démarrer à vide couplé en étoile et c'est au moment du couplage en triangle que",
"l'électrovanne pilote sera alimentée. - 9 : Faux. Au contraire, plus aucun cylindre ne",
"pouvant être actif, si le compresseur tourne il absorbe de la puissance électrique mais il ne",
"fournit absolument aucune puissance frigorifique. - 10 : Faux. Au contraire, soit la",
"régulation rend le cylindre inactif, soit il y a un problème de clapet. - 11 : Vrai. Sinon, c'est",
"le début de longs ennuis !"])]}
# Hand-checked diagram labels; no visual redrawing.
diagocr={
662:[
((80,135,397,426),[(97,181,'BP'),(192,180,'Fr'),(202,235,'Fo'),(101,235,'Soufflet LP'),(101,340,'Soufflet OIL'),(200,329,'Fo'),(94,377,'BP'),(195,283,'A'),(122,410,'Figure 1'),(256,177,'BP'),(351,182,'Fr'),(355,232,'Fo'),(359,333,'Fh'),(359,285,'A'),(244,374,'HUILE'),(284,411,'Figure 2')]),
((371,458,659,867),[(516,510,'6 bar'),(391,542,'6 bar'),(599,555,'6 bar'),(575,493,'LP'),(575,547,'OIL'),(378,629,'BP'),(543,644,'ARRÊT'),(516,704,'8 bar'),(391,734,'5 bar'),(595,752,'5 bar'),(575,692,'LP'),(575,744,'OIL'),(378,817,'BP'),(568,845,'MARCHE')])],
663:[
((66,102,324,329),[(91,135,'5 bar'),(194,130,'8 bar'),(220,170,'Vers circuits de'),(233,189,'lubrification'),(145,227,'5 bar'),(252,268,'Pompe'),(253,284,'à huile')]),
((335,407,658,682),[(344,447,'BP'),(447,444,'Fr'),(435,467,'2,5 bar'),(446,508,'Fo'),(445,528,'5 bar'),(350,556,'A'),(435,557,'Contact'),(437,575,'Fermé'),(449,602,'Fh'),(439,625,'6,5 bar'),(358,663,'HUILE'),(505,447,'BP'),(608,445,'Fr'),(596,467,'2,5 bar'),(607,508,'Fo'),(606,529,'5 bar'),(510,556,'A'),(600,556,'Contact'),(601,575,'Ouvert'),(608,603,'Fh'),(607,625,'8 bar'),(520,663,'HUILE')]),
((429,804,653,1048),[(527,850,'Commande'),(527,868,'Sécurités'),(527,886,'Asservissements'),(468,936,'ΔP>'),(526,937,'A'),(561,924,'Contact du'),(561,943,'pressostat'),(561,960,"d'huile"),(494,1000,'K'),(536,989,'Contacteur'),(536,1006,'du'),(536,1024,'compresseur')])]
}
def runs(line,style,col):
 res=[]; i=0
 for m in re.finditer(r'\{([^:]+):([^|]+)\|([^}]+)\}',line):
  if i<m.start():res.append((line[i:m.start()],style,col))
  res.append((m.group(3),m.group(1),m.group(2)));i=m.end()
 if i<len(line): res.append((line[i:],style,col))
 return res
def draw(p,line,x,y,width,size,style,col,justify):
 rr=runs(line,style,col); raw=sum(f[s].text_length(t,fontsize=size) for t,s,c in rr);scale=min(1.,width/raw)
 if scale<.85:raise ValueError((p.number,line,scale))
 n=sum(t.count(' ') for t,s,c in rr);extra=(width-raw*scale)/n if justify and n else 0
 for t,s,c in rr:
  for token in re.findall(r'[^ ]+| +',t):
   tw=f[s].text_length(token,fontsize=size)*scale
   if token.isspace():x+=tw+extra*len(token);continue
   p.insert_text((x,y),token,fontname='K'+s,fontsize=size,color=colors[c],morph=(fitz.Point(x,y),fitz.Matrix(scale,1)));x+=tw
def rect(r):return fitz.Rect(*(v/1.7 for v in r))
for k,gg in groups.items():
 p=d[k]
 for r,*_ in gg:p.add_redact_annot(rect(r),fill=(1,1,1),cross_out=False)
 for r in margins[k]:p.add_redact_annot(rect(r)&p.rect,fill=(1,1,1),cross_out=False)
 for r,_ in hidden.get(k,[]):p.add_redact_annot(rect(r),fill=False,cross_out=False)
 for r,_ in diagocr.get(k,[]):p.add_redact_annot(rect(r),fill=False,cross_out=False)
 p.apply_redactions(images=0,graphics=0,text=0)
 for s in fonts:p.insert_font(fontname='K'+s,fontfile=fonts[s])
 for r,baseline,step,size,style,col,lines,just in gg:
  for i,line in enumerate(lines):draw(p,line,(r[0]+2)/1.7,(baseline+i*step)/1.7,(r[2]-r[0]-5)/1.7,size,style,col,just and i<len(lines)-1)
 for r,lines in hidden.get(k,[]):
  step=(r[3]-r[1]-3)/len(lines)
  for i,line in enumerate(lines):
   size=min(8.5,(r[2]-r[0]-8)/1.7/f['I'].text_length(line,fontsize=1))
   p.insert_text(((r[2]-3)/1.7,(r[3]-9-i*step)/1.7),line,fontsize=size,fontname='KI',rotate=180,render_mode=3)
 for r,labels in diagocr.get(k,[]):
  for x,y,t in labels:p.insert_text((x/1.7,y/1.7),t,fontsize=8,fontname="KR",render_mode=3)
d.saveIncr();d.close()
P('out/zones_V43.json').write_text(json.dumps({k:[g[0] for g in gg]+margins[k] for k,gg in groups.items()},indent=2))
