#!/usr/bin/env python3
"""Réassemble les 12 parties ou ajoute la partie 12 à une V41 exacte.
Usage : python reconstituer_V42.py [chemin/vers/KOTZA_6_001-689_V41.pdf]
Placer le manifeste et les parties dans le dossier du script.
"""
import hashlib,json,pathlib,shutil,sys
root=pathlib.Path(__file__).resolve().parent;m=json.loads((root/'Manifeste_V42.json').read_text())
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def check(p,size,sha):
 if p.stat().st_size!=size or digest(p)!=sha:raise SystemExit(f'Empreinte ou taille non conforme : {p}')
inputs=[];parts=m['parts']
if len(sys.argv)>1:
 src=pathlib.Path(sys.argv[1]);check(src,m['v41_size'],m['v41_sha256']);inputs.append(src);parts=parts[-1:]
for part in parts:
 p=root/part['name'];check(p,part['size'],part['sha256']);inputs.append(p)
target=root/m['pdf']
if target.exists():
 check(target,m['size'],m['sha256']);print('PDF déjà présent, vérifié :',target);sys.exit()
tmp=target.with_suffix('.tmp')
with tmp.open('xb') as out:
 for p in inputs:
  with p.open('rb') as f:shutil.copyfileobj(f,out)
check(tmp,m['size'],m['sha256']);tmp.rename(target);print('PDF reconstitué et vérifié :',target)
