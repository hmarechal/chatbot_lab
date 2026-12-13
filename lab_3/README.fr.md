# Labo 3 — Un chat dans le navigateur

[English](README.en.md) · [Tous les labos](../README.fr.md)

Tu vas relier la page web à Qwen et choisir quels messages il reçoit.

La page envoie ton message à un programme Python construit avec **FastAPI**. Ce programme transmet la demande à Qwen et rapporte sa réponse. Tu modifieras la partie qui prépare la liste des messages.

## 1. Démarrer l’application

Garde Qwen ouvert. Arrête l’application web du labo précédent avec Ctrl+C dans son terminal. Utilise un autre terminal pour ce labo :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 3
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 3
```

Ouvre http://127.0.0.1:8001 dans ton navigateur.

## 2. Compléter le code

Ouvre `lab_3/exercise.py` avec **Notepad++ sous Windows** (ou ton éditeur de texte habituel sous macOS) et repère `build_messages`. Cette fonction prépare la liste envoyée à Qwen.

1. Repère `messages = []` : `[]` est une liste vide.
2. Entre les crochets, ajoute un premier élément : un dictionnaire Python, écrit avec `{}`. Donne-lui deux entrées : `"role": "system"` et `"content": system_prompt`.
3. Garde la ligne suivante : elle ajoute le message utilisateur avec `append`.
4. Enregistre. Arrête l’application avec Ctrl+C dans son terminal, puis relance la même commande.

Les mots entre guillemets sont du texte. `system_prompt`, sans guillemets, utilise la valeur transmise à la fonction.

## 3. Essayer

Dans le navigateur, remplace la consigne par « Réponds en une phrase ». Pose une question, puis ouvre **Qu’a-t-on envoyé à Qwen ?**. Retrouve ta consigne et ta question dans la liste.

Envoie un autre message. Compte les messages envoyés à Qwen : il doit toujours y en avoir deux. La conversation peut rester visible sans être incluse dans la demande suivante.

**Pour vérifier ta compréhension :** suis le trajet d’un message du navigateur à Qwen, puis le retour. Quelle partie ton code a-t-il ajoutée ?

## 4. Vérifier ton travail

Lance cette commande dans un autre terminal :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/check_exercise.py 3
```

### macOS — Terminal

```sh
.venv/bin/python scripts/check_exercise.py 3
```

Si tu vois **Not yet / Pas encore**, lis le message, corrige ce point et réessaie. Le message **Exercice Python réussi** confirme que le contrôle a réussi.

Pour comparer avec le corrigé, arrête l’application puis lance :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 3 --solution
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 3 --solution
```

Tes fichiers restent inchangés. Tu peux aussi lire le corrigé dans `solution/`.

[Suite : labo 4](../lab_4/README.fr.md)
