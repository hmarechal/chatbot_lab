# Labo 8 — Laisser Qwen demander une image

[English](README.en.md) · [Tous les labos](../README.fr.md)

Tu vas donner à Qwen un outil nommé `generate_image`. Qwen peut demander à l’utiliser, mais c’est le programme Python qui contacte réellement FLUX.

La description de l’outil indique son nom et les informations attendues : ici, un `prompt` qui décrit l’image. Après l’exécution par Python, Qwen reçoit le résultat et écrit sa réponse finale.

## 1. Démarrer l’application

Garde Qwen ouvert ainsi que FLUX. Arrête l’application web du labo précédent avec Ctrl+C dans son terminal. Utilise un autre terminal pour ce labo :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 8
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 8
```

Cette fois, tu utiliseras curl, sans page web.

## 2. Compléter le code

Ouvre `lab_8/exercise.py` avec **Notepad++ sous Windows**, ou ton éditeur de texte habituel sous macOS. Tu as deux petites fonctions à compléter.

1. Dans `configure_tools`, remplace `pass` par une condition : seulement si `enabled` est vrai, ajoute au dictionnaire `payload` les entrées `"tools"` avec `[schema]`, `"tool_choice"` avec `"auto"` et `"parallel_tool_calls"` avec `False`. `schema` contient la description de l’outil. `auto` laisse Qwen choisir s’il l’utilise.
2. Dans `allowed_tool`, remplace `False` par une condition qui exige à la fois `enabled` et `name == "generate_image"`. Utilise `and` pour combiner les deux conditions.
3. Enregistre et redémarre l’application.

Le reste du code sait déjà contacter FLUX et transmettre son résultat à Qwen.

## 3. Essayer

Lance les trois demandes ci-dessous depuis un autre terminal. La première demande une image, la deuxième pose une question de calcul et la troisième demande une image avec l’outil désactivé.

La sortie arrive sous forme de messages JSON, un par ligne. Repère ceux marqués `request` : lesquels partent vers Qwen et lesquels vers FLUX ? Après la génération, retrouve le `tool_call_id` qui relie le résultat de l’outil à la demande de Qwen.

Pour le calcul, Qwen devrait répondre directement. Avec l’outil désactivé, aucune image ne doit être générée, même si Qwen écrit qu’il pourrait en faire une.

**Pour vérifier ta compréhension :** qui choisit de demander une image et quel programme lance réellement sa génération ?

### Demander une image

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
curl.exe -N http://127.0.0.1:8001/api/chat -H "Content-Type: application/json" --data-binary "@lab_8/image_request.json"
```

### macOS — Terminal

```sh
curl -N http://127.0.0.1:8001/api/chat -H "Content-Type: application/json" --data-binary @lab_8/image_request.json
```

### Poser une question de calcul

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
curl.exe -N http://127.0.0.1:8001/api/chat -H "Content-Type: application/json" --data-binary "@lab_8/text_request.json"
```

### macOS — Terminal

```sh
curl -N http://127.0.0.1:8001/api/chat -H "Content-Type: application/json" --data-binary @lab_8/text_request.json
```

### Désactiver la génération

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
curl.exe -N http://127.0.0.1:8001/api/chat -H "Content-Type: application/json" --data-binary "@lab_8/disabled_request.json"
```

### macOS — Terminal

```sh
curl -N http://127.0.0.1:8001/api/chat -H "Content-Type: application/json" --data-binary @lab_8/disabled_request.json
```

## 4. Vérifier ton travail

Lance cette commande dans un autre terminal :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/check_exercise.py 8
```

### macOS — Terminal

```sh
.venv/bin/python scripts/check_exercise.py 8
```

Si tu vois **Not yet / Pas encore**, lis le message, corrige ce point et réessaie. Le message **Exercice Python réussi** confirme que le contrôle a réussi.

Pour comparer avec le corrigé, arrête l’application puis lance :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 8 --solution
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 8 --solution
```

Tes fichiers restent inchangés. Tu peux aussi lire le corrigé dans `solution/`.

[Suite : labo 9](../lab_9/README.fr.md)
