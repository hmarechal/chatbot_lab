# Labo 4 — Donner une mémoire au chatbot

[English](README.en.md) · [Tous les labos](../README.fr.md)

Tu vas permettre à l’application de joindre les anciens messages à une nouvelle question. C’est ainsi que fonctionne la mémoire de ce chatbot : l’application renvoie la conversation.

Un **échange** correspond à ton message et à la réponse terminée de Qwen. L’application retiendra au maximum six échanges.

## 1. Démarrer l’application

Garde Qwen ouvert. Arrête l’application web du labo précédent avec Ctrl+C dans son terminal. Utilise un autre terminal pour ce labo :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 4
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 4
```

Ouvre http://127.0.0.1:8001 dans ton navigateur.

## 2. Compléter le code

Ouvre `lab_4/exercise.py` avec **Notepad++ sous Windows**, ou ton éditeur de texte habituel sous macOS. Dans `build_messages`, ajoute ton code au `TODO`, entre la consigne système et le nouveau message utilisateur.

1. Ajoute une condition avec `if memory_enabled:`.
2. Dans cette condition, utilise une boucle `for` pour parcourir `history[-6:]`. Cela désigne les six derniers échanges de `history`.
3. Pour chaque échange, utilise `messages.extend(exchange)` afin d’ajouter ses messages à la liste. `extend` ajoute les éléments d’une liste ; `append` ajouterait toute la liste comme un seul élément.
4. Enregistre et redémarre l’application.

Décale le code de quatre espaces dans la condition, puis de quatre espaces supplémentaires dans la boucle.

## 3. Essayer

1. Clique sur **Nouvelle conversation**, active **Mémoire**, puis envoie « Mon chat s’appelle Pixel ».
2. Demande « Comment s’appelle mon chat ? » et regarde la requête. Où Qwen retrouve-t-il le nom ?
3. Recommence une nouvelle conversation. Répète la présentation, coupe la mémoire, puis pose la même question. Compare les demandes.
4. Remplace provisoirement six échanges par deux. Envoie trois échanges, puis une autre question : quels anciens messages sont joints ? Remets six avant le contrôle.

**Pour vérifier ta compréhension :** pourquoi le fil reste-t-il visible sans mémoire ? Combien d’échanges sont renvoyés avec la mémoire ?

## 4. Vérifier ton travail

Lance cette commande dans un autre terminal :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/check_exercise.py 4
```

### macOS — Terminal

```sh
.venv/bin/python scripts/check_exercise.py 4
```

Si tu vois **Not yet / Pas encore**, lis le message, corrige ce point et réessaie. Le message **Exercice Python réussi** confirme que le contrôle a réussi.

Pour comparer avec le corrigé, arrête l’application puis lance :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 4 --solution
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 4 --solution
```

Tes fichiers restent inchangés. Tu peux aussi lire le corrigé dans `solution/`.

[Suite : labo 5](../lab_5/README.fr.md)
