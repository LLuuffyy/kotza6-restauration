# KOTZA 6 — restauration personnelle

Dépôt privé de travail : restauration des scans fournis par Johann, amélioration locale, OCR, contrôles et sauvegardes réversibles. Ne pas publier ni partager les scans.

## État de reprise (29/12/2026, V43)
- PDF de 690 pages (couverture + pages 1–689), 436 signets, 709 liens internes.
- Dernier lot validé : pages imprimées 657–668 (12 pages). Reprendre à la page imprimée **669** après vérification du dernier bilan sur Drive.
- Pages à rescanner : **49, 82, 250, 258, 260**.
- V43 : 563 182 953 octets ; SHA-256 `18f0556d76694488b963c903035d5492b394d5230d6e3ea1fd949a1530e78c6f`.

## Sauvegardes et scans
[Google Drive privé du projet](https://drive.google.com/drive/folders/1iyDNmaO92NL_ISk7vy9zuw4CgfJpR6ZA). Les PDF volumineux, les parties binaires et les anciens scans y restent conservés. Toujours consulter le dernier bilan et le manifeste avant de reprendre : une version supérieure peut avoir été produite depuis cette synchronisation.

## Fichiers du dépôt
- `restore41.py`, `restore42.py`, `restore43.py` : scripts historiques de restauration locale, à ne pas relancer sur une version déjà traitée.
- `validate41.py` à `validate43.py` : vérification des textes hors zones, géométrie, signets, liens, illustrations et sauvegardes.
- `out/` : bilans, manifestes SHA-256, zones retouchées et scripts de réassemblage des trois derniers cycles disponibles dans cet environnement.

## Réassemblage et reprise
1. Télécharger les 13 parties listées dans `out/Manifeste_V43.json` depuis le Drive privé ; les placer à côté du manifeste et de `reconstituer_V43.py` (dans `out/`).
2. Exécuter `python out/reconstituer_V43.py` (Python 3.11+). Le script vérifie la taille et l'empreinte de chaque partie puis du PDF complet. Une V42 exacte peut aussi être passée en argument pour appliquer uniquement la partie 13.
3. Pour poursuivre, installer PyMuPDF et NumPy, et les polices Liberation Serif (les anciens scripts supposent le chemin Linux /usr/share/fonts/truetype/liberation/). Consulter le code et adapter les chemins si nécessaire. Créer une nouvelle version sans écraser les précédentes.
4. Traiter uniquement des zones réellement défectueuses à partir des scans de Johann. Ne jamais inventer un caractère, une unité ou une valeur technique illisible. Préserver la couleur, le gras, l'italique, les schémas, le nombre de pages, les signets, les liens et l'OCR. Comparer avant/après, noter les pages à rescanner et n'enregistrer que les améliorations vérifiées.

Aucune source externe du manuel n'est utilisée. Les PDF et les parties binaires ne sont pas suivis dans Git ; conserver les sauvegardes privées sur Drive et les vérifier par empreinte.
