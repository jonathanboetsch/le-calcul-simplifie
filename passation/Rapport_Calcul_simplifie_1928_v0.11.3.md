# Le Calcul simplifié (1928) — v0.11.3

19 décembre 2026. Lot de restauration des photographies et d’expérimentation de super-résolution. Le périmètre du livre est inchangé : préliminaires, corps principal et première note annexe, jusqu’au début de la p. 182 (PDF 202). Le reste du livre n’est pas encore transcrit.

## Bilan

- v0.11.1 : 17,806,159 octets ; v0.11.2 : 12,132,212 octets ; v0.11.3 : 10,792,121 octets.
- Réduction supplémentaire : 11.05 % ; réduction cumulée : 39.39 %.
- Six photographies supplémentaires restaurées à la résolution native, sans agrandissement artificiel. 28 figures distinctes ont donc fait l’objet d’une restauration retenue depuis v0.11.1 ; les 38 autres conservent leurs pixels. Les six nouvelles images sont encodées en PNG sans perte après restauration. Les 60 autres images sont exactement identiques à v0.11.2.
- Les différences avec les anciens pixels (contraste, marges du recadrage et dimensions) ne sont pas strictement sans perte. Les détails faibles restent parfois ambigus ; aucun chiffre n’a été redessiné.

| Fig. | Page PDF | Dimensions avant | Dimensions après | Avant (kio) | Après (kio) |
|---:|---:|---:|---:|---:|---:|
| 6 | 48 | 1037 × 923 | 453 × 405 | 162.1 | 120.7 |
| 7 | 53 | 972 × 389 | 549 × 215 | 230.1 | 90.2 |
| 8 | 54 | 950 × 619 | 544 × 333 | 358.7 | 139.9 |
| 11 | 65 | 1323 × 661 | 734 × 367 | 522.7 | 191.7 |
| 12 | 66 | 1022 × 468 | 572 × 255 | 305.9 | 112.0 |
| 13 | 70 | 864 × 1161 | 478 × 598 | 597.7 | 213.6 |

## Méthodes et choix

Les scans natifs JPEG ont été ouverts et recadrés manuellement avec contrôle visuel des limites. Comparaison de contraste global, contraste local limité (CLAHE), éclaircissement gamma et atténuation très légère du grain. La variante éclaircie avec contraste local limité a été retenue pour les six photos ; elle révèle certains mécanismes et inscriptions, mais fait ressortir un peu le grain. Les variantes lissées ont été écartées lorsqu’elles adoucissaient les contours.

- Figures 15, 16, 23 et 32 : essais effectués et rejetés (fond ou cadrage, légendes imprimées dans l’image candidate, avantage douteux).
- Figures 34, 46, 54 et 57 : essai de renforcement local des lignes ; la version antérieure est conservée, notamment pour le contraste des graduations et la texture du curseur de la règle (57).
- Le défaut à droite de la figure 34 subsiste ; il est présent dans le scan.
- Constat : les photos les plus sombres ont gagné en lisibilité, mais les détails absents du scan ne peuvent pas être authentiquement recréés.

## Essai neuronal réellement exécuté

EDSR ×2, modèle EDSR_Tensorflow (Saafke), OpenCV 4.12.0, CPU ; traitement par tuiles 96 × 96 pixels, recouvrement 16 px. Deux figures testées à leur résolution native (essais complets) et sur deux extraits de référence artificiellement réduits de moitié puis reconstruits pour mesurer le PSNR en dB. Le PSNR mesure la fidélité aux pixels de la référence et non l’exactitude des chiffres.

| Extrait | Lanczos ×2 | EDSR ×2 | Différence |
|---|---:|---:|---:|
| Figure 8 (mécanisme photographié) | 22,67 dB | 22,70 dB | +0,03 dB |
| Figure 57 (règle graduée) | 19,82 dB | 21,47 dB | +1,65 dB |

Les deux types de comparaisons ont été examinés visuellement. EDSR rend parfois les tracés plus réguliers mais ne peut pas garantir les graduations ni les lettres. Ce test local et artificiel n’est pas une preuve de récupération des détails perdus lors de la numérisation. Aucune sortie EDSR n’a été insérée dans le livre. Le comparatif séparé montre les deux tests avec référence. Le grain et certaines inscriptions indéchiffrables restent visibles.

## Contrôles effectués

- EPUBCheck 5.2.1 : zéro erreur, avertissement, fatal, info.
- EPUB testé comme ZIP ; mêmes entrées qu’en v0.11.2. Seuls les six PNG, la date OPF et la note éditoriale ont changé. La note éditoriale précise le numéro physique PDF en marge et la méthode de restauration. Le texte de d’Ocagne est strictement inchangé.
- Tous les 21 XHTML rendus sous Chromium à 320 et 390 px : aucune largeur supérieure à la fenêtre et toutes les figures chargées. Captures des 66 figures à 390 px ; les six modifiées ont été réexaminées visuellement. Les 60 restantes sont inchangées.
- 1 154 liens locaux résolus, 316 appels et 316 retours de note, 66 figures, 16 encarts, 186 repères. Les quatre index subsistent.
- Script typographique prescrit : zéro alerte (huit tests).
- Pas de contrôle sur appareil KOReader, pas de nouvelle collation du texte historique, pas de nouvelle page transcrite ni de nouveau contrôle visuel complet des notes/tableaux (inchangés).
