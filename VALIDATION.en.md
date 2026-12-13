# Validation notes

[Français](VALIDATION.fr.md) · [Workshop](README.en.md)

Verified on 13 December 2026, macOS 26.7.3, Apple M4 Pro, Python 3.13 in the workshop's own `.venv`. The existing `chatbot/` source and Conda environment were not modified.

## Windows first

- Downloaded the official Windows x64 CPU archives pinned in `runtime_manifest.json` and verified their SHA-256 hashes.
- Confirmed that both `llama-server.exe` and `sd-server.exe`, with their packaged runtime files, are extracted by the workshop downloader.
- Windows execution, DLL requirements and FLUX timing have **not** been tested here. Run lab 0, lab 2 and lab 7 on the actual laptop before the workshop. CPU preference for llama.cpp follows the user's prior Windows test.

## macOS second

- Created a fresh venv without Conda and installed the pinned requirements.
- Downloaded, checked and launched the pinned prebuilt Apple Silicon Qwen and FLUX servers.
- Verified the lab 2 HTTP request: Qwen returned `42` for 6×7.
- Verified thinking enabled with a 256-token budget: separate `reasoning_content` and final answer, including 17×19 = 323.
- Verified the full lab 9 tool loop: Qwen tool call → native FLUX HTTP job → real PNG → tool result → Qwen confirmation. 256×256, four steps, previews off. Observed total ~14 seconds on this Mac, not a Windows estimate.
- Retrieved the generated `/outputs/...png` with HTTP 200 and visually inspected the blue robot image.
- Verified 128×128 native generation completes and a separate native cancellation reaches `cancelled`.
- Verified cancellation through the final web backend: the interrupted turn is excluded from history, and the following text request succeeds.
- Browser automation was unavailable. HTML asset URLs and rendering/image DOM logic were tested automatically; a manual browser layout check remains advisable.

## Automated checks

25 Python checks cover solutions, intentional starter gaps, web assets/session cookies, memory, reasoning flags, streamed tool-call assembly, tool validation/permissions, complete exchange retention, PNG URLs, cancellation and bilingual documentation.

7 optional instructor JavaScript checks cover local bold/math rendering, HTML/image markup safety, the completed image-display exercise, and all four web stages: progressive controls, streaming, image display and conversation reset. Node is not an application dependency.

The development test stack emits an upstream Starlette HTTPX deprecation warning; the checks pass. Model assertions use simulated responses; live model outputs are checked separately as listed above. Diffusion-preview transport is implemented using the native latest-frame API, but live preview-enabled generation was not benchmarked. Initial step-0 noise is not exposed by this API.

## Interface consistency

All four web snapshots (labs 3, 4, 5 and 9) now use the original `chatbot/static/style.css` unchanged, with its layout, settings card, bubbles and image/thinking presentation. Controls are absent until the corresponding lab introduces them. The served lab 9 HTML, stylesheet and image exercise were checked over HTTP on port 8001. CPU-friendly image defaults are retained.
