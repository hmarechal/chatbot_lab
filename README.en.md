# Build your own chatbot

[Français](README.fr.md)

You’ll run an AI model on your computer, connect it to a web page, add conversation memory and thinking, then let it request images from a second model. You’ll change small parts of the code and use the app to see what those changes do.

## Your route

Start with lab 0 and follow the labs in order.

- [Lab 0 — Prepare your computer](lab_0/README.en.md)
- [Lab 1 — Start Qwen](lab_1/README.en.md)
- [Lab 2 — Send your first questions](lab_2/README.en.md)
- [Lab 3 — A web chat](lab_3/README.en.md)
- [Lab 4 — Give the chatbot a memory](lab_4/README.en.md)
- [Lab 5 — Try thinking mode](lab_5/README.en.md)
- [Lab 6 — Start FLUX](lab_6/README.en.md)
- [Lab 7 — Generate your first image](lab_7/README.en.md)
- [Lab 8 — Let Qwen request an image](lab_8/README.en.md)
- [Lab 9 — Display the generated images](lab_9/README.en.md)

## Find your files

On Windows, the workshop lives in `C:\projects\chatbot_lab`. On macOS, use `~/projects/chatbot_lab`. Lab 0 shows you how to copy it there.

Each lab has a folder such as `lab_3`, but **run the commands from the main `chatbot_lab` folder**. The commands below return you to it:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
```

### macOS — Terminal

```sh
cd ~/projects/chatbot_lab
```

On Windows, use **Notepad++**, installed in lab 0, to open and edit the named file. On macOS, use your usual text editor. Keep the extension (`.py`, `.js` or `.json`) and save before trying your change.

## Work through an exercise

1. Start the programs listed in the lab. Keep their terminals open.
2. Predict what will happen, then try it.
3. Change the lines indicated by the instructions. `TODO` comments mark unfinished parts of the code.
4. Check the result in the app or terminal. Use the request panel to see exactly what Qwen received.

Each lab includes the previous exercises’ completed code. If you get stuck, you can still continue with the next lab. A `solution` folder lets you compare your work with a working answer; the lab explains how to run it without replacing your files.

## Keep the right terminals open

Qwen, FLUX and the web app are separate programs. When you need all three, run each in its own terminal. To stop a program, click its terminal and press **Ctrl+C**. Stop the previous lab’s web app before starting the next one.

If a command says it can’t connect, check that the required server is still running. If it says the address is already in use, check whether you already started that program in another terminal.

A model can give an incorrect answer. When comparing results, look at both the messages you sent and the answer you received.
