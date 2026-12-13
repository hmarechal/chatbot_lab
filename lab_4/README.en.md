# Lab 4 — Give the chatbot a memory

[Français](README.fr.md) · [All labs](../README.en.md)

You’ll let the app include earlier messages when it asks Qwen a new question. That is how this chatbot’s memory works: the app sends the conversation again.

An **exchange** means your message and Qwen’s completed reply. The app will remember up to six exchanges.

## 1. Start the app

Keep Qwen running. Stop the previous lab’s web app with Ctrl+C in its terminal. Use another terminal to run this lab:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 4
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 4
```

Open http://127.0.0.1:8001 in your browser.

## 2. Complete the code

Open `lab_4/exercise.py` in **Notepad++ on Windows**, or your usual text editor on macOS. In `build_messages`, add your code at the `TODO`, between the system instruction and the new user message.

1. Add a condition using `if memory_enabled:`.
2. Inside that condition, use a `for` loop to go through `history[-6:]`. This means the last six exchanges in `history`.
3. For each exchange, use `messages.extend(exchange)` to add its messages to the list. `extend` adds the items of a list; `append` would add the whole list as a single item.
4. Save and restart the app.

Use four spaces to indent the code inside the condition, then four more for the code inside the loop.

## 3. Try it

1. Click **Nouvelle conversation**, enable **Mémoire**, then send “Mon chat s’appelle Pixel”.
2. Ask “Comment s’appelle mon chat ?” and inspect the request panel. Where does Qwen get the name?
3. Start a new conversation. Repeat the introduction, switch memory off, then ask the same question. Compare the requests.
4. Temporarily change six exchanges to two. Send three exchanges, then another question: which earlier messages are included? Restore six before running the check.

**Check your understanding:** why do messages stay visible when memory is off? How many exchanges are sent when it is on?

## 4. Check your work

Run this command in another terminal:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/check_exercise.py 4
```

### macOS — Terminal

```sh
.venv/bin/python scripts/check_exercise.py 4
```

If it says **Not yet / Pas encore**, read the message, fix that part and try again. A successful check prints **Exercice Python réussi**.

To compare with the completed version, stop the app and run:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 4 --solution
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 4 --solution
```

This leaves your own files unchanged. You can also read the answer in `solution/`.

[Next: lab 5](../lab_5/README.en.md)
