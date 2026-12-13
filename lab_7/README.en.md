# Lab 7 — Generate your first image

[Français](README.fr.md) · [All labs](../README.en.md)

You’ll ask FLUX for an image from the terminal. Keep its server running and open another terminal in the workshop folder.

## 1. Choose what to generate

Open `lab_7/request.json` in **Notepad++ on Windows**, or your usual text editor on macOS. Find these settings:

- `prompt`: the description of the image you want.
- `width` and `height`: its size in pixels. Start at 256×256.
- `seed`: the number used to start the generation. Keep it unchanged when comparing two descriptions.
- `sample_steps`: how many steps FLUX uses to build the image. Keep this at `4` for this model.
- `preview`: leave it at `"none"` to avoid extra work while the image is being generated.

## 2. Send the request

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

The command saves the reply in `lab_7/submission.json` and displays it. FLUX hasn’t returned the image yet: it has given you an **id**, the reference number for this generation.

## 3. Follow the generation

Copy the whole `id` value from the reply, without its quotes. Replace `REPLACE_WITH_ID` in the following command with that value:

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

Repeat this last command every few seconds until `status` is `completed`. You’re checking the same generation, so don’t repeat the first request. In `progress`, look at the stage and step count. Even at 4/4 steps, FLUX may still be turning the result into pixels.

The final reply contains a long text called `b64_json`: this is the image encoded as text so it can be sent in JSON. You don’t need to read or copy it.

## 4. Save and open the image

Once `status` is `completed`, run:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
.\.venv\Scripts\python.exe scripts/save_image.py lab_7/result.json lab_7/robot.png
```

### macOS — Terminal

```sh
.venv/bin/python scripts/save_image.py lab_7/result.json lab_7/robot.png
```

Open `robot.png` in the `lab_7` folder with your usual image viewer.

## 5. Compare your results

1. Change the description, save the JSON file, then repeat steps 2–4. What changed in the image?
2. Keep the description and change only `seed`. Compare the two images.
3. Try 128×128 and 256×256 by changing both `width` and `height`. Compare the detail and time taken. Keep `sample_steps` at `4` and `txt_cfg` at `1.0`.

Save images with different names if you want to keep them; otherwise `robot.png` is replaced each time.

**Before moving on:** explain why sending the request and receiving the image are two separate steps. Which command starts a new image, and which only checks progress?

[Next: lab 8](../lab_8/README.en.md)
