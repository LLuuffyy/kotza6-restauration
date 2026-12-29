import fitz, hashlib, pathlib, json, shutil,numpy as np
from pathlib import Path
src=Path('input/KOTZA_6_001-689_V40.pdf');dst=Path('out/KOTZA_6_001-689_V41.pdf')
a=fitz.open(src);b=fitz.open(dst);ks=[645,646,647,648]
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
rects=json.loads(Path('out/zones_V41.json').read_text()); metrics={}
protected={645:[(402,143,674,382),(395,603,672,839)],646:[(108,150,360,315),(384,155,667,576),(111,807,281,979),(324,811,670,989)],647:[(58,79,395,258),(433,190,647,361),(56,382,413,600)],648:[(357,121,705,605)]}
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
# exact agreement of both resistance tables; all measured values counted.
for k,box in [(646,(324,811,670,989)),(647,(58,79,395,258))]:
 t=b[k].get_textbox(fitz.Rect(*(v/1.7 for v in box)))
 for val,n in [('36 Ω',3),('72 Ω',3),('108 Ω',6),('144 Ω',3)]:assert t.count(val)==n,(k,val,t.count(val))
def sha(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
h=hashlib.sha256();part=Path('out/KOTZA6_V41_PARTIE_11.bin')
with dst.open('rb') as f:
 left=src.stat().st_size
 while left:
  data=f.read(min(left,8*1024*1024));h.update(data);left-=len(data)
 assert h.hexdigest()==sha(src)
 with part.open('wb') as o:shutil.copyfileobj(f,o)
parts=sorted(Path('input').glob('KOTZA6_V*_PARTIE_*.bin'))+[part]
manifest={'pdf':dst.name,'size':dst.stat().st_size,'sha256':sha(dst),'v40_sha256':sha(src),'v40_size':src.stat().st_size,'parts':[{'name':p.name,'size':p.stat().st_size,'sha256':sha(p)} for p in parts],'pages':len(b),'signets':len(b.get_toc()),'liens':links,'pages_modifiees':ks,'controle':metrics}
Path('out/Manifeste_V41.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
preview=fitz.open();compare=fitz.open()
for k in ks:
 preview.insert_pdf(b,from_page=k,to_page=k,links=False)
 w,h=b[k].rect.width,b[k].rect.height;p=compare.new_page(width=2*w+48,height=h+54)
 p.insert_text((16,21),f'Page {k} - AVANT (V40)',fontsize=12,fontname='hebo')
 p.insert_text((w+32,21),f'Page {k} - APRES (V41)',fontsize=12,fontname='hebo')
 p.show_pdf_page(fitz.Rect(16,30,16+w,30+h),a,k);p.show_pdf_page(fitz.Rect(w+32,30,2*w+32,30+h),b,k)
 p.draw_line((w+24,30),(w+24,h+30),color=(.7,.7,.7),width=.5)
preview.save('out/KOTZA_6_Apercu_V41.pdf',garbage=4,deflate=True);compare.save('out/KOTZA_6_Comparaison_V41.pdf',garbage=4,deflate=True)
print(json.dumps(manifest,indent=2))
