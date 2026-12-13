# Lab 0 — Prepare your computer

[Français](README.fr.md) · [All labs](../README.en.md)

You’ll install the programs you need and download the workshop files. You don’t need to change any code yet.

## 1. Install the programs

### Windows — PowerShell

- Download [Python 3.13.12 for Windows](https://www.python.org/ftp/python/3.13.12/python-3.13.12-amd64.exe). Run the installer, tick **Add python.exe to PATH**, and keep **pip** and **Python launcher** selected. Python runs the workshop programs.
- Download [Git for Windows](https://github.com/git-for-windows/git/releases/download/v2.56.1.windows.2/Git-2.56.1.2-64-bit.exe). Install it with the default options. Git will copy the workshop from GitHub to your computer.
- Download [Notepad++ 8.9.9](https://notepad-plus-plus.org/downloads/v8.9.9/). Choose the **64-bit (x64) installer** and install it with the default options. You’ll use Notepad++ to read and edit the workshop files.

These installers are for Windows PCs with an Intel or AMD processor. If your computer uses another type, ask for help before installing.

Open **PowerShell** from the Start menu. If it was already open, close it and open it again after installation. A terminal lets you run programs by typing commands. Enter each line below and press Enter:

```powershell
py -3.13 --version
git --version
curl.exe --version
```

Each command should show a version number. `curl.exe` is already included in Windows; you’ll use it to send messages to the AI models.

### macOS — Terminal

Install Python from [python.org](https://www.python.org/downloads/macos/). Open **Terminal** and run:

```sh
python3 --version
git --version
curl --version
```

Use Python 3.12 or newer. If macOS asks you to install its command-line tools when you run `git`, accept the installation, then try again.

## 2. Copy the workshop from GitHub

Run the following commands to copy the workshop to your computer.

### Windows — PowerShell

```powershell
mkdir C:\projects
cd C:\projects
git clone https://github.com/hmarechal/chatbot_lab.git
cd chatbot_lab
```

If `C:\projects` already exists, skip the first line. `mkdir` creates a folder, `cd` moves into it, and `git clone` copies the project. Your lab folders are now inside **`C:\projects\chatbot_lab`**.

### macOS — Terminal

```sh
mkdir -p ~/projects
cd ~/projects
git clone https://github.com/hmarechal/chatbot_lab.git
cd chatbot_lab
```

Your lab folders are now inside `~/projects/chatbot_lab`.

## 3. Prepare Python and download the AI programs

A **virtual environment**, or **venv**, is a folder that keeps this project’s Python libraries together. Create it once, then install the libraries and download the two AI server programs:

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

Wait until the downloads finish. These are the programs that run the models; you’ll download the model files in labs 1 and 6. Allow about 12 GB of free disk space for the workshop downloads, including the models.

## 4. Check your setup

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

You should see `OK`.

On Windows, open **Notepad++** from the Start menu. Use **Ctrl+O** to open a file from `C:\projects\chatbot_lab`, and **Ctrl+S** to save changes. Keep the file’s name and extension unchanged. On macOS, use your usual text editor; Notepad++ is only for Windows.

Whenever you open a new terminal, return to the workshop folder: `cd C:\projects\chatbot_lab` on Windows, or `cd ~/projects/chatbot_lab` on macOS. Run the later commands from there, even when you’re working on a particular lab.

If a download stops, run the same command again. If Windows reports a missing `VCRUNTIME` or `MSVCP` file, install [Microsoft’s support package](https://aka.ms/vs/17/release/vc_redist.x64.exe), then retry. If a Mac server won’t open, ask for help checking whether its downloaded version works with your macOS version.

[Next: lab 1](../lab_1/README.en.md)
