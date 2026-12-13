# Guide enseignant

[English](TEACHING.en.md) · [Atelier](README.fr.md)

## Préparation

**Windows d’abord :** installer Python, Git et le runtime Microsoft éventuel selon le labo 0. Les élèves créent `C:\projects`, puis clonent le dépôt autonome dans `C:\projects\chatbot_lab`. Chaque terminal PowerShell commence par `cd C:\projects\chatbot_lab`. Télécharger et extraire les exécutables CPU épinglés et récupérer les modèles avant l’atelier. Tester les deux serveurs sur le portable des élèves. Le choix CPU pour llama.cpp suit les mesures Windows de l’utilisateur ; FLUX reste à mesurer sur cette machine. Commencer à 256×256 sans aperçu ; comparer à 128×128 si nécessaire. Conserver quatre étapes pour le modèle distillé.

**macOS ensuite :** utiliser Python et le profil Apple Silicon avec Metal. Ce profil ne simule pas les performances du CPU Windows. Vérifier la version macOS exigée par l’archive. Des exécutables compatibles existants peuvent être indiqués avec `scripts/start_server.py qwen --binary CHEMIN`, et de même pour `flux`. Aucun compilateur nécessaire si les exécutables compatibles sont disponibles.

Trois terminaux : Qwen (8080), FLUX (1234), puis application du labo (8001). FLUX peut rester arrêté jusqu’au labo 6. Un seul venv suffit. Toutes les commandes partent de `chatbot_lab`. Appeler directement le Python du venv sans activation. Éviter les copies de modèles ; `--reuse` vérifie et lie les fichiers existants.

## Méthode pédagogique

À chaque labo hors installation : prévoir, lancer, inspecter le JSON exact, modifier quelques lignes et expliquer. En binôme, une personne manipule et l’autre explique ; inverser ensuite. Les seuls concepts nécessaires sont liste, dictionnaire, condition booléenne, boucle et argument de fonction.

| Labo | Fichier à modifier | Idée principale |
|---|---|---|
| 2 | Fichiers JSON | Rôles, échantillonnage, contexte explicite |
| 3 | `exercise.py` | Consigne système et nouveau message |
| 4 | `exercise.py` | Renvoi conditionnel d’échanges complets |
| 5 | `exercise.py` | Option booléenne et budget de tokens |
| 7 | Fichier JSON | Prompt, graine, résolution, tâche asynchrone |
| 8 | `exercise.py` | Déclaration conditionnelle et autorisation de l’outil |
| 9 | `static/exercise.js` | Affichage de l’URL d’image reçue |

Les labos 0/1/6 sont des préparations. Compilation et pilotes ne sont pas des exercices de code. Chaque copie inclut les corrigés précédents pour avancer indépendamment. `solution/` et l’option `--solution` permettent une démonstration sans écraser le travail des élèves.

Routes FastAPI, décodage du flux HTTP, assemblage et validation des arguments d’outil, suivi FLUX, annulation, manipulation du DOM et rendu sont fournis. Montrer leurs frontières avec `app.py` et `image_tool.py` sans demander leur réécriture. Les labos FLUX utilisent toujours `/sdcpp/v1/img_gen` et son suivi de tâche, même si le serveur expose aussi d’autres API.

## Vérifier la compréhension

Demander des preuves dans le JSON : où est la consigne système ? Quel message contient Pixel ? Qu’est-ce qui disparaît sans mémoire ? Quel champ active la réflexion ? Qui exécute l’outil ? Quel identifiant relie appel et résultat ? Pourquoi le débruitage peut-il être terminé alors que le décodage continue ?

La mémoire contient six échanges, pas un contexte infini. Les échanges avec outils ont plus de deux messages et restent entiers. La réflexion n’est pas renvoyée. Les pixels FLUX ne sont pas automatiquement inclus dans le contexte Qwen. Aucun stockage persistant des conversations, moteur de recherche documentaire ou framework agentique.

## Dépannage

- Connexion refusée : vérifier terminal et port du bon serveur. L’application ne lance pas automatiquement les modèles.
- Port occupé : arrêter le labo précédent. Les serveurs acceptent `--port` ; adapter `QWEN_URL` / `FLUX_URL` dans le terminal de l’application.
- DLL Windows absente : extraire toute l’archive et installer au besoin le runtime Microsoft. Choisir CPU x64, pas CUDA/Vulkan.
- Exécutable macOS incompatible : vérifier OS et architecture ; utiliser un `--binary` compatible.
- FLUX 404 : vérifier que le programme est le sd-server épinglé ou compatible, pas sd-cli ni un autre serveur.
- Vérification « Not yet » : normal avant d’avoir terminé le TODO ; le message indique l’objectif manquant.
- Réponse fausse : inspecter les entrées puis vérifier indépendamment. Le texte du modèle n’est pas un oracle de test déterministe.
- Aucun appel d’outil : activer la génération, essayer la requête image du labo 8 et regarder le schéma déclaré. Le choix est généré par Qwen, pas par un détecteur de mots-clés.
- Image lente : baisser la résolution, garder les aperçus coupés ou utiliser un serveur FLUX enseignant accessible aux portables. Le réseau se prépare côté enseignant.
- Annulation demandée : attendre l’état terminal natif avant de recommencer. Un calcul en cours peut devoir atteindre un point d’interruption.

## Contrôles enseignant

Installer `requirements-dev.txt`, puis utiliser le Python du venv avec `-m pytest tests -q`. Si Node.js est déjà disponible sur la machine enseignant, `node --test tests/rendering.cjs` vérifie aussi le rendu et le corrigé image. Node n’est nécessaire ni aux élèves ni à l’application.

Voir les [notes de validation](VALIDATION.fr.md).
