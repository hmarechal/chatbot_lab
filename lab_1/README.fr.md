# Labo 1 — Démarrer Qwen

[English](README.en.md) · [Tous les labos](../README.fr.md)

Tu vas démarrer Qwen, le modèle qui répond à tes messages. Termine d’abord le labo 0.

## Ce que tu vas découvrir

Les **fichiers du modèle** contiennent ce que Qwen a appris pendant son entraînement. Un second fichier, le **projecteur de vision**, lui permet aussi de recevoir des images. **llama-server** fait fonctionner Qwen et attend les demandes des autres programmes. Un serveur peut tourner sur ton ordinateur ; il n’est pas forcément sur internet.

## 1. Télécharger les fichiers du modèle

Depuis le dossier de l’atelier, lance :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/download.py qwen
```

### macOS — Terminal

```sh
.venv/bin/python scripts/download.py qwen
```

Attends la fin de la commande. Un seul téléchargement suffit.

## 2. Démarrer le serveur

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/start_server.py qwen
```

### macOS — Terminal

```sh
.venv/bin/python scripts/start_server.py qwen
```

Garde ce terminal ouvert : le fermer arrête Qwen. Son adresse se termine par `8080`. Ce numéro est le **port** : il indique quel serveur tu contactes sur ton ordinateur.

## 3. Vérifier qu’il répond

Ouvre un second terminal, puis lance :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
curl.exe http://127.0.0.1:8080/v1/models
```

### macOS — Terminal

```sh
curl http://127.0.0.1:8080/v1/models
```

La réponse doit contenir `qwen-local`. Tu enverras ta première question au labo 2.

**Avant de continuer :** explique la différence entre télécharger les fichiers du modèle et démarrer le serveur.

[Suite : labo 2](../lab_2/README.fr.md)
