# Notes de validation

[English](VALIDATION.en.md) · [Atelier](README.fr.md)

Vérifications du 13 décembre 2026 sous macOS 26.7.3, Apple M4 Pro et Python 3.13 dans le `.venv` propre à l’atelier. Le code de `chatbot/` et l’environnement Conda existant n’ont pas été modifiés.

## Windows d’abord

- Archives officielles CPU Windows x64 épinglées dans `runtime_manifest.json` téléchargées et vérifiées par SHA-256.
- Présence et extraction de `llama-server.exe`, `sd-server.exe` et leurs fichiers d’accompagnement confirmées.
- L’exécution Windows, les DLL éventuellement requises et la durée FLUX ne sont **pas** validées ici. Essayer les labos 0, 2 et 7 sur le portable cible avant l’atelier. Le choix CPU pour llama.cpp suit le test Windows antérieur de l’utilisateur.

## macOS ensuite

- Création d’un venv neuf sans Conda et installation des dépendances épinglées.
- Téléchargement, vérification et lancement des exécutables Apple Silicon épinglés pour Qwen et FLUX.
- Requête HTTP du labo 2 vérifiée : Qwen répond `42` à 6×7.
- Réflexion avec budget de 256 tokens : champs distincts `reasoning_content` et réponse finale, dont 17×19 = 323.
- Boucle complète du labo 9 : appel d’outil Qwen → tâche HTTP FLUX → vrai PNG → résultat d’outil → confirmation Qwen. 256×256, quatre étapes, sans aperçu. Environ 14 secondes sur ce Mac ; ce n’est pas une estimation Windows.
- URL `/outputs/...png` récupérée avec HTTP 200 et image du robot bleu inspectée visuellement.
- Génération native 128×128 terminée ; une autre tâche annulée atteint `cancelled`.
- Annulation vérifiée par le backend web final : échange interrompu absent de la mémoire, puis nouvelle requête textuelle réussie.
- Automatisation du navigateur indisponible. URL des ressources HTML et logique DOM de rendu testées automatiquement ; un contrôle manuel de mise en page reste conseillé.

## Contrôles automatiques

25 contrôles Python couvrent corrigés, lacunes volontaires des versions élèves, ressources web, cookies de session, mémoire, options de réflexion, assemblage des appels d’outil, validation et autorisations, échanges complets, URL PNG, annulation et documentation bilingue.

7 contrôles JavaScript enseignant facultatifs couvrent gras/mathématiques locaux, protection contre le HTML/images injectés, corrigé image et les quatre étapes web : contrôles progressifs, streaming, affichage d’image et nouvelle conversation. Node n’est pas une dépendance applicative.

La pile de tests émet un avertissement de dépréciation HTTPX provenant de Starlette ; les tests réussissent. Les tests applicatifs simulent les modèles ; les essais réels sont listés séparément. Le transport des aperçus natifs est implémenté mais une génération réelle avec aperçus activés n’a pas été mesurée. L’API n’expose pas le bruit initial à l’étape 0.

## Cohérence des interfaces

Les quatre applications web (labos 3, 4, 5 et 9) utilisent maintenant `chatbot/static/style.css` sans modification, avec sa mise en page, ses réglages, ses bulles et son affichage des images et de la réflexion. Les contrôles sont absents avant le labo qui les introduit. HTML, CSS et corrigé image du labo 9 servis sur le port 8001 ont été vérifiés par HTTP. Les réglages économes pour le CPU restent en place.
