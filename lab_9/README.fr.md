# Labo 9 — Afficher les images générées

[English](README.en.md) · [Tous les labos](../README.fr.md)

Tu vas réunir les fonctions dans la page web. Mémoire, réflexion et demandes d’images sont déjà reliées ; ton rôle est d’afficher l’image renvoyée par FLUX.

## 1. Démarrer l’application

Garde Qwen ouvert ainsi que FLUX. Arrête l’application web du labo précédent avec Ctrl+C dans son terminal. Utilise un autre terminal pour ce labo :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 9
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 9
```

Ouvre http://127.0.0.1:8001 dans ton navigateur.

## 2. Compléter le code

Ouvre `lab_9/static/exercise.js` avec **Notepad++ sous Windows**, ou ton éditeur de texte habituel sous macOS. La fonction reçoit `container` (l’endroit où afficher l’image), `url` (son adresse) et `prompt` (sa description).

1. Utilise `document.createElement("a")` pour créer un lien. Donne à son `href` la valeur `url`.
2. Crée une image avec `document.createElement("img")`. Donne à son `src` la valeur `url` et à son `alt` la valeur `prompt`. `alt` fournit une description texte si l’image ne peut pas être vue.
3. Mets `"chat-image generated-image"` dans le `className` de l’image pour appliquer le style existant.
4. Utilise `append` pour placer l’image dans le lien, puis le lien dans `container`.
5. Mets `"_blank"` dans le `target` du lien et `"noopener"` dans son `rel` pour l’ouvrir séparément. Enregistre et recharge la page.

Tu n’as pas besoin de redémarrer Python quand tu modifies ce fichier JavaScript.

## 3. Essayer

Active **Génération d’images**, demande un robot bleu et ouvre le panneau de requêtes. Suis la demande à Qwen, celle à FLUX et le résultat renvoyé à Qwen.

- Clique sur l’image terminée : elle doit s’ouvrir à sa propre adresse.
- Garde d’abord la taille 256×256 et les aperçus désactivés. Observe le progrès pendant la génération.
- Essaie **Annuler** pendant une réponse ou une génération, puis envoie un autre message.
- Essaie **Nouvelle conversation**. Les images créées restent dans `lab_9/outputs` ; la mémoire de conversation est vidée.

S’il te reste du temps, joins une image avec le sélecteur de fichier et demande à Qwen de la décrire. Utilise PNG, JPEG ou WebP, avec 5 Mo maximum. C’est différent de la génération : l’image terminée de FLUX n’est pas automatiquement renvoyée à Qwen sous forme de pixels.

**Pour vérifier ta compréhension :** explique le trajet complet entre ta demande et l’image affichée.

## 4. Vérifier ton travail

Lance cette commande dans un autre terminal :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/check_exercise.py 9
```

### macOS — Terminal

```sh
.venv/bin/python scripts/check_exercise.py 9
```

Si tu vois **Not yet / Pas encore**, lis le message, corrige ce point et réessaie. Le message **Exercice Python réussi** confirme que le contrôle a réussi. Cette commande vérifie la partie Python ; vérifie aussi l’image dans ton navigateur.

Pour comparer avec le corrigé, arrête l’application puis lance :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 9 --solution
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 9 --solution
```

Tes fichiers restent inchangés. Tu peux aussi lire le corrigé dans `solution/`.
