import fitz, hashlib, pathlib, json, shutil,numpy as np
from pathlib import Path
src=Path('out/KOTZA_6_001-689_V42.pdf');dst=Path('out/KOTZA_6_001-689_V43.pdf')
a=fitz.open(src);b=fitz.open(dst);ks=list(range(657,669))
assert len(a)==len(b)==690
assert a.get_toc(simple=False)==b.get_toc(simple=False)
assert a.get_page_labels()==b.get_page_labels()
links=0
for k in range(len(a)):
 pa,pb=a[k],b[k];assert pa.rect==pb.rect
 assert pa.get_links()==pb.get_links(),k
 links+=len(pb.get_links())
 if k not in ks:assert pa.get_text()==pb.get_text(),k
assert links==709
rects=json.loads(Path('out/zones_V43.json').read_text()); metrics={}
protected={657:[(351,72,664,462),(72,534,383,920)],658:[(378,60,681,1053)],659:[(425,257,668,407),(77,450,282,650),(269,709,670,911)],660:[(93,44,713,1063)],661:[(91,350,679,669)],662:[(77,132,400,430),(366,455,662,871)],663:[(64,100,325,332),(333,404,660,687),(426,801,657,1054)],664:[(108,102,353,358),(110,416,702,764)],665:[(370,506,663,881)],666:[(258,83,688,435),(608,538,689,766),(496,797,688,1027)],667:[(485,357,680,591)],668:[(83,145,300,384),(559,472,684,915)]}
for k in ks:
 pa,pb=a[k],b[k]
 def raster(p):
  q=p.get_pixmap(matrix=fitz.Matrix(1.7,1.7),alpha=False)
  return np.frombuffer(q.samples,np.uint8).reshape(q.height,q.width,3)
 aa,bb=raster(pa),raster(pb);diff=np.any(aa!=bb,axis=2);outside=diff.copy()
 for x,y,X,Y in rects[str(k)]:outside[max(0,y-2):Y+3,max(0,x-2):X+3]=False
 assert not outside.any(),(k,outside.sum())
 for x,y,X,Y in protected[k]:assert not diff[y:Y,x:X].any(),k
 assert pb.get_text().strip()
 metrics[k]={'pixels_modifies':int(diff.sum()),'pixels_modifies_hors_zones':int(outside.sum())}
# Numerical checks of manually transcribed technical values.
for k,vs in {658:['75%'],660:['66%','24 fois','25%, 50%, 75%','11 : Vrai'],662:['6 bar','5 bar','8 bar','Fh','Fo'],663:['8 - 5 = 3 bar','2,5 bar','6,5 bar'],665:['45, 60, 90 ou 120 secondes','110 V','220 V','L-S'],667:['4 et 6 mn','L-M']}.items():
 for v in vs:assert v in b[k].get_text(),(k,v)
def sha(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
h=hashlib.sha256();part=Path('out/KOTZA6_V43_PARTIE_13.bin')
with dst.open('rb') as f:
 left=src.stat().st_size
 while left:
  data=f.read(min(left,8*1024*1024));h.update(data);left-=len(data)
 assert h.hexdigest()==sha(src)
 with part.open('wb') as o:shutil.copyfileobj(f,o)
parts=sorted(Path('input').glob('KOTZA6_V*_PARTIE_*.bin'))+[Path('out/KOTZA6_V41_PARTIE_11.bin'),Path('out/KOTZA6_V42_PARTIE_12.bin'),part]
manifest={'pdf':dst.name,'size':dst.stat().st_size,'sha256':sha(dst),'v42_sha256':sha(src),'v42_size':src.stat().st_size,'parts':[{'name':p.name,'size':p.stat().st_size,'sha256':sha(p)} for p in parts],'pages':len(b),'signets':len(b.get_toc()),'liens':links,'pages_modifiees':ks,'controle':metrics}
Path('out/Manifeste_V43.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
preview=fitz.open();compare=fitz.open()
for k in ks:
 preview.insert_pdf(b,from_page=k,to_page=k,links=False)
 w,h=b[k].rect.width,b[k].rect.height;p=compare.new_page(width=2*w+48,height=h+54)
 p.insert_text((16,21),f'Page {k} - AVANT (V42)',fontsize=12,fontname='hebo')
 p.insert_text((w+32,21),f'Page {k} - APRES (V43)',fontsize=12,fontname='hebo')
 p.show_pdf_page(fitz.Rect(16,30,16+w,30+h),a,k);p.show_pdf_page(fitz.Rect(w+32,30,2*w+32,30+h),b,k)
 p.draw_line((w+24,30),(w+24,h+30),color=(.7,.7,.7),width=.5)
preview.save('out/KOTZA_6_Apercu_V43.pdf',garbage=4,deflate=True);compare.save('out/KOTZA_6_Comparaison_V43.pdf',garbage=4,deflate=True)
print(json.dumps(manifest,indent=2))
