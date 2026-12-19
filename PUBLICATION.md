# Préparer la publication sur GitHub

Cette archive est une préparation locale, pas une publication effectuée.

## Avant diffusion publique

- Confirmer les droits de diffusion des ajouts modernes et scripts ; décider ou non d’une licence. Vérifier la notice Gallica exacte et les conditions du scan (voir DROITS.md).
- Relire les fichiers, y compris les anciens commits et rapports qui seront accessibles avec l’historique.
- Confirmer le nom public du dépôt, suggéré : `le-calcul-simplifie`.
- Créer un dépôt vide, sans README ni licence automatiques. Ne pas initialiser Git à nouveau : l’historique est déjà fourni.

## Publier après accord

Dans le dossier extrait, vérifier d’abord :

```bash
git status
git log --oneline -5
git tag --list
sha256sum -c SHA256SUMS
```

Le dépôt d'origine utilise la branche `master`. On peut conserver ce nom ou la renommer en `main`.

Exemple avec `master` (remplacer le nom d’utilisateur ; ne lancer qu’après validation des droits et décision de publier) :

```bash
git remote add origin https://github.com/VOTRE_COMPTE/le-calcul-simplifie.git
git push -u origin master
git push origin --tags
```

Le tag historique `v0.17.0` reste sur le commit qui correspond à l’édition de Claude, tandis que le commit suivant ajoute seulement la documentation de diffusion et de contribution. Sur GitHub, créer une Release liée au tag existant `v0.17.0`, joindre l’EPUB original présent à la racine (ignoré par Git) et le fichier SHA256SUMS. Ne pas déplacer le tag vers le commit documentaire.

Description suggérée : « Édition numérique annotée du Calcul simplifié de Maurice d’Ocagne (1928) — instruments de calcul, nomographie et patrimoine scientifique. »

Sujets suggérés : `history-of-mathematics`, `mechanical-calculators`, `nomography`, `slide-rule`, `epub`, `digital-humanities`, `scientific-heritage`.

Les Issues peuvent accueillir les signalements documentés. Les Discussions, GitHub Pages et un dépôt Zenodo avec DOI sont de futures possibilités, non prérequis. Une fois la publication réalisée, compléter les liens et métadonnées de citation avec les identifiants réels.
