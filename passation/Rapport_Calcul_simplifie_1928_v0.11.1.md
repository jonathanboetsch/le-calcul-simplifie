# Le Calcul simplifié — v0.11.1 annotée
19 décembre 2026. Même couverture textuelle que v0.11.0 : préliminaires, corps principal et première note annexe, jusqu'au début de la p. 182 (PDF 202). Cette livraison est consacrée à la navigation et à la restauration, pas à l'ajout de pages.

## Navigation
- Les 186 repères existants affichent désormais uniquement le numéro physique PDF, tourné de 90° en marge droite via CSS. Les identifiants, rôles pagebreak, titres (folio imprimé) et libellés accessibles imprimé/PDF sont conservés. Le page-list reste celui des 186 folios imprimés. Le positionnement est proche de la ligne du changement de page, mais dépend du moteur de rendu.
- Quatre documents XHTML supplémentaires, accessibles depuis « Outils de lecture de l’éditeur » dans le sommaire EPUB 3 et NCX : table des 16 fiches/notes critiques, table des 66 illustrations, index illustré des machines/instruments (25 entrées), parcours thématiques (20 liens classés selon opération, mécanisme et représentation).
- Les titres de figures des nouvelles tables sont des descriptions éditoriales d'après l'illustration et les descriptions accessibles déjà intégrées, et non des légendes de d'Ocagne. Les parcours pointent vers des sections ou encarts existants. La table originale et l'index exhaustif historique restent à transcrire.

## Illustrations
- Figures 1–3 (PDF 27, 28, 31) : extraction directe JPEG natif, recadrage des zones du dessin, canal bleu pour séparer encre et papier ancien, contraste et agrandissement classique. Aucun caractère ajouté. Figure 1 : le 6 redessiné antérieurement est remplacé par le véritable chiffre altéré du scan, renforcé par contraste local sur une zone de 28×27 pixels avec transition progressive. Il reste visiblement abîmé. Affichage agrandi à 72 % de la largeur. Les chiffres 0, 3, 6, 5 et les cases de 365×7 ont été comparés sur le scan; les figures 2 et 3 ont été comparées visuellement à leurs pages natives.
- Figures 63–66 : comparaison avec un traitement de détramage doux et réaccentuation des photographies. Retenu pour la figure 65, dont le fond et les parties métalliques sont légèrement moins granuleux. Les figures 63, 64 et 66 gardent le rendu v0.11.0 pour éviter de perdre les chiffres et lettres. Pas de nouveau réseau neuronal exécuté dans ce lot ; aucun détail synthétisé.
- La restauration du reste des illustrations, en particulier les photographies et les graduations très fines, demeure à faire figure par figure.

## Contrôles
- EPUBCheck 5.2.1 : 0 erreur, 0 avertissement, 0 fatal, 0 info après correction de l'ordre d'une entrée de navigation.
- Tous les 21 XHTML (sommaire inclus) rendus à 390 et 320 px : largeur effective égale à la largeur de la fenêtre. Captures vérifiées visuellement : repères dans l'introduction, la nomographie et l'annexe ; les quatre nouveaux index (premières fenêtres) ; figures 1–3 et 65.
- 1154 liens locaux résolus, 316 appels et 316 retours, 66 figures, 16 encarts, 186 repères. ZIP testé sans erreur.
- Script typographique prescrit : 0 alerte dans les huit catégories.
- Aucun test matériel KOReader. Certains moteurs de liseuse peuvent ignorer la rotation ou les flottants et afficher les chiffres horizontalement. Aucune nouvelle collation du texte historique n'a été effectuée dans ce lot.
