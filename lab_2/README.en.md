# Lab 2 — Send your first questions

[Français](README.fr.md) · [All labs](../README.en.md)

Keep Qwen’s terminal open. In a second terminal, you’ll send it a question without using a web page.

## 1. Read the request

Open `lab_2/request.json` in **Notepad++ on Windows**, or your usual text editor on macOS. **JSON** is a text format for named values and lists. Here, it describes what you’re asking Qwen to do.

In `messages`, find these two roles:

- `system`: instructions for how to answer.
- `user`: the question you’re sending.

`assistant` is a third role you’ll see later: it marks a previous answer from Qwen. The order of messages matters.

## 2. Send it

Predict the language and length of the answer, then run:

### Windows — PowerShell

```powershell
cd C:\projects\chatbot_lab
curl.exe -sS http://127.0.0.1:8080/v1/chat/completions -H "Content-Type: application/json" --data-binary "@lab_2/request.json"
```

### macOS — Terminal

```sh
curl -sS http://127.0.0.1:8080/v1/chat/completions -H "Content-Type: application/json" --data-binary @lab_2/request.json
```

The address tells curl where to send the request. `127.0.0.1` means your own computer; `8080` is Qwen’s port. `-H` tells the server the message is JSON, and `--data-binary` sends the file. This exchange uses **HTTP**, the same communication method used by websites.

The reply is also JSON. Find `choices`, then `message`, then `content`: that is Qwen’s answer.

## 3. Change one thing at a time

Save the file after each edit and run the command again.

1. Change the system instruction to “Answer in English, in one sentence.” Does the reply follow it?
2. Ask a multiplication you can check yourself. Is the answer correct?
3. Try `temperature` at `0.2`, then `1.0`, with the same question three times each. This setting changes how answers are selected; what differences do you observe?
4. In the curl command, replace `request.json` with `without_memory.json`, then `with_memory.json`. Open both files: which message supplies the name Pixel?
5. Remove a comma from `request.json` and resend it. Read the error, then put the comma back.

**Before moving on:** explain why a previous request isn’t automatically remembered, and point to the message that lets Qwen answer the Pixel question. A convincing answer can still be wrong: check the request and the result.

[Next: lab 3](../lab_3/README.en.md)
