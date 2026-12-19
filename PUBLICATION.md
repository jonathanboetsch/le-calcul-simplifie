# Préparer la publication sur GitHub

Cette archive est une préparation locale, pas une publication effectuée.

## Avant diffusion publique

- Confirmer que les droits nécessaires sont détenus sur les ajouts modernes et scripts ; les licences retenues sont décrites dans LICENSE.md. Vérifier la notice Gallica exacte et les conditions du scan (voir DROITS.md).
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

Le tag historique `v0.17.0` reste sur le commit qui correspond à l’édition de Claude. La Release à privilégier est `v0.17.1` : joindre l’EPUB v0.17.1 et SHA256SUMS (qui contient aussi l’empreinte de la version historique). Ne pas déplacer les tags.

Description suggérée : « Édition numérique annotée du Calcul simplifié de Maurice d’Ocagne (1928) — instruments de calcul, nomographie et patrimoine scientifique. »

Sujets suggérés : `history-of-mathematics`, `mechanical-calculators`, `nomography`, `slide-rule`, `epub`, `digital-humanities`, `scientific-heritage`.

Les Issues peuvent accueillir les signalements documentés. Les Discussions, GitHub Pages et un dépôt Zenodo avec DOI sont de futures possibilités, non prérequis. Une fois la publication réalisée, compléter les liens et métadonnées de citation avec les identifiants réels.
