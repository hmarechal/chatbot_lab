# Instructor guide

[Français](TEACHING.fr.md) · [Workshop](README.en.md)

## Preparation

**Windows first:** install Python, Git and the optional Microsoft runtime as described in lab 0. Students create `C:\projects`, then clone the standalone repository into `C:\projects\chatbot_lab`. Every PowerShell terminal starts with `cd C:\projects\chatbot_lab`. Download/extract the pinned CPU binaries and fetch all models before the session. Run both servers on the actual student laptop. CPU-only llama.cpp was selected following the user's Windows measurements; FLUX speed still needs measurement on that machine. Start at 256×256 with previews off; compare 128×128 if necessary. Keep the four-step distilled model settings.

**macOS second:** use Python and the Apple Silicon runtime profile. The supplied Mac profile uses Metal, not a Windows CPU performance simulation. Check the macOS requirement of the selected archive. If you already have compatible executables, use `scripts/start_server.py qwen --binary PATH` and the equivalent `flux` command. No compiler is needed when compatible binaries are available.

Use three terminals: Qwen (8080), FLUX (1234), then the current lab app (8001). FLUX can be left stopped until lab 6. One shared venv is enough. Start all commands from `chatbot_lab`. Use the environment's Python directly, without activation. Avoid downloading multiple copies of the weights; `--reuse` verifies and links existing files.

## Teaching pattern

For every non-setup lab: predict, run, inspect the exact payload, make a small edit, then explain the observation. Let students work in pairs: one drives, one explains. Swap roles. No Python or JavaScript prerequisites beyond reading a list, dictionary, boolean condition, loop and function argument are assumed.

The editable surface is deliberately small:

| Lab | Edit | Key idea |
|---|---|---|
| 2 | JSON files | Roles, sampling, explicit context |
| 3 | `exercise.py` | System + current user message |
| 4 | `exercise.py` | Conditional replay of complete exchanges |
| 5 | `exercise.py` | Boolean request option and token budget |
| 7 | JSON file | Prompt, seed, resolution, asynchronous jobs |
| 8 | `exercise.py` | Conditional tool declaration and allowlisted dispatch |
| 9 | `static/exercise.js` | Present the returned image URL |

Labs 0/1/6 are setup activities. Do not turn compilation or driver configuration into a student coding requirement. Each snapshot includes the previous exercises' answers, so groups can progress independently. The `solution/` folder and launcher `--solution` option allow demonstrations without overwriting student files.

The FastAPI routes, HTTP streaming decoder, tool argument assembly/validation, native FLUX polling, cancellation, browser DOM plumbing and rendering are supplied infrastructure. Explain their boundaries using `app.py` and `image_tool.py`; do not require students to reimplement them. The native server supports other APIs, but these labs consistently use `/sdcpp/v1/img_gen` and its job endpoint for FLUX.

## Evidence of understanding

Ask students to point to evidence in JSON, not only the answer: Where is the system instruction? Which message contains Pixel? What disappeared when memory was disabled? Which field enabled thinking? Who executed the tool? How is its result tied to the original call? Why can sampling be finished while the image is still decoding?

Memory is six exchanges, not infinite context. Tool exchanges have more than two messages and must stay whole. Thinking text is not replayed. Generated-image pixels are not automatically included in Qwen's next context. No persistent chat database, retrieval system or agent framework is introduced.

## Troubleshooting

- Connection refused: check the right server terminal and port; a web app does not start either model server automatically.
- Port occupied: stop your previous lab app. For inference servers, `--port` overrides the default. Set the matching `QWEN_URL` / `FLUX_URL` in the app's terminal.
- Windows missing DLL: extract the entire archive and install the Microsoft runtime if required. Choose CPU x64, not CUDA or Vulkan.
- macOS incompatible executable: check the archive's OS/architecture requirements; use a compatible `--binary` override.
- FLUX HTTP 404/unsupported endpoint: confirm that sd-server is the pinned release or a compatible recent build, not sd-cli or another image server.
- Exercise check says “Not yet”: expected until its TODO is implemented. It identifies the missing learning goal.
- Model answered incorrectly: inspect inputs, then verify the answer independently. A model's wording is not a deterministic test oracle.
- No tool call: ensure the image-generation switch is enabled, use the lab 8 image request, and inspect the declared schema. Tool selection is model-generated, not a keyword detector.
- Long image generation: lower resolution, keep previews off, or have the teacher provide a FLUX HTTP server reachable by the laptops. Network configuration is an instructor task.
- Cancel requested: wait for the native job's terminal state before retrying. A busy kernel may need time to reach a cancellation checkpoint.

## Instructor checks

Install `requirements-dev.txt`, then run the venv's Python with `-m pytest tests -q`. Optionally, if Node.js already exists on the instructor machine, `node --test tests/rendering.cjs` checks rendering and the image exercise. Node is not needed by students or the web app.

See [validation notes](VALIDATION.en.md) for verification limits.
