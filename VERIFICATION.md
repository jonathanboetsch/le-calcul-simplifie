# Vérification de la préparation du dépôt

Contrôles nouveaux effectués sur les fichiers fournis v0.17.0, le 19 décembre 2026. Aucune modification du livre n’a été effectuée.

| Contrôle | Résultat |
|---|---|
| ZIP projet et EPUB d’entrée | CRC intègres |
| Fichiers originaux hors métadonnées Git | 221 fichiers identiques octet pour octet |
| EPUB fourni | 11 164 434 octets ; SHA-256 dans SHA256SUMS |
| Contenu EPUB / dossier epub/ | 123 entrées, aucune différence d’octets, aucun fichier manquant ou supplémentaire |
| Format ZIP EPUB | mimetype en première position, non compressé et correct |
| Manifeste OPF | 119 entrées, fichiers présents, identifiants uniques |
| Spine OPF | 38 références résolues |
| XHTML | 38 fichiers XML lisibles |
| Liens locaux (partie statique de scripts/valider.py) | 3 241, aucun cassé ; pas d’ID double |
| Notes | 330 appels, 330 retours, aucune absence de réciprocité |
| Figures (éléments figure) | 76, historiques et modernes confondus |
| Encarts | 22 |
| Repères de pagination | 208 |
| Git | 12 commits historiques, 10 tags, git fsck sans erreur |
| Citation | YAML syntaxiquement lisible ; validation CFF formelle non exécutée |

Le diagnostic typographique existant signale des espaces dans des extraits de code des ateliers et quelques marques d'apostrophe ; ces résultats n’ont pas été corrigés, conformément à la préservation du livre.

## Validation historique et limites

Le rapport de Claude v0.17.0 indique EPUBCheck sans erreur, 3 241 liens et texte de 1928 inchangé. Ce résultat EPUBCheck est historique, non réexécuté ici : le module epubcheck n'est pas installé. Un lancement du Chromium local a échoué (binaire absent) ; aucun nouveau rendu visuel à 320/390 px ni test KOReader n’est revendiqué. La reconstruction complète n’a pas été exécutée (OpenCV absent). La collation historique reste partielle, et le fac-similé n’est pas contenu dans les deux fichiers reçus.

Deux fichiers .pyc suivis par Git étaient déjà absents de l’archive reçue ; leur suppression du nouvel état de travail correspond à cette absence, pas à une modification des scripts Python, et les versions historiques restent disponibles dans Git. Aucun autre fichier original hors métadonnées Git n’a été modifié.

## Révision v0.17.1

Voir [Rapport_Calcul_simplifie_v0.17.1.md](Rapport_Calcul_simplifie_v0.17.1.md) pour les nouveaux contrôles, distincts de ceux de la v0.17.0.
