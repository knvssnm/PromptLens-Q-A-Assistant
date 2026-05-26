# PromptLens Q&A Assistant: Comparing Normal, Role-Based, Few-Shot, and Role + Few-Shot Prompting

This project is a web-based Q&A assistant for the assessment topic:

**PromptLens Q&A Assistant: Comparing Normal, Role-Based, Few-Shot, and Role + Few-Shot Prompting**

The app sends the same user question through four prompt styles so the output can be compared side by side in the browser:

1. Normal LLM prompt
2. Role-based prompting
3. Few-shot prompting
4. Role + few-shot prompting

## Project Structure

```text
promptlens-qa-assistant-openrouter/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
├── app.py
├── smart_qa_assistant.py
├── prompts.py
├── sample_questions.txt
├── sample_output.md
├── PROJECT_REPORT.md
├── templates/
│   └── index.html
└── static/
    ├── app.js
    └── styles.css
```

## Setup

Run these commands from inside the project folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

Open the web app in your browser:

```text
http://127.0.0.1:5000
```

You can also run the terminal version:

```bash
python smart_qa_assistant.py
```

## Run with Docker

Build the Docker image from inside the project folder:

```bash
docker build -t promptlens-qa-assistant .
```

Run the web app with your `.env` file:

```bash
docker run --env-file .env -p 5000:5000 promptlens-qa-assistant
```

Open the app in your browser:

```text
http://127.0.0.1:5000
```

If you do not have an OpenRouter API key, the same Docker command still works in demo mode. The `.dockerignore` file prevents `.env`, `.venv`, and cache files from being copied into the Docker image.

If port `5000` is already in use, map the container to another local port:

```bash
docker run --env-file .env -p 5050:5000 promptlens-qa-assistant
```

To persist generated `sample_output.md` updates on the host machine, mount the file:

```bash
docker run --env-file .env -p 5000:5000 -v "$PWD/sample_output.md:/app/sample_output.md" promptlens-qa-assistant
```

## OpenRouter API Key Setup

OpenRouter provides access to many different LLM models, including free or low-cost options depending on availability.

To use the API:

1. Create or sign in to an OpenRouter account.
2. Create an API key from the OpenRouter dashboard.
3. Copy `.env.example` to `.env`.
4. Paste your API key into `.env`:

```env
OPENROUTER_API_KEY=your_api_key_here
OPENROUTER_MODEL=openrouter/auto
SITE_URL=http://localhost
APP_NAME=PromptLens Q&A Assistant: Comparing Normal, Role-Based, Few-Shot, and Role + Few-Shot Prompting
```

Do not commit or submit a real API key.

## Demo Mode

The project works even without an API key.

If `OPENROUTER_API_KEY` is empty or missing, the app automatically runs in `DEMO_MODE` and shows predefined simulated responses. This makes the project easy to demonstrate without paid access or internet access.

If the OpenRouter API request fails because of a network issue, invalid key, or unavailable model, the app also falls back to demo mode with a friendly warning.

## Changing the Model

You can configure any OpenRouter model using the `OPENROUTER_MODEL` environment variable in `.env`.

Example:

```env
OPENROUTER_MODEL=openrouter/auto
```

The default value is `openrouter/auto` so the project does not hardcode a paid model.

## Web App Experience

The browser page includes:

- A question input area
- Sample question buttons
- OpenRouter or demo-mode status
- Four response panels for visual comparison
- Automatic saving to `sample_output.md`

## Expected Terminal Output

```text
User Question:
<question>

==============================
1. Normal LLM Response
==============================
<response>

==============================
2. Role Prompting Response
==============================
<response>

==============================
3. Few-Shot Prompting Response
==============================
<response>

==============================
4. Role + Few-Shot Prompting Response
==============================
<response>

Observation: The Role + Few-Shot response is usually more clear, structured, and beginner-friendly compared to the normal response.
```

The output is also saved to `sample_output.md`.

## Sample Questions

See `sample_questions.txt` for questions that can be used during demonstration.

## Troubleshooting

### externally-managed-environment error

On Ubuntu, WSL, or other Linux systems, installing packages globally may show an error such as:

```text
externally-managed-environment
```

Use a virtual environment instead:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### API request failed

If the app prints an OpenRouter warning and switches to demo mode, check:

- `OPENROUTER_API_KEY` is set correctly in `.env`
- `OPENROUTER_MODEL` is a valid model name
- Internet access is available
- The selected model is currently available in OpenRouter
- VPN, proxy, DNS, or firewall settings are not blocking `https://openrouter.ai`

The app can still be demonstrated in demo mode.

You can test OpenRouter reachability from the terminal:

```bash
curl -I https://openrouter.ai
```

If this command fails with a connection reset or DNS error, fix the network path first or try a different network.

### Preparing a submission zip

Do not include local-only files in the submission zip:

- `.env`
- `.venv/`
- `__pycache__/`

The source files, templates, static assets, documentation, and `.env.example` are enough for submission.

For Docker submissions, include `Dockerfile` and `.dockerignore`.

### Flask port already in use

If port `5000` is already busy, run Flask on another port:

```bash
flask --app app run --port 5001
```

### VS Code .env warning

If VS Code shows this warning:

```text
An environment file is configured but terminal environment injection is disabled.
Enable "python.terminal.useEnvFile" to use environment variables from .env files in terminals.
```

The included `.vscode/settings.json` enables:

```json
"python.terminal.useEnvFile": true
```

After changing this setting, open a new VS Code terminal so the `.env` variables are reloaded.
