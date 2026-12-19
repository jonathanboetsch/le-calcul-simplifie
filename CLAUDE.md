# Reprise — Le Calcul simplifié, état v0.13.0

Le texte est complet. Partir de `Calcul_simplifie_1928_v0.13.0.epub`, ou du dépôt Git.
- `sources/` : transcription, fiches, index, chronologie, note éditoriale, figures retenues.
- `scripts/construire.py RACINE` : reconstruit l'EPUB à partir de l'étiquette Git `base-v0.11.3`. Ne pas modifier `epub/` à la main : modifier `sources/` ou les scripts.
- `scripts/valider.py ANCIEN NOUVEAU CAPTURES` : tous les contrôles.
- `scripts/mesurer_abaques.py`, `scripts/dessiner_abaques.py` : abaques recalculés (SVG et PNG dans `sources/abaques/`).
- Textes critiques : `sources/preface.txt`, `postface.txt`, `glossaire.txt`, `abaques.txt`, `sources.txt`. Toute affirmation moderne doit avoir une source.
- Minimums à conserver : 74 figures (69 du livre), 330 notes, 22 encarts, 208 repères.

Reste à faire : notices biographiques ; ateliers (bâtons de Néper, programmes) ; analyse des citations ; collation image par image des p. 1 à 181 ; test KOReader ; photographies encore sombres.
Figures rejetées avec la division par le fond : 1, 3, 23, 39, 41, 44, 48, 57, 59. Ne pas répéter sans nouvelle approche.

## Instructions d'origine (v0.11.3)

# Passation — Le Calcul simplifié (Maurice d’Ocagne, 1928)

Reprendre le projet à partir de `Calcul_simplifie_1928_v0.11.3_restaure.epub`, et non de l’ancienne transcription Claude. Lire les trois rapports joints. Décompresser l’EPUB dans un dossier de travail, conserver l’original intact, versionner les changements avec Git. Réutiliser le PDF source et les scripts de transcription/validation du projet Claude initial s’ils sont disponibles. Ne pas écraser les améliorations de ChatGPT.

## Priorités
1. Poursuivre la restauration des illustrations existantes, figure par figure, en commençant par celles dont la lisibilité est insuffisante. Comparer au JPEG natif du PDF, recadrer précisément, tester contraste, CLAHE modéré, gamma, détramage léger. Ne jamais inventer chiffres, lettres, graduations ou traits. Conserver la version précédente si le gain est douteux. Optimiser les PNG sans perte après restauration et vérifier les pixels décodés. Ne pas confondre compression sans perte et modification de l'image lors de la restauration. Les essais EDSR x2 ne sont pas intégrés : voir rapport v0.11.3. Les figures 15, 16, 23, 32, 34, 46, 54, 57 ont déjà fait l’objet d’essais rejetés ; ne pas répéter sans nouvelle approche.
2. Reprendre la transcription à la deuxième note annexe, au début de la p. imprimée 182 / page physique PDF 202. Vérifier la jonction sur le scan pour éviter omissions et doublons. Achever les annexes, la table originale et l’index historique. Collationner le texte, les formules, tableaux, notes et figures sur le scan ; préserver orthographe et vocabulaire historiques. Signaler les corrections et incertitudes sans correction silencieuse. Les fiches modernes doivent rester distinctes du texte de d’Ocagne.
3. Enrichir les fiches pédagogiques au fil du texte, avec exemples de calcul et explication des mécanismes lorsque pertinent. Maintenir les quatre outils de lecture : table des fiches, table des illustrations, index illustré des machines/instruments, parcours thématiques (opérations, mécanismes, représentations). Envisager des index croisés par inventeur, principe mathématique, usage pratique, type d'instrument et chronologie, en les distinguant des index historiques. Liens directs vers les paragraphes/figures, pas seulement les chapitres.
4. Préserver la pagination : numéro physique PDF seul, tourné de 90° en marge droite, repères accessibles contenant folio imprimé et page PDF ; page-list des folios imprimés. Maintenir EPUB 3 et NCX, navigation et liens bidirectionnels des notes. Respecter la typographie française, la lisibilité des mathématiques et l’affichage reflowable mobile.

## Contrôles à chaque livraison
- EPUBCheck (5.2.1 ou version compatible) : zéro erreur/avertissement ; test ZIP, mimetype en premier non compressé, manifeste et spine cohérents.
- Vérifier tous les liens locaux, ancres, appels/retours de notes, références des images et index ; conserver au minimum les 66 figures, 316 notes, 16 encarts, 186 repères existants sauf correction justifiée.
- Rendre tous les XHTML à 320 et 390 px ; vérifier absence de débordement, chargement des figures, lisibilité des tableaux/formules et repères. Tester KOReader si possible (non testé auparavant).
- Exécuter le script typographique original s’il est disponible ; sinon reconstruire et documenter les tests. Ne pas déclarer un contrôle non exécuté.
- Livrer un EPUB versionné, un rapport Markdown avec périmètre, pages, figures, tailles, choix/rejets, incertitudes et tests, et conserver les scripts et sources de travail. Fournir des fichiers directement téléchargeables.

## Limites de cette passation
Le PDF original, les scripts du précédent environnement et les éventuels travaux non sauvegardés ne sont pas inclus. Les récupérer depuis le projet initial si disponibles. Les rapports décrivent les tests historiques ; ils ne constituent pas une nouvelle validation. La v0.11.3 est le dernier état retrouvé, pas une édition intégrale.

## v0.14.0 (19 décembre 2026)
- `sources/notices.txt` (`nom|dates|texte|page|id d'index|langue:article Wikipédia`) et `sources/ateliers.txt` (`[[CODE:nom]]` insère `ateliers/nom.py` et sa sortie `nom.out`, à régénérer si le programme change).
- `scripts/dessiner_planches.py sources/ateliers` : planches A4 et figures des ateliers.
- Reste à faire : collation des p. 1 à 181 sur l'image (reportée pour son coût), essai KOReader, photographies sombres.

## v0.14.1
- Dans `notices.txt`, le dernier champ accepte aussi une adresse complète (http…). Points ouverts : voir le rapport v0.14.1.

## v0.15.0
- `scripts/separation.py` (appelé par paquet.py) sépare les ajouts : classe `ajout`, bandeau, `ed-num`, page `complements`. Toute nouvelle page ajoutée doit entrer dans la liste `AJ` et dans `TIT`.

## v0.15.1
- Ne jamais lier une note (aside footnote) ailleurs que depuis son appel : KOReader l afficherait en bas de page. `separation.py` redirige vers l appel. KOReader testé par l utilisateur : bandeau et filet visibles, police imposée par ses réglages.

## Collation
- Voir `collation/REGISTRE.md` et `scripts/collation.py`. Essai du 19 décembre 2026 : 6 pages denses, 0 faute de transcription.

## v0.16.0
- Toute règle visuelle va dans `sources/charte.css`. Ne pas colorer les liens ; couleur réservée à l éditeur.

## v0.17.0
- Choix de l utilisateur : ne pas éclaircir les photographies. Mentions : `sources/mentions.txt`. Couverture : `scripts/couverture.py`.

## v0.17.1 — mentions de licence uniquement
- Licences différenciées : voir LICENSE.md. Texte historique, reproductions Gallica et contenus de tiers exclus.
- `sources/mentions.txt`, VER et dc:rights mis à jour ; aucune autre intervention éditoriale.
