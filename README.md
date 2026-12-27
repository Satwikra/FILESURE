# CIN & LLPIN Checker

[Open the live checker](https://filesure-cin-checker-liard.vercel.app/)

Choose **Open checker**, or paste directly on the home screen. Use one Indian company or LLP identifier per line. Check all entries at once, filter failures and use **Fix line** to select an original entry. The CSV export includes every row, even when a filter is active.

**Scope** — A valid result means the identifier fits the supported format and reference mappings. No live MCA lookup is performed. This cannot confirm existence, active status or current exchange listing. See [rules and sources](SOURCES.md).

## Quick start on Windows 10 or 11

1. Install [Python 3.12](https://www.python.org/downloads/windows/) with the Python launcher or PATH option.
2. Extract the complete ZIP into a writable folder. Double-click **Start-Windows.bat** inside that folder. The first run needs internet for pip.
3. The script creates a local virtual environment and launches Waitress. Open http://127.0.0.1:5050 if the browser does not open automatically. Press Ctrl+C in the terminal to stop it.

Manual setup in PowerShell from the folder containing app.py

    py -3.12 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe run.py

On macOS or Linux, use python3 -m venv .venv and .venv/bin/python for the last two commands. No API keys, npm build or database setup are required to run the app.

## Quick check

Click **Try example** (inside the menu on mobile), then **Check identifiers**. Expect four valid formats and one invalid entry. Select **Invalid**, click **Fix line 5** and replace the letter O in ABC-12O4 with zero. Press Ctrl+Enter. All five should pass. Refreshing clears results.

## How one entry moves through the app

1. Flask serves templates/index.html. It contains all interface code, icons, both fonts and a still frame. The decorative video streams from the CloudFront URL in the design brief. It can be paused, and the checker works if the video fails to load. Reduced motion disables autoplay and the entrance animation.
2. The browser sends a same-origin JSON request to POST /api/validate. An offset counts the physical lines in earlier chunks. Blank lines retain their positions. Editing the input cancels the old request.
3. app.py checks payload type and size. checker/validation.py normalizes ASCII case, classifies each candidate and checks each field. The state and company type dictionaries in checker/reference.py are small enough to load once. Their contents are versioned with the code.
4. For L17110MH1973PLC019786 the six slices are L, 17110, MH, 1973, PLC, 019786. The response describes a listed public limited company in Maharashtra incorporated in 1973. String fields preserve leading zeros.
5. The browser renders 50 rows at a time. Text is inserted with textContent. CSV export quotes fields and prefixes common spreadsheet formula markers. Invalid entries receive a list of errors and no inferred company facts.

The application sends data to the Python service for checking. It has no input database, tracking script, browser history store or request-body logging. The hosting platform can still process ordinary request metadata.

## API

GET /api/health returns {"status":"ok"}.

POST /api/validate expects application/json. Example body

    {"input":"L17110MH1973PLC019786\nAAA-1234\nABC-12O4","offset":0}

Expect HTTP 200 with summary.total = 3, summary.valid = 2 and summary.invalid = 1. Each result carries line, identifier, kind, valid, data and errors. The third row identifies position 7. Numeric positions are one-based within the trimmed identifier. The optional offset defaults to 0. Empty input yields zero rows. Malformed payloads return 400 and excessive requests return 413.

The web page accepts up to 20,000 physical lines and 2 million UTF-16 code units, including spaces and line breaks. It sends sequential requests of up to 500 lines and 256 KiB encoded JSON each. A single oversized line must be shortened. No partial results are shown if a request fails. Records longer than 128 characters receive a length error. Large pastes use direct text replacement for speed, which can bypass native undo.

## Testing

From PowerShell after the local setup

    .\.venv\Scripts\python.exe -m unittest discover -s tests -v

Optional browser tests use a temporary Waitress port. Playwright is a development dependency only.

    .\.venv\Scripts\python.exe -m pip install playwright
    .\.venv\Scripts\python.exe -m playwright install chromium
    .\.venv\Scripts\python.exe -m tests.browser

The suite includes a 10,000-row batch, mixed case, malformed input, non-ASCII lookalikes, historical codes, repeated entries, invalid request types and overflow limits. The browser suite checks widths of 320, 390, 768, 965 and 1360 pixels.

## Publish on Vercel

The project uses the [Flask entry point](https://vercel.com/docs/frameworks/backend/flask) in app.py. Vercel installs requirements.txt, and routes HTTP requests to the Flask app. The local Waitress launcher is separate.

**From Windows** — Install [Node.js LTS](https://nodejs.org/) for the deployment CLI only. Double-click **Deploy-Vercel.bat**. Sign in with your own account, select the correct team or personal scope and use this directory as the project root. The script runs the production deploy command. Keep account tokens out of chat and Git.

**From GitHub** — Push these files to your public repository. In [Vercel New Project](https://vercel.com/new), import the repository. Select the directory containing app.py as the root, use Flask framework detection and leave build/output overrides empty. Deploy. Use the production domain.

Open the public page in a signed-out browser, visit /api/health and run the five-row example. A sign-in prompt, missing styles or a failed request means the deployment still needs attention. Do not submit localhost, a ZIP link or an unverified preview URL.

## FileSure submission

- Push the complete source. The ai-chats directory contains only a placeholder until you add your own unedited exports. Use a chat-export browser extension or the editor's original history export. Check each Markdown file shows all your own prompts. Keep credentials out of public material.
- Use each chat's Share button and check those public links. The browser address of a private conversation will not work.
- Record your own on-camera screen demonstration in your own words, about five minutes and at most ten. Use a genuine issue and correction from development. No video or generated transcript is included.
- Verify the page, repository, chat links and video as a signed-out visitor before the one-time submission.

Space Grotesk, JetBrains Mono and Lucide license files are in licenses/. This is an independent assessment project.
