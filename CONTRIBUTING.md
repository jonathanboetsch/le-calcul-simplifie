# Contribuer à l’édition

Ce projet accueille les compléments sans remettre en cause la version de référence v0.17.1 (contenu de la v0.17.0). Les signalements sont utiles même sans connaissance de Git.

## Signaler une erreur ou une précision

Ouvrir une [issue](../../issues/new/choose) et préciser :
- la version consultée ;
- le numéro de page physique du PDF (dans la marge) et, si possible, la page imprimée, la figure ou le chapitre ;
- le passage actuel, la correction proposée et le motif ;
- une référence vérifiable (fac-similé, publication scientifique, brevet, catalogue de musée).

Pour les retours sur liseuse : modèle, logiciel/version, taille de caractères, thème jour/nuit et reproduction du problème. Ne pas joindre de contenu dont la diffusion n’est pas autorisée.

## Développer une correction

Les modifications de l’édition passent par les sources ou les scripts existants, pas par une refonte du dossier `epub/`. Voir [BUILD.md](BUILD.md) et [CLAUDE.md](CLAUDE.md), dont les notes historiques doivent être lues avec les mises à jour successives. Travailler dans une branche dédiée et proposer des changements ciblés. Pour un ajout substantiel, discuter en amont de son périmètre et confirmer les droits nécessaires pour la licence correspondante (CC BY-SA pour les ajouts, MIT pour le code, CC0 pour les métadonnées originales). Voir LICENSE.md.

- Ne pas moderniser l’orthographe ni la notation de 1928 sans justification.
- Distinguer corrections de transcription, erreurs de l’imprimé et nouveaux commentaires.
- Préserver les notes, liens, repères, index, références et séparation visuelle des ajouts.
- Ne pas reconstruire par génération les chiffres, graduations ou mécanismes d’une figure.
- Respecter le choix de v0.17.0 de ne pas éclaircir les photographies.
- Sourcer les affirmations modernes ; expliciter les incertitudes.
- Décrire les contrôles réellement effectués et les limites dans un rapport de version.

## Compléments facultatifs (non réalisés par cette préparation)

- Poursuivre la collation des pages non contrôlées et vérifier les notations, renvois et figures.
- Enrichir les notices, la bibliographie et les explications à partir de sources reconnues.
- Proposer des ateliers, traductions ou un catalogue indépendant, clairement séparés de l’œuvre.
- Tester d’autres moteurs de lecture ; documenter les compatibilités.
- Archiver une version stable avec DOI ou développer un site de lecture si la communauté le souhaite.

Aucun de ces projets ne constitue une condition de publication de l’édition actuelle. Les propositions ne sont pas des engagements de réalisation.
