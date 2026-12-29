import fitz, shutil, re, json, pathlib
P=pathlib.Path
src=P('out/KOTZA_6_001-689_V41.pdf');dst=P('out/KOTZA_6_001-689_V42.pdf')
shutil.copyfile(src,dst);d=fitz.open(dst)
base='/usr/share/fonts/truetype/liberation/'
fonts={k:base+'LiberationSerif-'+v+'.ttf' for k,v in {'R':'Regular','B':'Bold','I':'Italic','BI':'BoldItalic'}.items()}
f={k:fitz.Font(fontfile=v) for k,v in fonts.items()}
colors={'black':(.06,.06,.06),'red':(.64,.07,.10),'green':(.02,.39,.19),'blue':(.10,.24,.47),'pink':(.65,.06,.34),'orange':(.72,.37,.09)}
groups={
649:[
((80,121,678,179),136,20,9.3,'R','black',[
"Examinez le schéma sur la page ci-contre. A un moment donné, la température de l'eau est élevée",
"et les 2 contacts {B:black|(5-6)} et {B:black|(5-9)} du thermostat sont fermés. A ce moment, quelle qu'en soit la raison",
"(inter ouvert, asservissement coupé, etc.) la phase ne passe plus entre {B:black|1} et {B:black|2} et le ventilo s'arrête."],True),
((80,199,678,296),214,19.5,9.3,'R','black',[
"Lorsque la cause de l'arrêt va disparaître, la phase va repasser en {B:black|2} et arriver en {B:black|5} à l'entrée du",
"thermostat {I:black|dont les 2 contacts sont fermés.} A ce moment, {B:blue|R} et {B:green|PV} vont coller mais le contacteur",
"{B:green|PV} ne va recevoir qu'une courte impulsion de quelques millisecondes (bien insuffisante pour",
"démarrer le moteur) avant d'être coupé par {B:blue|R (6-7)} et le moteur va démarrer en grande vitesse avec",
"la surintensité et le choc mécanique que nous avons largement évoqué des {I:black|pages 544 à 572.}"],True),
((80,437,678,495),452,20,9.3,'R','black',[
"Parmi les différents moteurs que nous avons étudié jusqu'à présent et que vous êtes susceptibles de",
"rencontrer sur nos installations, plusieurs peuvent posséder 6 bornes de raccordement comme",
"ci-dessous bien que leur technologie soit très différente."],True)],
650:[
((105,91,313,209),106,19.8,9.3,'R','black',[
"Le fonctionnement obtenu est","identique au schéma précédent,","nous avons simplement rajouté un","relais de démarrage temporisé au","travail {B:black|RD} pour solutionner le","problème posé."],True),
((105,222,313,339),237,19.6,9.3,'R','black',[
"Reprenons notre hypothèse. Alors","que les 2 contacts {B:black|(5-6)} et {B:black|(5-9)} du","thermostat sont fermés, la phase","ne passe plus entre {B:black|1} et {B:black|2}, quelle","qu'en soit la raison, et le ventilo","s'arrête."],True),
((105,352,313,450),367,19.7,9.3,'R','black',[
"Lorsque la cause de l'arrêt va","disparaître, la phase va repasser","en {B:black|2} et arriver en {B:black|5} à l'entrée du","thermostat dont les 2 contacts","{B:black|(5-6)} et {B:black|(5-9)} sont fermés."],True),
((105,461,313,559),476,19.7,9.3,'R','black',[
"A ce moment, le contact temporisé","{B:black|RD} étant ouvert, ni {B:orange|GV2}, ni {B:blue|R}","ni {B:pink|GV1} ne peuvent coller. Seuls","le contacteur {B:green|PV} et le relais","temporisé {B:black|RD} sont alimentés."],True),
((105,572,313,651),587,20,9.3,'B','black',[
"Le moteur démarre donc en","petite vitesse avec le choc","mécanique et l'intensité de","démarrage minimum."],True)],
651:[],
652:[],
653:[
((94,179,683,217),194,20,9.3,'R','black',[
"L'objectif de ce chapitre est de répondre aux lecteurs qui se posent des questions à propos de",
"l'électrovanne que l'on rencontre parfois sur la culasse de certains compresseurs à pistons."],True),
((94,239,517,297),254,20,9.3,'R','black',[
"Par exemple, le compresseur ci-contre possède 3 culasses, chacune",
"étant équipée de 2 cylindres et donc de 2 pistons. Une électrovanne de",
"réduction de puissance est installée sur la culasse de gauche."],True),
((94,319,517,397),334,20,9.3,'R','black',[
"L'objectif de cette électrovanne est d'éliminer la culasse correspondante,",
"(donc 33% de la puissance frigorifique) lorsque la demande de froid",
"diminue, afin de limiter les courts cycles en régulation dont nous avons",
"vu les dangers {I:black|page 353.}"],True),
((96,761,680,801),777,20,9.3,'R','black',[
"La {B:red|HP} est donc dirigée vers le collecteur de refoulement et sa forte pression écrase le clapet de",
"retenue {B:black|(repère 9)} qui libère donc complètement le passage des gaz refoulés."],True),
((96,817,680,857),833,20,9.3,'I','black',[
"La culasse est donc “ en charge ”, c'est à dire que les 2 cylindres qui la constitue aspirent et",
"refoulent tout à fait normalement. La puissance du compresseur est alors maximum."],True)],
654:[
((84,109,359,148),125,20,9.3,'R','black',["A présent, regardons ce qui se passe lorsque","l'électrovanne est alimentée."],True),
((84,162,359,261),177,20,9.3,'R','black',[
"Les gaz {B:red|HP} qui passaient par l'orifice","calibré {B:black|(7)} de faible diamètre se font aussitôt",
"évacuer vers le collecteur {B:blue|BP} par de l'orifice","de fuite {B:black|(6)} dont le diamètre est beaucoup","plus important."],True),
((84,283,359,383),298,20,9.3,'R','black',[
"La {B:red|HP} qui régnait derrière le piston {B:black|(8)} est","donc remplacée par de la {B:blue|BP}. La chute de",
"pression qui en résulte ne poussant plus le","piston {B:black|(8)} vers la droite, celui-ci est ramené","sur la gauche par son ressort de rappel."],True),
((82,677,672,716),692,20,9.3,'I','black',[
"En résumé, en alimentant l'électrovanne, on élimine la culasse ce qui réduit la puissance","frigorifique du compresseur de 33%."],True)],
655:[
((89,114,427,174),129,20,9.3,'R','black',[
"Les 2 compresseurs, soit 6 culasses, fournissent une puis-","sance frigorifique de 100%. {B:black|Chaque culasse}",
"{B:black|fournit donc une puissance d'environ 100 / 6 = 16,7%}"],True),
((89,193,427,250),208,20,9.3,'R','black',[
"L'ajout sur l'une des culasses de chaque compresseur","d'un dispositif de réduction de puissance permet","d'obtenir 5 étages de puissance sur cette centrale :"],True),
((125,263,679,320),277,20,9.3,'R','black',[
"1° étage : On démarre le compresseur {B:black|C1} avec la culasse {B:black|1} déchargée. Le compresseur {B:black|C2}",
"reste à l'arrêt. Seules les culasses {B:black|2} et {B:black|3} sont en service en fournissant une puissance",
"d'environ 16,7 x 2 = {B:red|33% de la puissance totale} de la centrale."],True),
((125,326,679,367),342,20,9.3,'R','black',[
"2° étage : On charge la culasse {B:black|1}. Le compresseur {B:black|C1} tourne donc à pleine puissance. Le","compresseur {B:black|C2} reste à l'arrêt. La centrale fournit donc {B:red|50% de sa puissance totale.}"],True),
((125,371,679,449),386,20,9.3,'R','black',[
"3° étage : On enclenche le compresseur {B:black|C2} avec la culasse {B:black|4} déchargée et on décharge","simultanément la culasse {B:black|1} du compresseur {B:black|C1}. Les 2 compresseurs sont donc en réduction",
"de puissance en ne tournant chacun que sur 2 culasses. La centrale tourne alors sur","4 culasses en fournissant 16,7 x 4 = {B:red|67% de sa puissance totale.}"],True),
((125,456,679,514),470,20,9.3,'R','black',[
"4° étage : On charge à nouveau la culasse {B:black|1} (mais ce pourrait être la 4). Le compresseur {B:black|C1}","tourne donc à pleine puissance mais {B:black|C2} reste avec sa culasse {B:black|4} déchargée. La centrale","tourne alors sur 5 culasses en fournissant 16,7 x 5 = {B:red|83% de sa puissance totale.}"],True),
((125,524,679,563),539,20,9.3,'R','black',[
"5° étage : On charge à nouveau la culasse {B:black|4}. Les compresseur {B:black|C1} et {B:black|C2} tourne donc à","pleine puissance et la centrale fournit alors {B:red|100% de sa puissance totale.}"],True)],
656:[
((73,59,423,116),74,20,9.3,'R','black',[
"Nous avons représenté ci contre un piston et ses divers","segments {B:black|(repère 1)} dans son cylindre avec son clapet","d'aspiration annulaire {B:black|(repère 2)}."],True),
((73,130,423,208),145,20,9.3,'R','black',[
"Un plateau annulaire {B:black|(repère 3)} pouvant coulisser autour","de la chemise du piston supporte plus d'une dizaine","de tiges poussoir (chacune avec un ressort de rappel)","placées tout autour de la chemise."],True),
((73,220,423,315),235,20,9.3,'R','black',[
"Un système de balancier {B:black|(repère 4)} est placé sous le","plateau annulaire. Ci-contre, la main monte le balancier","en écrasant le ressort de rappel {B:black|(repère 5)}. {B:black|Le clapet}",
"{B:black|d'aspiration repose alors sur son siège et il peut}","{B:black|fonctionner tout à fait normalement.}"],True),
((73,329,423,386),344,20,9.3,'R','black',[
"A ce moment, si on cesse de maintenir le balancier, le","ressort de rappel {B:black|(repère 5)} se débande ce qui provoque","la montée du plateau annulaire."],True),
((73,399,423,457),414,20,9.3,'R','black',[
"En montant, le plateau annulaire pousse vers le haut","toutes les tiges poussoir {B:black|(repère 6)}, ce qui provoque la","levée du clapet d'aspiration."],True),
((73,478,423,536),493,20,9.3,'R','black',[
"Le clapet d'aspiration ne reposant plus sur son siège, tout","se passe comme si on l'avait retiré et le piston correspon-","dant n'aspirant plus rien, le cylindre est éliminé."],True)]
}
# Only outer strips away from the printed page area, including adjacent-page marks.
margins={
649:[(0,0,45,1125),(732,0,750,1125)],
650:[(0,0,33,1125),(708,0,750,1125),(70,0,750,22),(0,1110,750,1125)],
651:[(718,0,750,1125),(0,0,750,40),(0,0,30,1125)],
652:[(685,0,750,1125),(70,0,750,28)],
653:[(0,0,55,1125),(740,0,750,1125)],
654:[(690,0,750,1125),(85,0,750,22)],
655:[(0,0,55,1125),(733,0,750,1125)],
656:[(687,0,750,1125),(80,0,750,28)]}
# Upside-down answers: OCR only. Keep the original reading orientation and pixels.
hidden={
651:[
((80,480,673,541),[
"Le potentiel des points 1 à 7 est la Phase. Celui des points 8 à 10 et 12 à 13 est le Neutre. Le poten-",
"tien ‘Rien’ qui était précédemment en 9 est maintenant en 11 (PV 10-11 et R 11-12 sont ouverts)."]),
((80,763,673,795),["Le potentiel de tous les points est la Phase sauf celui des points 7 et 8 qui est le Neutre."]),
((76,1026,673,1076),["V s'arrête et on repasse en PV 3 secondes plus tard. La Phase est alors partout sauf sur 8, 12 et",
"13 qui sont au Neutre et 11 qui passe à ‘Rien’."])],
652:[((75,690,649,963),[
"1 : Faux. La plus faible est utilisée en régime hiver afin de ne pas souffler de l'air trop frais",
"sur les occupants des locaux climatisés. - 2 : Vrai. C'est la meilleure sécurité pour éviter des",
"accidents très graves. - 3 : Faux. La vitesse est 10 fois plus importante que celle annoncée",
"mais cela représente effectivement plus de 6 fois le tour de la Terre par seconde. - 4 : Vrai.",
"Cela complique assez peu l'automatisme et c'est d'autant plus indispensable que la puissance",
"du moteur est importante. - 5 : Vrai. Et attention à ne pas le confondre avec d'autres types",
"de moteurs possédant également 6 bornes. - 6 : Faux. Ce dispositif est utilisé pour passer de",
"GV à PV et non l'inverse. - 7 : Vrai. Il suffit de regarder le schéma de puissance (c'est du",
"reste un bon moyen de s'en rappeler). - 8 : Vrai. Et généralement la plus faible résistance",
"trouvée est sensiblement égale à 4 fois la plus forte. - 9 : Faux. C'est l'inverse. Il y en a 4 en",
"PV et seulement 2 en GV, ce qui réduit la tension aux bornes en PV et donc le couple moteur",
"et la vitesse. - 10 : Faux. Ce serait une faute professionnelle très grave de les raccorder en",
"parallèle. Les 2 relais thermiques doivent impérativement être raccordés en série. - 11 : Vrai.",
"L'affirmation est parfaitement exacte."])]}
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
 if k==651:
  for r in [(85,144,674,258),(225,1080,524,1111)]:p.add_redact_annot(rect(r),fill=False,cross_out=False)
 p.apply_redactions(images=0,graphics=0,text=0)
 for s in fonts:p.insert_font(fontname='K'+s,fontfile=fonts[s])
 for r,baseline,step,size,style,col,lines,just in gg:
  for i,line in enumerate(lines):draw(p,line,(r[0]+2)/1.7,(baseline+i*step)/1.7,(r[2]-r[0]-5)/1.7,size,style,col,just and i<len(lines)-1)
 for r,lines in hidden.get(k,[]):
  step=(r[3]-r[1]-3)/len(lines)
  for i,line in enumerate(lines):
   size=min(8.5,(r[2]-r[0]-8)/1.7/f['I'].text_length(line,fontsize=1))
   p.insert_text(((r[2]-3)/1.7,(r[3]-9-i*step)/1.7),line,fontsize=size,fontname='KI',rotate=180,render_mode=3)
 if k==651:
  for i,t in enumerate(['P','P','P','P','P','N','N','N','R','N','N','N','N']):
   x=110+45*i; y=174+2*i
   p.insert_text((x/1.7,y/1.7),str(i+1),fontname='KR',fontsize=8,render_mode=3)
   p.insert_text((x/1.7,(y+44)/1.7),t,fontname='KR',fontsize=9,render_mode=3)
  p.insert_text((226/1.7,1099/1.7),'LES MOTEURS TRIPHASÉS A 2 VITESSES',fontname='KR',fontsize=9,render_mode=3)
d.saveIncr();d.close()
P('out/zones_V42.json').write_text(json.dumps({k:[g[0] for g in gg]+margins[k] for k,gg in groups.items()},indent=2))
