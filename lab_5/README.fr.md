# Labo 5 — Essayer le mode réflexion

[English](README.en.md) · [Tous les labos](../README.fr.md)

Tu vas ajouter un interrupteur qui permet à Qwen de produire un texte de réflexion avant sa réponse finale. La page l’affiche dans un panneau séparé.

Un **token** est un morceau de texte, souvent un mot ou une partie de mot. Le budget limite le nombre de tokens disponibles pour cette réflexion. Un budget plus grand peut prendre plus de temps ; il ne garantit pas une meilleure réponse.

## 1. Démarrer l’application

Garde Qwen ouvert. Arrête l’application web du labo précédent avec Ctrl+C dans son terminal. Utilise un autre terminal pour ce labo :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 5
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 5
```

Ouvre http://127.0.0.1:8001 dans ton navigateur.

## 2. Compléter le code

Ouvre `lab_5/exercise.py` avec **Notepad++ sous Windows** (ou ton éditeur de texte habituel sous macOS) et repère `configure_thinking`.

1. Remplace le `False` placé après `"enable_thinking"` par `enabled`, la valeur reçue de l’interrupteur.
2. Ajoute une condition `if enabled:`. À l’intérieur, ajoute `payload["reasoning_budget_tokens"] = budget`. `payload` est le dictionnaire qui contient la demande à envoyer à Qwen.
3. Enregistre et redémarre l’application.

## 3. Essayer

Essaie cette question : « Un livre et un stylo coûtent 11 euros. Le livre coûte 10 euros de plus que le stylo. Combien coûte le stylo ? »

Commence une nouvelle conversation à chaque essai : sans réflexion, avec une réflexion courte, puis longue. Compare la réponse, la durée et les champs de la demande. Vérifie toi-même le prix : il doit être de 0,50 €.

Après la fin, rouvre le panneau de réflexion. Avec la mémoire active, envoie un nouveau message et regarde la requête : les anciennes réponses finales sont présentes, mais pas le texte de réflexion.

**Pour vérifier ta compréhension :** qu’est-ce qui a changé dans la demande ? Prendre plus de temps a-t-il amélioré cette réponse ?

## 4. Vérifier ton travail

Lance cette commande dans un autre terminal :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/check_exercise.py 5
```

### macOS — Terminal

```sh
.venv/bin/python scripts/check_exercise.py 5
```

Si tu vois **Not yet / Pas encore**, lis le message, corrige ce point et réessaie. Le message **Exercice Python réussi** confirme que le contrôle a réussi.

Pour comparer avec le corrigé, arrête l’application puis lance :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 5 --solution
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 5 --solution
```

Tes fichiers restent inchangés. Tu peux aussi lire le corrigé dans `solution/`.

[Suite : labo 6](../lab_6/README.fr.md)
