# Le Calcul simplifié — v0.11.2 restaurée

19 décembre 2026. Lot de restauration et d’optimisation des illustrations. Même périmètre que v0.11.1 : préliminaires, corps principal et première note annexe, jusqu'au début de la p. 182 (PDF 202). Le livre entier n'est pas encore transcrit.

## Résultat

- EPUB avant : 17,806,159 octets ; après : 12,132,212 octets ; réduction de 31.9 %.
- 66 figures présentes. 22 restaurations retenues après comparaison ; 44 autres illustrations conservées pixel pour pixel (RGBA décodé comparé), même lorsque leur PNG a été réencodé.
- Photographies et dessins restaurés : extraction du scan à sa résolution native, suppression des agrandissements interpolés antérieurs, réglage mesuré du contraste, renforcement local de l'encre ou de la netteté. Les comparaisons ont privilégié les détails existants, pas la seule blancheur du fond. Aucun nouveau détail dessiné ou généré.
- Encodage PNG sans perte appliqué à toutes les images, en gardant la version la plus petite dont les pixels correspondent exactement à la version retenue. JPEG de couverture intact. Pas de JPEG recompressé ni WebP, pour limiter les risques liés aux moteurs de liseuse.
- Les 22 restaurations ne sont pas pixel-identiques à l'ancienne version : contraste, recadrage et dimensions changent. La réduction des dimensions supprime surtout l'interpolation 2×, mais l'apparence à très fort zoom peut varier. Les pixels des fichiers PNG restaurés sont préservés par l'encodage final. L'original v0.11.1 reste disponible.
- Aucun modèle neuronal n'a été exécuté pour cette version. Les résultats classiques ont été préférés pour éviter les détails fictifs sur les graduations et les inscriptions.

## Figures modifiées

| Figure | Avant (px) | Après (px) | Avant (kio) | Après (kio) |
|---:|---:|---:|---:|---:|
| 10 | 870 × 780 | 439 × 394 | 359.9 | 119.6 |
| 14 | 1270 × 1158 | 639 × 583 | 868.0 | 273.1 |
| 17 | 1740 × 934 | 874 × 471 | 803.1 | 321.8 |
| 18 | 1268 × 1094 | 638 × 551 | 550.9 | 233.8 |
| 19 | 1072 × 1126 | 540 × 567 | 377.8 | 205.8 |
| 20 | 860 × 588 | 434 × 298 | 168.8 | 92.8 |
| 21 | 868 × 808 | 438 × 408 | 324.4 | 130.2 |
| 22 | 1364 × 728 | 686 × 368 | 428.3 | 167.6 |
| 24 | 832 × 840 | 420 × 424 | 289.2 | 132.1 |
| 25 | 1756 × 820 | 882 × 414 | 642.5 | 264.3 |
| 26 | 1198 × 894 | 603 × 451 | 688.2 | 211.0 |
| 27 | 844 × 1080 | 426 × 544 | 496.1 | 173.4 |
| 30 | 1364 × 398 | 686 × 203 | 146.5 | 87.2 |
| 34 | 1360 × 268 | 684 × 138 | 34.3 | 20.6 |
| 46 | 1026 × 908 | 517 × 458 | 29.9 | 51.3 |
| 53 | 690 × 940 | 349 × 474 | 175.8 | 119.0 |
| 54 | 236 × 990 | 122 × 499 | 48.6 | 17.7 |
| 57 | 1604 × 208 | 806 × 108 | 109.8 | 62.7 |
| 61 | 1216 × 910 | 612 × 459 | 669.4 | 210.9 |
| 62 | 1508 × 972 | 758 × 490 | 592.6 | 237.6 |
| 65 | 1232 × 852 | 616 × 426 | 443.9 | 174.2 |
| 66 | 1496 × 822 | 748 × 411 | 680.2 | 234.1 |

Les figures 14 et 25 montrent notamment un meilleur contraste des inscriptions et mécanismes ; les figures 46 et 57 récupèrent des traits ténus. Les figures 4–8, 11–13, 15, 23, 32, 63–64 et plusieurs abaques gardent la version antérieure, faute d'une amélioration assez nette ou pour préserver le recadrage. La figure 1 garde le 6 réellement présent mais abîmé du scan. Plusieurs graduations restent difficiles à lire sans zoom ; la figure 34 demeure très pâle à droite. Pas de reconstruction des chiffres incertains. Une restauration exhaustive trait par trait n'a pas été effectuée.

## Contrôles effectués

- EPUBCheck 5.2.1 : 0 erreur, 0 avertissement, 0 fatal, 0 info.
- ZIP testé ; mêmes entrées qu'en v0.11.1. Seuls les PNG et la date de modification OPF ont changé. Tous les XHTML, CSS, NCX, renvois et textes sont strictement inchangés.
- Les 21 documents XHTML ont été rendus dans Chromium à 320 et 390 px : aucune largeur supérieure à la fenêtre. Chaque image de figure est chargée et sa boîte tient dans la largeur de la fenêtre. Les captures des 66 figures à 390 px ont été examinées en planches-contact ; les comparaisons avant/après des restaurations ont été examinées visuellement.
- 1154 liens locaux résolus, 316 appels et 316 retours de note, 66 figures, 16 fiches, 186 repères. Les quatre index sont conservés.
- Script typographique prescrit : 0 alerte dans les huit catégories.
- Pas de test sur un appareil KOReader réel. Le contrôle visuel des tableaux et notes n'a pas été réitéré figure par figure pour cette version, leur code est inchangé. Pas de nouvelle collation du texte historique, ni d'ajout de pages.
