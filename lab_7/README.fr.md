# Labo 7 — Générer ta première image

[English](README.en.md) · [Tous les labos](../README.fr.md)

Tu vas demander une image à FLUX depuis le terminal. Garde son serveur ouvert et utilise un autre terminal dans le dossier de l’atelier.

## 1. Choisir quoi générer

Ouvre `lab_7/request.json` avec **Notepad++ sous Windows** (ou ton éditeur de texte habituel sous macOS) et repère ces réglages :

- `prompt` : la description de l’image souhaitée.
- `width` et `height` : sa taille en pixels. Commence à 256×256.
- `seed` : le nombre utilisé au départ de la génération, appelé graine. Garde-le identique quand tu compares deux descriptions.
- `sample_steps` : le nombre d’étapes utilisées par FLUX pour construire l’image. Garde `4` pour ce modèle.
- `preview` : laisse `"none"` pour éviter des calculs supplémentaires pendant la génération.

## 2. Envoyer la demande

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
curl.exe -sS http://127.0.0.1:1234/sdcpp/v1/img_gen -H "Content-Type: application/json" --data-binary "@lab_7/request.json" -o lab_7/submission.json
cat lab_7/submission.json
```

### macOS — Terminal

```sh
curl -sS http://127.0.0.1:1234/sdcpp/v1/img_gen -H "Content-Type: application/json" --data-binary @lab_7/request.json -o lab_7/submission.json
cat lab_7/submission.json
```

La commande enregistre la réponse dans `lab_7/submission.json` puis l’affiche. FLUX n’a pas encore renvoyé l’image : il t’a donné un **id**, l’identifiant de cette génération.

## 3. Suivre la génération

Copie la valeur complète de `id`, sans les guillemets. Remplace `REPLACE_WITH_ID` par cette valeur dans la commande suivante :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
curl.exe -sS http://127.0.0.1:1234/sdcpp/v1/jobs/REPLACE_WITH_ID -o lab_7/result.json
cat lab_7/result.json
```

### macOS — Terminal

```sh
curl -sS http://127.0.0.1:1234/sdcpp/v1/jobs/REPLACE_WITH_ID -o lab_7/result.json
cat lab_7/result.json
```

Relance cette dernière commande toutes les quelques secondes jusqu’à voir `status` à `completed`. Tu suis la même génération : ne renvoie pas la première demande. Dans `progress`, observe l’étape et le compteur. Même à 4/4, FLUX peut encore être en train de transformer son résultat en pixels.

La réponse finale contient un long texte appelé `b64_json` : c’est l’image représentée en texte pour être transmise dans du JSON. Tu n’as pas besoin de le lire ni de le copier.

## 4. Enregistrer et ouvrir l’image

Une fois `status` à `completed`, lance :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/save_image.py lab_7/result.json lab_7/robot.png
```

### macOS — Terminal

```sh
.venv/bin/python scripts/save_image.py lab_7/result.json lab_7/robot.png
```

Ouvre `robot.png` dans le dossier `lab_7` avec ta visionneuse habituelle.

## 5. Comparer les résultats

1. Change la description, enregistre le JSON, puis refais les étapes 2 à 4. Qu’est-ce qui change dans l’image ?
2. Garde la description et change seulement `seed`. Compare les deux images.
3. Essaie 128×128 puis 256×256 en changeant à la fois `width` et `height`. Compare les détails et la durée. Garde `sample_steps` à `4` et `txt_cfg` à `1.0`.

Utilise des noms différents pour conserver tes images ; sinon `robot.png` est remplacé à chaque fois.

**Avant de continuer :** explique pourquoi l’envoi de la demande et la réception de l’image sont deux étapes différentes. Quelle commande démarre une image et laquelle consulte simplement le progrès ?

[Suite : labo 8](../lab_8/README.fr.md)
