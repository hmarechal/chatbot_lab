# Lab 1 — Start Qwen

[Français](README.fr.md) · [All labs](../README.en.md)

You’ll start Qwen, the model that answers your messages. Complete lab 0 first.

## What you’ll discover

The **model files** contain what Qwen learned during training. A second file, the **vision projector**, lets it also receive images. **llama-server** runs Qwen and waits for requests from other programs. A server can run on your own computer; it doesn’t have to be on the internet.

## 1. Download the model files

In your workshop folder, run:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/download.py qwen
```

### macOS — Terminal

```sh
.venv/bin/python scripts/download.py qwen
```

Wait for the command to finish. You only need to download these files once.

## 2. Start the server

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/start_server.py qwen
```

### macOS — Terminal

```sh
.venv/bin/python scripts/start_server.py qwen
```

Leave this terminal open: closing it stops Qwen. Its address ends in `8080`. This number is the **port**: it identifies which server you’re contacting on your computer.

## 3. Check that it responds

Open a second terminal, then run:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
curl.exe http://127.0.0.1:8080/v1/models
```

### macOS — Terminal

```sh
curl http://127.0.0.1:8080/v1/models
```

You should get a reply containing `qwen-local`. You’ll send your first question in lab 2.

**Before moving on:** explain the difference between downloading model files and starting the server.

[Next: lab 2](../lab_2/README.en.md)
