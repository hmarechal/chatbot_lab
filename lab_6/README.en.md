# Lab 6 — Start FLUX

[Français](README.fr.md) · [All labs](../README.en.md)

You’ll start FLUX, the model that generates images. You’ll connect it to Qwen later.

## What you’ll discover

FLUX uses three parts: a **text encoder** reads the description, the **diffusion model** builds the image, and a **VAE** turns its result into image pixels. The download command gets all three files. **sd-server** runs them and accepts image requests.

## 1. Download the model files

In your workshop folder, run:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/download.py flux
```

### macOS — Terminal

```sh
.venv/bin/python scripts/download.py flux
```

Wait for the command to finish. You only need to download these files once.

## 2. Start the server

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/start_server.py flux
```

### macOS — Terminal

```sh
.venv/bin/python scripts/start_server.py flux
```

Leave this terminal open: closing it stops FLUX. Its address ends in `1234`. This number is the **port**: it identifies which server you’re contacting on your computer.

## 3. Check that it responds

Open a second terminal, then run:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
curl.exe http://127.0.0.1:1234/sdcpp/v1/models/status
```

### macOS — Terminal

```sh
curl http://127.0.0.1:1234/sdcpp/v1/models/status
```

Look for `"state":"configured"`. FLUX knows which model files to use. The first image request may take longer while it loads them.

**Before moving on:** name the three parts used to turn your description into an image.

[Next: lab 7](../lab_7/README.en.md)
