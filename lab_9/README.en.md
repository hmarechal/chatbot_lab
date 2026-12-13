# Lab 9 — Display the generated images

[Français](README.fr.md) · [All labs](../README.en.md)

You’ll bring the features together in the web page. Memory, thinking and image requests are already connected; your job is to display the image returned by FLUX.

## 1. Start the app

Keep Qwen running and FLUX too. Stop the previous lab’s web app with Ctrl+C in its terminal. Use another terminal to run this lab:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 9
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 9
```

Open http://127.0.0.1:8001 in your browser.

## 2. Complete the code

Open `lab_9/static/exercise.js` in **Notepad++ on Windows**, or your usual text editor on macOS. The function receives `container` (where to display the image), `url` (its address), and `prompt` (its description).

1. Use `document.createElement("a")` to create a link. Set its `href` to `url`.
2. Create an image with `document.createElement("img")`. Set its `src` to `url` and its `alt` to `prompt`. `alt` supplies a text description if the image can’t be seen.
3. Set the image’s `className` to `"chat-image generated-image"` to apply the page’s existing style.
4. Use `append` to put the image inside the link, then the link inside `container`.
5. Set the link’s `target` to `"_blank"` and `rel` to `"noopener"` so it opens separately. Save the file and refresh the page.

You don’t need to restart Python when changing this JavaScript file.

## 3. Try it

Enable **Génération d’images**, ask for a blue robot and open the request panel. Follow the request to Qwen, the request to FLUX and the result sent back to Qwen.

- Click the finished image: it should open at its own address.
- Keep the size at 256×256 and previews off at first. Watch the progress while it generates.
- Try **Annuler** during a reply or an image request, then send another message.
- Try **Nouvelle conversation**. Images already generated remain in `lab_9/outputs`; the conversation memory is cleared.

If you have time, attach an image with the file picker and ask Qwen to describe it. Use PNG, JPEG or WebP, up to 5 MB. This is separate from generating an image: FLUX’s finished image isn’t automatically sent back to Qwen as pixels.

**Check your understanding:** explain the complete journey from your request to the displayed image.

## 4. Check your work

Run this command in another terminal:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/check_exercise.py 9
```

### macOS — Terminal

```sh
.venv/bin/python scripts/check_exercise.py 9
```

If it says **Not yet / Pas encore**, read the message, fix that part and try again. A successful check prints **Exercice Python réussi**. This command checks the Python part; also check the actual image in your browser.

To compare with the completed version, stop the app and run:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/run_lab.py 9 --solution
```

### macOS — Terminal

```sh
.venv/bin/python scripts/run_lab.py 9 --solution
```

This leaves your own files unchanged. You can also read the answer in `solution/`.
