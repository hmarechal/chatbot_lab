# Lab 3 — A web chat

[Français](README.fr.md) · [All labs](../README.en.md)

You’ll connect the web page to Qwen and choose which messages it receives.

The page sends your message to a Python program built with **FastAPI**. That program forwards a request to Qwen and brings the answer back. You’ll change the part that prepares the message list.

## 1. Start the app

Keep Qwen running. Stop the previous lab’s web app with Ctrl+C in its terminal. Use another terminal to run this lab:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 3
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 3
```

Open http://127.0.0.1:8001 in your browser.

## 2. Complete the code

Open `lab_3/exercise.py` in **Notepad++ on Windows** (or your usual text editor on macOS) and find `build_messages`. This function prepares the list sent to Qwen.

1. Find `messages = []`: `[]` is an empty list.
2. Add a first item between the brackets: a Python dictionary, written with `{}`. Give it two entries: `"role": "system"` and `"content": system_prompt`.
3. Leave the next line in place: it adds the user’s message with `append`.
4. Save the file. Stop the app with Ctrl+C in its terminal and start it again with the same command.

The words in quotes are text. `system_prompt`, without quotes, uses the value passed into the function.

## 3. Try it

In the browser, change the system instruction to “Réponds en une phrase”. Send a question, then open **Qu’a-t-on envoyé à Qwen ?**. Find your instruction and your question in the message list.

Send another message. Count the messages sent to Qwen: there should still be only two. The conversation can remain visible on screen without being included in the next request.

**Check your understanding:** follow one message from the browser to Qwen and back. Which part did your code add?

## 4. Check your work

Run this command in another terminal:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/check_exercise.py 3
```

### macOS — Terminal

```sh
.venv/bin/python scripts/check_exercise.py 3
```

If it says **Not yet / Pas encore**, read the message, fix that part and try again. A successful check prints **Exercice Python réussi**.

To compare with the completed version, stop the app and run:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 3 --solution
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 3 --solution
```

This leaves your own files unchanged. You can also read the answer in `solution/`.

[Next: lab 4](../lab_4/README.en.md)
