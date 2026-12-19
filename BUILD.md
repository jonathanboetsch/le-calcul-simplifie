# Construire et vérifier l’édition

La version de référence est l’EPUB v0.17.1 fourni, obtenu par mise à jour ciblée des mentions et métadonnées de la v0.17.0, non une reconstruction complète. Le contenu de `epub/` correspond exactement à ses entrées. Le fichier livré est ignoré par Git selon le `.gitignore` historique ; il doit être joint aux Releases.

## Construction existante (à partir du dépôt Git)

Le script d’origine `scripts/construire.py` restaure le dossier `epub/` depuis l’étiquette `base-v0.11.3`, puis applique les sources et les scripts. Il peut modifier le dossier **et l’index Git**. Ne pas l’exécuter sur une copie de travail contenant des changements non sauvegardés ; utiliser un clone de test séparé, avec tout l’historique et les tags.

Dépendances identifiées en lisant les imports : Python 3, Git, OpenCV (cv2), NumPy, Pillow, Matplotlib, lxml, le module Python epubcheck avec Java, Playwright et Chromium (ces derniers pour le validateur). Les versions exactes de l’environnement historique ne sont pas verrouillées dans l’archive. Ne pas considérer cette liste comme un environnement reproductible déjà testé.

Exemple à lancer dans un clone de test Linux, après installation des dépendances de construction :

```bash
python3 scripts/construire.py "$PWD"
```

Le script produit `Calcul_simplifie_1928_v0.17.1.epub`. Il renseigne l’horodatage de modification et les entrées ZIP : une reconstruction n’est pas nécessairement identique octet pour octet. Comparer les contenus avant adoption.

Validation complète prévue par le projet (remplacer les chemins) :

```bash
python3 scripts/valider.py /chemin/reference.epub \
    /chemin/nouveau.epub /chemin/captures
```

Lire les sorties du script : il rapporte les anomalies, sans nécessairement renvoyer un code d’erreur pour chaque anomalie. La validation structurelle de préparation est documentée dans [VERIFICATION.md](VERIFICATION.md).

Le fac-similé PDF de 238 pages n’est pas fourni dans l’archive initiale ; certaines expériences ou restaurations requièrent les scans natifs, d’autres scripts et leurs paramètres historiques. Ne pas lancer ces expériences pour reconstruire automatiquement l’édition retenue.
