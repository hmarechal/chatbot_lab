# Lab 8 — Let Qwen request an image

[Français](README.fr.md) · [All labs](../README.en.md)

You’ll give Qwen a tool called `generate_image`. Qwen can ask to use it, but Python is the program that actually contacts FLUX.

The tool description lists its name and the information it needs: here, a `prompt` describing the image. Qwen receives the result after Python has run the tool, then writes its final reply.

## 1. Start the app

Keep Qwen running and FLUX too. Stop the previous lab’s web app with Ctrl+C in its terminal. Use another terminal to run this lab:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 8
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 8
```

This time you’ll use curl, without a web page.

## 2. Complete the code

Open `lab_8/exercise.py` in **Notepad++ on Windows**, or your usual text editor on macOS. You have two small functions to complete.

1. In `configure_tools`, replace `pass` with a condition: only when `enabled` is true, add these entries to the `payload` dictionary: `"tools"` with `[schema]`, `"tool_choice"` with `"auto"`, and `"parallel_tool_calls"` with `False`. `schema` contains the tool description. `auto` lets Qwen choose whether to use it.
2. In `allowed_tool`, replace `False` with a condition that requires both `enabled` and `name == "generate_image"`. Use `and` to combine the two conditions.
3. Save and restart the app.

The rest of the code already knows how to contact FLUX and return the result to Qwen.

## 3. Try it

Run the three requests below from another terminal. The first asks for an image; the second asks a maths question; the third asks for an image with the tool disabled.

The output arrives as JSON messages, one per line. Find the messages marked `request`: which are sent to Qwen and which to FLUX? After image generation, find the `tool_call_id` that connects the tool’s result to Qwen’s request.

For the maths question, Qwen should answer directly. With the tool disabled, no image should be generated, even if Qwen writes that it could make one.

**Check your understanding:** who decides to request an image, and which program actually starts the generation?

### Ask for an image

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
curl.exe -N http://127.0.0.1:8001/api/chat -H "Content-Type: application/json" --data-binary "@lab_8/image_request.json"
```

### macOS — Terminal

```sh
curl -N http://127.0.0.1:8001/api/chat -H "Content-Type: application/json" --data-binary @lab_8/image_request.json
```

### Ask a maths question

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
curl.exe -N http://127.0.0.1:8001/api/chat -H "Content-Type: application/json" --data-binary "@lab_8/text_request.json"
```

### macOS — Terminal

```sh
curl -N http://127.0.0.1:8001/api/chat -H "Content-Type: application/json" --data-binary @lab_8/text_request.json
```

### Disable image generation

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
curl.exe -N http://127.0.0.1:8001/api/chat -H "Content-Type: application/json" --data-binary "@lab_8/disabled_request.json"
```

### macOS — Terminal

```sh
curl -N http://127.0.0.1:8001/api/chat -H "Content-Type: application/json" --data-binary @lab_8/disabled_request.json
```

## 4. Check your work

Run this command in another terminal:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/check_exercise.py 8
```

### macOS — Terminal

```sh
.venv/bin/python scripts/check_exercise.py 8
```

If it says **Not yet / Pas encore**, read the message, fix that part and try again. A successful check prints **Exercice Python réussi**.

To compare with the completed version, stop the app and run:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 8 --solution
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 8 --solution
```

This leaves your own files unchanged. You can also read the answer in `solution/`.

[Next: lab 9](../lab_9/README.en.md)
