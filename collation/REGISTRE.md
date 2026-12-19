# Registre de collation (page PDF = numéro en marge)

Méthode : lecture aveugle de l'image (`pNNN.txt`), puis `python3 scripts/collation.py`. Notation : `_` indice, `^` exposant.
La comparaison couvre mots, nombres, signes, indices, exposants et ponctuation ; elle ne couvre ni l'italique, ni les chiffres des figures, ni la place des appels de note.

| PDF | Livre | Éléments | Fautes de l'EPUB | Leçons fautives du livre | État |
|---|---|---|---|---|---|
| 96 | 76 | 410 | 0 | - | vérifiée |
| 106 | 86 | 385 | 0 | Om' = z'_3 (déjà signalée) | vérifiée |
| 142 | 122 | 383 | 0 | - | vérifiée |
| 143 | 123 | 199 | 0 | ζ sans indice 1 (déjà signalée) | vérifiée |
| 183 | 163 | 345 | 0 | signe − devant A_3 (déjà signalé) | vérifiée |
| 185 | 165 | 172 | 0 | - | vérifiée |

Les 7 écarts relevés par le script sont de structure : place des figures 25, 42 et 62, point final d'un titre, note de la p. 123 continuée p. 124.
Note continuée p. 124 (PDF 144) : lue aussi sur l'image, conforme ; ζ_3 répété est dans le livre (déjà signalé).
Essai du comparateur : 200 fautes semées une à une dans les transcriptions, 200 détectées.

## Second lot : 12 pages tirées au sort (graine 1928, poids = nombres + 8 × notes)
PDF 71, 74, 77, 99, 108, 150, 156, 172, 176, 179, 187, 188 : 4 510 éléments, notes comprises, **0 faute de l'EPUB**.
Écarts de structure seulement (figures déplacées, mots coupés au changement de page, note 14 de la p. 156 continuée p. 157 et non lue au-delà).
P. 168 : début des conclusions, placé dans un autre fichier, vérifié à part : conforme. Notes de la p. 151 continuées p. 152 : conformes.

## Bilan
18 pages, environ 6 400 éléments, 0 faute. Pour les 12 pages au sort, la borne supérieure à 95 % est d'environ une page fautive sur quatre (règle de trois).
