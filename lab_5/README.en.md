# Lab 5 — Try thinking mode

[Français](README.fr.md) · [All labs](../README.en.md)

You’ll add a switch that lets Qwen generate a reasoning text before its final answer. The page displays it in a separate panel.

A **token** is a piece of text, often a word or part of a word. A thinking budget limits the number of tokens available for this reasoning. A larger budget can take more time; it doesn’t guarantee a better answer.

## 1. Start the app

Keep Qwen running. Stop the previous lab’s web app with Ctrl+C in its terminal. Use another terminal to run this lab:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 5
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 5
```

Open http://127.0.0.1:8001 in your browser.

## 2. Complete the code

Open `lab_5/exercise.py` in **Notepad++ on Windows** (or your usual text editor on macOS) and find `configure_thinking`.

1. Replace the fixed `False` after `"enable_thinking"` with `enabled`, the value received from the switch.
2. Add an `if enabled:` condition. Inside it, add `payload["reasoning_budget_tokens"] = budget`. `payload` is the dictionary containing the request you’ll send to Qwen.
3. Save and restart the app.

## 3. Try it

Try this question: “Un livre et un stylo coûtent 11 euros. Le livre coûte 10 euros de plus que le stylo. Combien coûte le stylo ?”

Start a new conversation for each attempt: first with thinking off, then on with a short budget, then a long budget. Compare the answer, the time taken and the request fields. Check the price yourself: it should be €0.50.

After the answer finishes, reopen the thinking panel. With memory enabled, send another message and check the request: previous final answers are included, but the reasoning text is not.

**Check your understanding:** what changed in the request? Did spending more time improve this answer?

## 4. Check your work

Run this command in another terminal:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/check_exercise.py 5
```

### macOS — Terminal

```sh
.venv/bin/python scripts/check_exercise.py 5
```

If it says **Not yet / Pas encore**, read the message, fix that part and try again. A successful check prints **Exercice Python réussi**.

To compare with the completed version, stop the app and run:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 5 --solution
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 5 --solution
```

This leaves your own files unchanged. You can also read the answer in `solution/`.

[Next: lab 6](../lab_6/README.en.md)
