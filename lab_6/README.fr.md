# Labo 6 — Démarrer FLUX

[English](README.en.md) · [Tous les labos](../README.fr.md)

Tu vas démarrer FLUX, le modèle qui génère des images. Tu le relieras à Qwen plus tard.

## Ce que tu vas découvrir

FLUX utilise trois éléments : un **encodeur de texte** lit la description, le **modèle de diffusion** construit l’image et un **VAE** transforme le résultat en pixels. La commande de téléchargement récupère les trois fichiers. **sd-server** les fait fonctionner et reçoit les demandes d’images.

## 1. Télécharger les fichiers du modèle

Depuis le dossier de l’atelier, lance :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/download.py flux
```

### macOS — Terminal

```sh
.venv/bin/python scripts/download.py flux
```

Attends la fin de la commande. Un seul téléchargement suffit.

## 2. Démarrer le serveur

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/start_server.py flux
```

### macOS — Terminal

```sh
.venv/bin/python scripts/start_server.py flux
```

Garde ce terminal ouvert : le fermer arrête FLUX. Son adresse se termine par `1234`. Ce numéro est le **port** : il indique quel serveur tu contactes sur ton ordinateur.

## 3. Vérifier qu’il répond

Ouvre un second terminal, puis lance :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
curl.exe http://127.0.0.1:1234/sdcpp/v1/models/status
```

### macOS — Terminal

```sh
curl http://127.0.0.1:1234/sdcpp/v1/models/status
```

Cherche `"state":"configured"`. FLUX sait quels fichiers utiliser. La première demande d’image peut prendre plus de temps pendant leur chargement.

**Avant de continuer :** retrouve les trois éléments qui transforment ta description en image.

[Suite : labo 7](../lab_7/README.fr.md)
