# Le Calcul simplifié (1928) — v0.12.0

19 décembre 2026. Base : v0.11.3 (ChatGPT). Source : fac-similé BnF, 238 pages. Le texte du livre est désormais complet.

## Ajouts au texte

| Partie | Pages imprimées | Pages PDF |
|---|---|---|
| Note annexe II, machine Scheutz, fig. 67 à 69 | 182–187 | 202–207 |
| Note annexe III, histoire des logarithmes | 187–190 | 207–210 |
| Répertoire bibliographique, 39 entrées | 191–193 | 211–213 |
| Note additionnelle | 194 | 214 |
| Index des noms cités, 508 entrées | 195–201 | 215–221 |
| Table des matières de 1928 | 203–205 | 223–225 |
| Page de titre complète | — | 15 |

Ces pages ont été lues et saisies d'après l'image, et non d'après l'OCR. Non reproduits : faux titre, mentions d'imprimeur et de droits, pages blanches, publicités.

## Liens et outils

- Chiffres gras reliés au répertoire ; chaque entrée indique les pages où elle est citée.
- Index relié aux pages et aux notes. 642 renvois sur 674 mènent bien au nom annoncé. Les 32 autres (31 entrées) sont des erreurs du livre ou des noms non retrouvés : concordance critique ajoutée.
- 6 encarts nouveaux (22 au total), chronologie, 3 sections de parcours thématiques.
- Note éditoriale réorganisée : contenu, pagination, illustrations, leçons conservées, restitutions.

## Illustrations

Nouvelle méthode : recalage de l'ancienne figure sur l'image native, estimation du papier par fermeture morphologique, division, puis niveaux. Pas de seuillage, pas de réseau neuronal.

- Retenues : fig. 2, 4, 9, 34, 46, 54 ; nouvelles : 67, 68, 69.
- Rejetées : fig. 1 (le 6 devenait moins lisible), 3 (aplats noirs creusés), 57 (graduations plus pâles), 23, 39, 41, 44, 48, 59 (gain nul ou douteux).
- Les autres figures sont inchangées. Les attributs width/height, périmés depuis la v0.11.2, ont été remis au bon rapport.
- Fig. 34 : l'extrémité droite reste abîmée dans le livre.

## Contrôles effectués

- EPUBCheck 5.4.0 : 0 erreur, 0 avertissement.
- Liens locaux : aucun cassé. 330 appels et 330 retours réciproques, 69 figures, 22 encarts, 208 repères.
- Non-régression : texte des chapitres V à 182 identique à la v0.11.3. Seules changent la page de titre, la note éditoriale, la navigation et les tables d'outils.
- Rendu Chromium à 320 et 390 px : aucun débordement, aucune image déformée. Nouvelles pages et figures modifiées relues à l'écran.
- Pages 1 à 181 confrontées à l'OCR : aucune suite de 4 mots ou plus absente de l'EPUB. Ce test ne détecte ni les mots isolés, ni les chiffres, ni les italiques.

## Limites

- Pas de test sur KOReader.
- La collation image par image des pages 1 à 181 reste à terminer.
- Le script typographique d'origine n'était pas fourni ; un contrôle plus simple (espaces, apostrophes) le remplace.
- L'identifiant de l'EPUB reste celui de la v0.11.3, car il s'agit de la même édition ; la version figure dans les métadonnées et sur la page de titre.
