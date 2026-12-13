# Labo 0 — Préparer ton ordinateur

[English](README.en.md) · [Tous les labos](../README.fr.md)

Tu vas installer les programmes nécessaires et récupérer les fichiers de l’atelier. Tu n’as pas encore de code à modifier.

## 1. Installer les programmes

### Windows — PowerShell

- Télécharge [Python 3.13.12 pour Windows](https://www.python.org/ftp/python/3.13.12/python-3.13.12-amd64.exe). Lance l’installateur, coche **Add python.exe to PATH** et garde **pip** et **Python launcher** sélectionnés. Python exécute les programmes de l’atelier.
- Télécharge [Git pour Windows](https://github.com/git-for-windows/git/releases/download/v2.56.1.windows.2/Git-2.56.1.2-64-bit.exe). Garde les options d’installation par défaut. Git copiera l’atelier de GitHub vers ton ordinateur.
- Télécharge [Notepad++ 8.9.9](https://notepad-plus-plus.org/downloads/v8.9.9/). Choisis l’**installateur 64 bits (x64)** et garde les options par défaut. Tu utiliseras Notepad++ pour lire et modifier les fichiers de l’atelier.

Ces installateurs sont prévus pour les PC Windows avec un processeur Intel ou AMD. Si ton ordinateur utilise un autre type de processeur, demande de l’aide avant l’installation.

Ouvre **PowerShell** depuis le menu Démarrer. S’il était déjà ouvert, ferme-le puis rouvre-le après les installations. Un terminal permet de lancer des programmes en tapant des commandes. Saisis chaque ligne puis appuie sur Entrée :

```powershell
py -3.13 --version
git --version
curl.exe --version
```

Chaque commande doit afficher un numéro de version. `curl.exe` est déjà inclus dans Windows ; tu l’utiliseras pour envoyer des messages aux modèles d’IA.

### macOS — Terminal

Installe Python depuis [python.org](https://www.python.org/downloads/macos/). Ouvre **Terminal**, puis lance :

```sh
python3 --version
git --version
curl --version
```

Il faut Python 3.12 ou plus récent. Si macOS propose d’installer ses outils de ligne de commande au lancement de `git`, accepte l’installation puis réessaie.

## 2. Copier l’atelier depuis GitHub

Lance les commandes suivantes pour copier l’atelier sur ton ordinateur.

### Windows — PowerShell

```powershell
mkdir C:\projects
cd C:\projects
git clone https://github.com/hmarechal/chatbot_lab.git
cd chatbot_lab
```

Si `C:\projects` existe déjà, saute la première ligne. `mkdir` crée un dossier, `cd` permet d’y entrer et `git clone` copie le projet. Tes labos se trouvent maintenant dans **`C:\projects\chatbot_lab`**.

### macOS — Terminal

```sh
mkdir -p ~/projects
cd ~/projects
git clone https://github.com/hmarechal/chatbot_lab.git
cd chatbot_lab
```

Tes labos se trouvent maintenant dans `~/projects/chatbot_lab`.

## 3. Préparer Python et télécharger les programmes d’IA

Un **environnement virtuel**, ou **venv**, est un dossier qui rassemble les bibliothèques Python du projet. Crée-le une seule fois, puis installe les bibliothèques et télécharge les deux programmes qui feront fonctionner les modèles :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts/download.py runtimes
```

### macOS — Terminal

```sh
cd ~/projects/chatbot_lab
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/download.py runtimes
```

Attends la fin des téléchargements. Il s’agit des programmes qui exécutent les modèles ; tu récupéreras les fichiers des modèles aux labos 1 et 6. Prévois environ 12 Go d’espace libre pour les téléchargements de l’atelier, modèles compris.

## 4. Vérifier l’installation

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe -c "import fastapi, uvicorn, httpx; print('OK')"
```

### macOS — Terminal

```sh
cd ~/projects/chatbot_lab
.venv/bin/python -c "import fastapi, uvicorn, httpx; print('OK')"
```

Tu dois voir `OK`.

Sous Windows, ouvre **Notepad++** depuis le menu Démarrer. Utilise **Ctrl+O** pour ouvrir un fichier dans `C:\projects\chatbot_lab` et **Ctrl+S** pour enregistrer tes modifications. Garde le nom et l’extension du fichier. Sous macOS, utilise ton éditeur de texte habituel ; Notepad++ est réservé à Windows.

À chaque nouveau terminal, reviens dans le dossier de l’atelier : `cd C:\projects\chatbot_lab` sous Windows ou `cd ~/projects/chatbot_lab` sous macOS. Lance les commandes suivantes depuis ce dossier, même quand tu travailles sur un labo particulier.

Si un téléchargement s’arrête, relance la même commande. Si Windows signale un fichier `VCRUNTIME` ou `MSVCP` manquant, installe le [complément Microsoft](https://aka.ms/vs/17/release/vc_redist.x64.exe), puis réessaie. Si un serveur Mac ne s’ouvre pas, demande de l’aide pour vérifier que sa version fonctionne avec ton macOS.

[Suite : labo 1](../lab_1/README.fr.md)
