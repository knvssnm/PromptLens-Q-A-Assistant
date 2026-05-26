"""Flask web app for the PromptLens Q&A Assistant."""

import os

from flask import Flask, render_template, request

from smart_qa_assistant import (
    APP_DISPLAY_NAME,
    APP_SUBTITLE,
    FULL_APP_TITLE,
    PROMPT_STYLES,
    generate_responses,
    get_env_config,
    save_output,
)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAMPLE_QUESTIONS_FILE = os.path.join(BASE_DIR, "sample_questions.txt")

app = Flask(__name__)

PROMPT_EXPLANATIONS = {
    "Normal LLM Response": "Direct question only, with no extra guidance.",
    "Role Prompting Response": "Adds a beginner-friendly tutor persona.",
    "Few-Shot Prompting Response": "Shows examples before asking the real question.",
    "Role + Few-Shot Prompting Response": (
        "Combines persona, examples, and a fixed answer format."
    ),
}


def load_sample_questions():
    """Load sample questions for quick selection in the web UI."""
    try:
        with open(SAMPLE_QUESTIONS_FILE, "r", encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        return []


@app.route("/", methods=["GET", "POST"])
def index():
    """Render the prompt comparison page."""
    config = get_env_config()
    sample_questions = load_sample_questions()
    question = ""
    responses = None
    demo_mode = False
    status_message = ""
    api_warning = ""
    error_message = ""

    if request.method == "POST":
        question = request.form.get("question", "").strip()
        if not question:
            error_message = "Please enter a question before comparing responses."
        else:
            responses, demo_mode, api_warning = generate_responses(
                question, config, include_warning=True
            )
            save_output(question, responses, demo_mode, config["model"])

            if demo_mode and not config["api_key"]:
                status_message = "Demo mode is active because OPENROUTER_API_KEY is not configured."
            elif demo_mode:
                status_message = "OpenRouter was unavailable, so demo mode responses were used."
            else:
                status_message = "Responses generated using OpenRouter."

    response_items = []
    if responses:
        for index, (title, _) in enumerate(PROMPT_STYLES, start=1):
            response_items.append(
                {
                    "index": index,
                    "title": title,
                    "explanation": PROMPT_EXPLANATIONS[title],
                    "content": responses[title],
                }
            )

    return render_template(
        "index.html",
        app_name=FULL_APP_TITLE,
        app_display_name=APP_DISPLAY_NAME,
        app_subtitle=APP_SUBTITLE,
        model=config["model"],
        has_api_key=bool(config["api_key"]),
        question=question,
        sample_questions=sample_questions,
        response_items=response_items,
        status_message=status_message,
        api_warning=api_warning,
        error_message=error_message,
    )


if __name__ == "__main__":
    host = os.getenv("APP_HOST", "127.0.0.1")
    port = int(os.getenv("APP_PORT", "5000"))
    app.run(host=host, port=port, debug=False)
