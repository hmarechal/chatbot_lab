# Labo 2 — Envoyer tes premières questions

[English](README.en.md) · [Tous les labos](../README.fr.md)

Garde le terminal de Qwen ouvert. Dans un second terminal, tu vas lui poser une question sans passer par une page web.

## 1. Lire la demande

Ouvre `lab_2/request.json` avec **Notepad++ sous Windows**, ou ton éditeur de texte habituel sous macOS. **JSON** est un format texte qui organise des valeurs nommées et des listes. Ici, il décrit ce que tu demandes à Qwen.

Dans `messages`, repère les deux rôles :

- `system` : les consignes pour répondre.
- `user` : la question que tu envoies.

Tu verras plus tard un troisième rôle, `assistant`, qui désigne une réponse précédente de Qwen. L’ordre des messages compte.

## 2. Envoyer la demande

Prévois la langue et la longueur de la réponse, puis lance :

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
curl.exe -sS http://127.0.0.1:8080/v1/chat/completions -H "Content-Type: application/json" --data-binary "@lab_2/request.json"
```

### macOS — Terminal

```sh
curl -sS http://127.0.0.1:8080/v1/chat/completions -H "Content-Type: application/json" --data-binary @lab_2/request.json
```

L’adresse indique à curl où envoyer la demande. `127.0.0.1` désigne ton ordinateur ; `8080` est le port de Qwen. `-H` indique que le message est en JSON et `--data-binary` envoie le fichier. L’échange utilise **HTTP**, comme les sites web.

La réponse est aussi en JSON. Repère `choices`, puis `message`, puis `content` : c’est la réponse de Qwen.

## 3. Changer une chose à la fois

Enregistre après chaque modification, puis relance la commande.

1. Remplace la consigne système par « Answer in English, in one sentence. » Est-elle respectée ?
2. Pose une multiplication que tu peux vérifier toi-même. La réponse est-elle correcte ?
3. Essaie `temperature` à `0.2`, puis `1.0`, avec la même question trois fois à chaque réglage. Ce paramètre modifie la sélection des réponses : quelles différences observes-tu ?
4. Dans la commande curl, remplace `request.json` par `without_memory.json`, puis `with_memory.json`. Ouvre les deux fichiers : quel message fournit le nom Pixel ?
5. Retire une virgule de `request.json` et renvoie la demande. Lis l’erreur, puis remets la virgule.

**Avant de continuer :** explique pourquoi une demande précédente n’est pas automatiquement mémorisée et retrouve le message qui permet de répondre à la question sur Pixel. Une réponse convaincante peut être fausse : vérifie la demande et le résultat.

[Suite : labo 3](../lab_3/README.fr.md)
