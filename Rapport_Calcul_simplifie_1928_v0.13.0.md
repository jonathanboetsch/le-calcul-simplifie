# Le Calcul simplifié (1928) — v0.13.0

19 décembre 2026. Base : v0.12.0. Lot consacré à l'appareil critique.

## Ajouts (tous signés « éditeur numérique »)

- **Préface**, avant l'avertissement : l'auteur, le livre, parcours de lecture.
- **Postface « 1928, à la veille de l'ordinateur »**, environ 1 750 mots, 18 sources numérotées.
- **Abaques recalculés** : fig. 35, 37 et 48 redessinées à partir des équations, une figure nouvelle (multiplication par points alignés), exemples résolus, mesure de l'exactitude des tracés de 1928.
- **Glossaire** : 37 entrées, avec lien vers la page du livre.
- Liens sous les fig. 35, 37 et 48 ; complément à la fiche Babbage.

## Mesure des tracés de 1928

| Figure | Équation | Points | Écart médian | 95 % sous |
|---|---|---:|---:|---:|
| 35 | N = 1000 erf(0,4769 ρ) | 36 | 3,3 pour 1000 | 6,1 pour 1000 |
| 37 | log z1 + log z2 = log z3 | 126 | 0,41 % | 1,01 % |
| 48 | z³ + n z² + p z + q = 0 | 366 | 0,10 % de la largeur | 0,30 % |

Ces écarts incluent dessin, impression, papier et numérisation. Recalage par homographie : sur les lignes de la grille (35, 37) et sur les courbes elles-mêmes (48). Pour la fig. 48, l'échelle p imprimée paraît décalée d'environ 1 % ; cause inconnue. Les zones où les traits se touchent sont exclues.

## Corrections

- P. 30 : « mutiaxial » était une faute de transcription ; le livre porte « muliaxial ».

## Sources et limites

- La plupart des sources modernes ont été consultées par extraits ou résumés, et non en entier. Les sources disent 25 ou 26 mars pour la naissance de d'Ocagne : la préface indique seulement le mois.
- La proximité entre « chiffres / cotes » et « numérique / analogique », ainsi que les remarques sur les silences du livre, sont des interprétations de l'éditeur.
- Les citations de d'Ocagne ont été vérifiées dans le texte.

## Contrôles

- EPUBCheck 5.4.0 : 0 erreur, 0 avertissement ; aucun lien interne cassé ; 330 notes réciproques ; 74 figures (69 du livre, 5 nouvelles).
- Texte du livre inchangé, hors la correction de la p. 30.
- Rendu à 320 et 390 px sans débordement ; nouvelles pages relues à l'écran. KOReader non testé.
- Figures nouvelles en PNG dans l'EPUB, pour la compatibilité des liseuses ; versions vectorielles SVG dans `sources/abaques/`.
