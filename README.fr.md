# Construis ton chatbot

[English](README.en.md)

Tu vas faire fonctionner un modèle d’IA sur ton ordinateur, le relier à une page web, lui ajouter une mémoire et un mode réflexion, puis lui permettre de demander des images à un second modèle. Tu modifieras de petites parties du code et tu observeras ce que ces changements produisent.

## Ton parcours

Commence par le labo 0, puis suis les labos dans l’ordre.

- [Labo 0 — Préparer ton ordinateur](lab_0/README.fr.md)
- [Labo 1 — Démarrer Qwen](lab_1/README.fr.md)
- [Labo 2 — Envoyer tes premières questions](lab_2/README.fr.md)
- [Labo 3 — Un chat dans le navigateur](lab_3/README.fr.md)
- [Labo 4 — Donner une mémoire au chatbot](lab_4/README.fr.md)
- [Labo 5 — Essayer le mode réflexion](lab_5/README.fr.md)
- [Labo 6 — Démarrer FLUX](lab_6/README.fr.md)
- [Labo 7 — Générer ta première image](lab_7/README.fr.md)
- [Labo 8 — Laisser Qwen demander une image](lab_8/README.fr.md)
- [Labo 9 — Afficher les images générées](lab_9/README.fr.md)

## Retrouver tes fichiers

Sous Windows, l’atelier se trouve dans `C:\projects\chatbot_lab`. Sous macOS, utilise `~/projects/chatbot_lab`. Le labo 0 t’explique comment le copier à cet endroit.

Chaque labo a son dossier, par exemple `lab_3`, mais **lance les commandes depuis le dossier principal `chatbot_lab`**. Ces commandes permettent d’y revenir :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
```

### macOS — Terminal

```sh
cd ~/projects/chatbot_lab
```

Sous Windows, utilise **Notepad++**, installé au labo 0, pour ouvrir et modifier le fichier indiqué. Sous macOS, utilise ton éditeur de texte habituel. Garde l’extension (`.py`, `.js` ou `.json`) et enregistre avant d’essayer ton changement.

## Réaliser un exercice

1. Démarre les programmes indiqués dans le labo. Garde leurs terminaux ouverts.
2. Prévois ce qui va se passer, puis essaie.
3. Modifie les lignes indiquées. Les commentaires `TODO` signalent les parties à compléter.
4. Vérifie le résultat dans l’application ou le terminal. Le panneau de requête montre exactement ce que Qwen a reçu.

Chaque labo inclut le code terminé des exercices précédents. Si tu bloques, tu peux donc continuer avec le labo suivant. Un dossier `solution` te permet de comparer ton travail à un corrigé ; chaque fiche explique comment le lancer sans remplacer tes fichiers.

## Garder les bons terminaux ouverts

Qwen, FLUX et l’application web sont des programmes séparés. Quand tu as besoin des trois, lance chacun dans son terminal. Pour arrêter un programme, clique dans son terminal et appuie sur **Ctrl+C**. Arrête l’application web du labo précédent avant de démarrer la suivante.

Si une commande n’arrive pas à se connecter, vérifie que le serveur nécessaire fonctionne toujours. Si l’adresse est déjà utilisée, regarde si tu as déjà lancé ce programme dans un autre terminal.

Un modèle peut donner une réponse fausse. Pour comparer les résultats, regarde à la fois les messages envoyés et la réponse reçue.
