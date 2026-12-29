import fitz, shutil, re, json, pathlib
P=pathlib.Path
src=P('input/KOTZA_6_001-689_V40.pdf');dst=P('out/KOTZA_6_001-689_V41.pdf')
shutil.copyfile(src,dst);d=fitz.open(dst)
base='/usr/share/fonts/truetype/liberation/'
fonts={k:base+'LiberationSerif-'+v+'.ttf' for k,v in {'R':'Regular','B':'Bold','I':'Italic','BI':'BoldItalic'}.items()}
fonts['S']=base+'LiberationSans-Bold.ttf'
f={k:fitz.Font(fontfile=v) for k,v in fonts.items()}
colors={'black':(.06,.06,.06),'red':(.64,.07,.10),'green':(.02,.39,.19),'blue':(.10,.24,.47),'pink':(.65,.06,.34),'orange':(.72,.37,.09)}
groups={
645:[
((66,112,676,140),127,20,9.3,'R','black',["Pour remédier au problème il faut remplacer le relais instantané précédent par un relais temporisé"],False),
((66,134,398,151),147,20,9.3,'R','black',["{I:black|au repos} (souvent appelé relais anti-vrille)."],False),
((65,171,398,269),187,19.5,9.3,'R','black',[
"A ce moment, quand le 2e étage du thermostat va se","fermer il va coller le relais temporisé {B:blue|R} dont le","contact {B:blue|R} ({B:blue|6-7}) va immédiatement s'ouvrir pour","couper {B:green|PV} ce qui autorisera comme précédemment","{B:red|GV} à s'enclencher par {B:green|PV (8-9)}."],True),
((65,290,398,370),306,19.5,9.3,'R','black',[
"Plus tard, quand le 2e étage va ouvrir son contact","({B:black|5-8}), il va instantanément couper {B:red|GV} ainsi que le","relais {B:blue|R} temporisé au repos dont le contact ({B:blue|6-7}) va","encore rester ouvert par exemple 3 secondes."],True),
((63,389,676,430),405,20,9.3,'R','black',[
"Le moteur du ventilo n'étant plus du tout alimenté, sa vitesse va diminuer d'autant plus rapidement","que le couple résistant du ventilateur est important."],True),
((62,450,676,513),466,20,9.3,'R','black',[
"Après 3 secondes (par exemple) sans être alimenté, le moteur s'est ralenti à une vitesse légèrement","inférieure à 960 tr/mn. A ce moment, le contact {B:blue|R} ({B:blue|6-7}) va se refermer et le passage en {B:green|PV}","(à 960 tr/mn) s'effectuera alors avec un minimum de contraintes tant mécaniques qu'électriques."],True),
((61,595,392,655),611,20,9.3,'R','black',[
"Un autre type de moteur à 2 vitesses, appelé moteur","Dahlander, est très répandu de nos jours. Le bornier","d'un tel moteur est représenté ci-contre."],True),
((60,674,392,755),690,20,9.3,'R','black',[
"Il s'agit d'un moteur mono-tension à 6 bornes qu'il","ne faut surtout pas confondre avec le moteur à 2","vitesse que nous venons de voir ou avec un moteur","part-winding."],True),
((59,775,392,855),791,20,9.3,'R','black',[
"En grande vitesse, d'après le schéma, on amène les 3","phases d'alimentation sur les 3 bornes {B:black|2U, 2V} et","{B:black|2W}, les 3 autres bornes ({B:black|1U, 1V} et {B:black|1W}) devant être","reliées entre-elles par un jeu de barrettes."],True),
((58,875,677,915),891,20,9.3,'R','black',[
"En petite vitesse, les 3 phases alimentent les bornes {B:black|1U, 1V} et {B:black|1W} tandis que les 3 autres bornes","({B:black|2U, 2V} et {B:black|2W}) doivent être laissées “ à l'air libre ”, sans aucune alimentation."],True),
((58,1008,677,1030),1024,20,9.3,'B','black',["Essayez de trouver le schéma du circuit de puissance du moteur Dahlander ci-dessus."],False)],
646:[
((81,118,698,141),134,20,9.3,'R','black',["Le schéma de puissance du moteur Dahlander est représenté ci-dessous."],False),
((83,321,380,381),337,20,9.3,'R','black',[
"{B:green|En petite vitesse}, seul le contacteur {B:green|PV} est","collé et il amène les 3 phases {B:black|L1, L2} et {B:black|L3}","respectivement sur {B:black|1U, 1V} et {B:black|1W}."],True),
((83,401,380,441),417,20,9.3,'BI','black',["Les 2 contacteurs {BI:pink|GV1} et {BI:red|GV2} doivent être","impérativement décollés."],True),
((83,461,380,561),477,20,9.3,'R','black',[
"Notez le verrouillage mécanique entre {B:green|PV} et","{B:red|GV2} pour éviter tout risque de court-circuit","franc entre les 3 phases. {I:black|En effet, si} {BI:green|PV} {I:black|et} {BI:red|GV2}","{I:black|venaient à être collés en même temps, tout}","{I:black|exploserait !}"],True),
((84,579,698,641),595,20,9.3,'R','black',[
"En grande vitesse, {B:pink|GV1} est collé et amène les 3 phases {B:black|L1, L2} et {B:black|L3} respectivement sur {B:black|2U, 2V}","et {B:black|2W} ({B:pink|attention à l'ordre des phases}). {B:red|GV2} est également collé afin d'assurer la liaison entre","{B:black|1U, 1V} et {B:black|1W} (bien sûr, {B:green|PV} doit rester décollé)."],True),
((86,749,697,790),764,20,9.3,'R','black',[
"Vous “ sonnez ” les 6 bornes du moteur Dahlander ci-dessous à l'aide d'un ohmmètre et vous","trouvez les résultats consignés dans le tableau :"],True),
((88,1002,695,1027),1018,20,9.3,'B','black',["Pourriez-vous retrouver le câblage interne des enroulements de ce moteur ?"],False)],
647:[
((401,83,650,182),99,20,9.3,'R','black',[
"En observant le tableau des relevés, on","constate que la résistance la plus faible","est de 36 Ω et qu'ensuite les valeurs vont","de 36 en 36 jusqu'à 144 Ω qui est la","résistance la plus élevée."],True),
((56,277,430,317),293,20,9.3,'R','black',[
"On trouve en effet 3 fois 36 Ω, 3 fois 72 Ω (72 = 2 x 36), 6 fois","108 Ω (108 = 3 x 36) et 3 fois 144 Ω (144 = 4 x 36)."],True),
((56,337,430,357),353,20,9.3,'R','black',["On trouve donc rapidement le schéma complet ci-contre."],False),
((417,376,650,455),392,20,9.3,'R','black',[
"On peut alors, en suivant le schéma","de câblage (en {B:green|PV} ou en {B:red|GV}) gravé","sur le bornier, facilement reconstituer","le schéma interne complet."],True),
((417,472,650,550),488,20,9.3,'R','black',[
"Vous pouvez constater qu'en {B:green|PV} il y","a 4 enroulements placés en série entre","2 phases tandis qu'en {B:red|GV} il n'y en a","que 2."],True),
((417,569,650,605),584,20,9.3,'R','black',[
"La tension d'alimentation étant bien","sûr identique quelle que soit la"],'all'),
((56,607,651,629),623,20,9.3,'R','black',[
"vitesse, la tension aux bornes de chacun des enroulements est donc plus faible en {B:green|PV} qu'en {B:red|GV}."],False),
((55,640,650,700),656,20,9.3,'R','black',[
"Or, nous avons vu à maintes reprises que couple d'un moteur dépend du carré de sa tension d'alimen-","tation. Le couple fourni par chaque enroulement étant ici plus faible en {B:green|PV} qu'en {B:red|GV} pour entraîner","la même machine, on comprend facilement pourquoi il y a 2 vitesses différentes selon le couplage."],True),
((135,715,650,824),732,21.5,9.8,'BI','red',[
"Ne confondez pas un moteur à 2 vitesses (à 2 enroulements séparés)","avec un moteur Dahlander ou avec un moteur européen classique ou","avec un moteur part winding mono-tension, puisque tous ces moteurs","sont équipés d'un bornier à 6 bornes. Alors, lisez les schémas et","consultez les plaques signalétiques !"],True),
((55,896,652,958),912,20,9.3,'R','black',[
"Recherchez le schéma du circuit de commande d'un moteur Dahlander sachant qu'il entraîne","le ventilateur d'une tour de refroidissement et que le passage des vitesses est assuré par un","thermostat à 2 étages."],True),
((55,975,652,997),991,20,9.3,'B','black',["Si vous êtes en forme, prévoyez un relais temporisé “ anti-vrille ”."],False)],
648:[
((85,115,354,155),130,20,9.3,'R','black',["Le schéma de principe du circuit de","commande est représenté ci-contre."],True),
((85,168,354,226),184,20,9.3,'R','black',["Si la commande, les asservissements et","les sécurités diverses autorisent le moteur","à démarrer, la phase arrive en {B:black|2}."],True),
((85,247,354,325),263,20,9.3,'R','black',[
"Si l'ipsotherme du moteur ({B:black|2-3}) et ses","relais thermiques sont fermés ({B:black|3-4} puis","{B:black|4-5}), la phase arrive en {B:black|5}, sur le commun","des contacts du thermostat à 2 étages."],True),
((87,338,354,435),354,20,9.3,'R','black',[
"Admettons que le compresseur soit à","l'arrêt et que la température de l'eau soit","faible. Les 2 étages du thermostat ({B:black|5-6} et","{B:black|5-9}) sont donc ouverts et les 4 bobines","{B:green|PV}, {B:orange|GV2}, {B:blue|R} et {B:pink|GV1} ne sont pas collées."],True),
((87,458,354,516),474,20,9.3,'R','black',[
"Par la suite, quand le compresseur va","démarrer, la température de l'eau va","augmenter."],True),
((88,536,354,614),552,20,9.3,'R','black',[
"Le contact ({B:black|5-6}) du 1er étage va donc se","fermer ce qui va provoquer le démarrage","du moteur en {B:green|PV} au travers du contact","temporisé {B:blue|R} ({B:blue|6-7}) qui est fermé puisque"],'all'),
((88,615,706,637),631,20,9.3,'R','black',[
"le 2e étage du thermostat étant toujours ouvert, le relais temporisé {B:blue|R} n'est pas collé."],False),
((89,646,706,687),662,20,9.3,'R','black',[
"L'afflux d'eau chaude à la tour étant important, si la température de l'eau augmente encore, le","contact ({B:black|5-9}) du second étage va à son tour se fermer (bien sûr le contact du 1er étage reste fermé)."],True),
((89,706,706,747),722,20,9.3,'R','black',[
"Le contact {B:green|PV (9-10)} étant ouvert, {B:orange|GV2} ne peut pas coller et son contact {B:orange|GV2 (9-12)} interdit à","{B:pink|GV1} de s'enclencher : seul le relais {B:blue|R} peut coller."],True),
((89,766,706,788),782,20,9.3,'R','black',[
"Le relais {B:blue|R} ouvre alors son contact ({B:blue|6-7}) qui coupe {B:green|PV} et il ferme son contact {B:blue|R (10-11)}."],False),
((89,804,706,845),820,20,9.3,'R','black',[
"Dès que le contact {B:green|PV (9-10)} se referme, le contacteur {B:orange|GV2} s'enclenche et son contact {B:orange|9-12}","enclenche à son tour la bobine {B:pink|GV1} : le moteur passe alors en Grande Vitesse."],True),
((89,855,706,898),871,20,9.3,'R','black',[
"Par la suite, si la température de l'eau diminue, le second étage du thermostat ouvre son contact","({B:black|5-9}) ce qui coupe instantanément {B:orange|GV2}, {B:blue|R} et {B:pink|GV1}."],True),
((90,914,706,956),930,20,9.3,'R','black',[
"Mais, attendu que le contact {B:blue|R (6-7)} est temporisé au repos, il ne peut se refermer qu'après","3 secondes (dans l'exemple)."],True),
((90,969,706,1035),990,20,9.3,'R','black',[
"Pendant ce temps, le moteur du ventilateur n'étant plus alimenté, sa vitesse diminue et à la fin de","la temporisation, lorsque le contact {B:blue|R (6-7)} se referme, le passage en {B:green|PV} s'effectue “ en douceur ”","avec un minimum de contraintes mécaniques et électriques."],True)]
}
# Preserve all diagrams and tables in pixels. Replace only erroneous hidden OCR.
diagrams={
645:[((402,143,674,382),[(466,177,'5'),(553,177,'5'),(416,196,'Régul'),(472,207,'étage 1'),(566,207,'étage 2'),(465,253,'6'),(560,238,'8'),(560,260,'8'),(436,288,'R'),(437,306,'3″'),(527,291,'PV'),(468,319,'7'),(560,319,'9'),(640,319,'8'),(454,342,'PV'),(550,343,'GV'),(634,343,'R'),(464,365,'10'),(559,365,'10'),(638,365,'10')]),((395,603,672,839),[(415,668,'1U'),(455,668,'1V'),(495,668,'1W'),(415,693,'2U'),(455,693,'2V'),(495,693,'2W'),(417,757,'L1'),(455,757,'L2'),(494,757,'L3'),(435,783,'3 x 380 V'),(444,817,'GV'),(588,635,'PV'),(574,661,'3 x 380 V'),(553,696,'L1'),(593,696,'L2'),(631,696,'L3'),(552,758,'1U'),(593,758,'1V'),(633,758,'1W'),(552,784,'2U'),(593,784,'2V'),(633,784,'2W')])],
646:[((108,150,360,315),[(123,214,'1U'),(163,214,'1V'),(202,214,'1W'),(123,234,'2U'),(163,234,'2V'),(202,234,'2W'),(152,303,'GV'),(244,214,'1U'),(284,214,'1V'),(323,214,'1W'),(244,235,'2U'),(284,235,'2V'),(323,235,'2W'),(279,303,'PV')]),((384,155,667,576),[(390,175,'L3'),(390,196,'L2'),(390,215,'L1'),(396,257,'PV'),(533,258,'GV1'),(405,315,'F1'),(553,317,'F2'),(583,371,'2U'),(604,368,'2V'),(633,382,'2W'),(593,409,'M'),(584,432,'3~'),(580,460,'1U'),(604,465,'1V'),(631,454,'1W'),(532,528,'GV2')]),((111,807,281,979),[(123,879,'1U'),(185,879,'1V'),(245,879,'1W'),(123,918,'2U'),(185,918,'2V'),(244,918,'2W')])],
647:[((433,190,647,361),[(452,213,'1U'),(512,213,'1V'),(568,213,'1W'),(482,251,'36 Ω'),(542,251,'36 Ω'),(600,251,'36 Ω'),(446,286,'2W'),(510,286,'2V'),(568,286,'2U'),(482,324,'36 Ω'),(542,324,'36 Ω'),(600,324,'36 Ω')]),((56,382,413,600),[(68,441,'1U'),(126,441,'1V'),(181,441,'1W'),(63,514,'2W'),(126,514,'2V'),(186,514,'2U'),(137,589,'PV'),(234,414,'1U'),(294,414,'1V'),(351,414,'1W'),(229,488,'2W'),(293,488,'2V'),(351,488,'2U'),(322,588,'GV')])],
648:[((357,121,705,605),[(433,147,'1'),(452,155,'Commande'),(452,173,'Asservissements'),(452,191,'Sécurités'),(383,208,'Ipso'),(435,211,'2'),(434,252,'3'),(374,275,'F1'),(434,295,'4'),(374,315,'F2'),(434,334,'5'),(524,334,'5'),(379,349,'Régul'),(442,361,'étage 1'),(538,361,'étage 2'),(435,395,'6'),(533,396,'9'),(533,416,'9'),(435,448,'6'),(407,478,'R'),(403,496,'3″'),(494,446,'PV'),(531,477,'10'),(497,508,'R'),(435,510,'7'),(435,540,'7'),(532,540,'11'),(617,476,'GV2'),(672,448,'9'),(674,508,'12'),(610,540,'9'),(673,541,'12'),(423,562,'PV'),(515,562,'GV2'),(605,562,'R'),(655,562,'GV1'),(435,586,'8'),(532,586,'8'),(612,586,'8'),(674,586,'8')])]
}
# Both printed resistance tables contain the same lower triangle, checked cell by cell.
headers=['1U','1V','1W','2U','2V','2W']
values=[['-'],['144 Ω','-'],['144 Ω','144 Ω','-'],['108 Ω','108 Ω','36 Ω','-'],['108 Ω','36 Ω','108 Ω','72 Ω','-'],['36 Ω','108 Ω','108 Ω','72 Ω','72 Ω','-']]
tables={646:((324,811,670,989),[388,438,486,536,585,633], [827,853,878,902,925,950,976],335),647:((58,79,395,258),[112,160,209,257,305,353],[95,122,147,172,198,223,248],72)}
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
 for r,_ in diagrams[k]:p.add_redact_annot(rect(r),fill=False,cross_out=False)
 if k in tables:p.add_redact_annot(rect(tables[k][0]),fill=False,cross_out=False)
 p.apply_redactions(images=0,graphics=0,text=0)
 for s in fonts:p.insert_font(fontname='K'+s,fontfile=fonts[s])
 for r,baseline,step,size,style,col,lines,just in gg:
  for i,line in enumerate(lines):draw(p,line,(r[0]+2)/1.7,(baseline+i*step)/1.7,(r[2]-r[0]-5)/1.7,size,style,col,just=='all' or (just and i<len(lines)-1))
 for _,labels in diagrams[k]:
  for x,y,t in labels:p.insert_text((x/1.7,y/1.7),t,fontsize=8,fontname='KS',render_mode=3)
 if k in tables:
  _,xs,ys,xrow=tables[k]
  for x,t in zip(xs,headers):p.insert_text((x/1.7,ys[0]/1.7),t,fontsize=8,fontname='KR',render_mode=3)
  for i,row in enumerate(values):
   p.insert_text((xrow/1.7,ys[i+1]/1.7),headers[i],fontsize=8,fontname='KR',render_mode=3)
   for x,t in zip(xs,row):p.insert_text((x/1.7,ys[i+1]/1.7),t,fontsize=8,fontname='KR',render_mode=3)
d.saveIncr();d.close()
P('out/zones_V41.json').write_text(json.dumps({k:[g[0] for g in gg] for k,gg in groups.items()},indent=2))
