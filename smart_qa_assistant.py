"""Terminal-based PromptLens Q&A Assistant using OpenRouter or demo mode."""

import os
from datetime import datetime

try:
    import requests
    from requests.exceptions import ConnectionError, HTTPError, RequestException, Timeout
except ModuleNotFoundError:
    requests = None
    ConnectionError = Exception
    HTTPError = Exception
    RequestException = Exception
    Timeout = Exception

try:
    from dotenv import load_dotenv
except ModuleNotFoundError:
    def load_dotenv(*args, **kwargs):
        """Allow demo mode to run before dependencies are installed."""
        return False

from prompts import (
    get_few_shot_prompt,
    get_normal_prompt,
    get_role_few_shot_prompt,
    get_role_prompt,
)


OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(BASE_DIR, "sample_output.md")
APP_DISPLAY_NAME = "PromptLens Q&A Assistant"
APP_SUBTITLE = "Comparing Normal, Role-Based, Few-Shot, and Role + Few-Shot Prompting"
FULL_APP_TITLE = f"{APP_DISPLAY_NAME}: {APP_SUBTITLE}"


PROMPT_STYLES = [
    ("Normal LLM Response", get_normal_prompt),
    ("Role Prompting Response", get_role_prompt),
    ("Few-Shot Prompting Response", get_few_shot_prompt),
    ("Role + Few-Shot Prompting Response", get_role_few_shot_prompt),
]


def get_env_config():
    """Load API configuration from environment variables."""
    load_dotenv(override=True)
    return {
        "api_key": os.getenv("OPENROUTER_API_KEY", "").strip(),
        "model": os.getenv("OPENROUTER_MODEL", "openrouter/auto").strip()
        or "openrouter/auto",
        "site_url": os.getenv("SITE_URL", "http://localhost").strip()
        or "http://localhost",
        "app_name": os.getenv("APP_NAME", FULL_APP_TITLE).strip()
        or FULL_APP_TITLE,
    }


def call_openrouter(prompt, config):
    """Send one prompt to OpenRouter and return the generated response."""
    if requests is None:
        raise RuntimeError(
            "The requests package is not installed. Run: pip install -r requirements.txt"
        )

    headers = {
        "Authorization": f"Bearer {config['api_key']}",
        "Content-Type": "application/json",
        "HTTP-Referer": config["site_url"],
        "X-Title": config["app_name"],
    }
    payload = {
        "model": config["model"],
        "messages": [
            {
                "role": "user",
                "content": prompt,
            }
        ],
    }

    response = requests.post(
        OPENROUTER_URL,
        headers=headers,
        json=payload,
        timeout=60,
    )
    response.raise_for_status()

    data = response.json()
    try:
        return data["choices"][0]["message"]["content"].strip()
    except (KeyError, IndexError, TypeError) as exc:
        raise ValueError("OpenRouter returned an unexpected response format.") from exc


def format_api_warning(error):
    """Return a user-safe explanation for an OpenRouter failure."""
    if isinstance(error, HTTPError):
        response = getattr(error, "response", None)
        if response is not None:
            detail = response.text.strip().replace("\n", " ")
            if len(detail) > 300:
                detail = detail[:300] + "..."
            return f"OpenRouter returned HTTP {response.status_code}. Details: {detail}"
        return f"OpenRouter returned an HTTP error: {error}"

    if isinstance(error, Timeout):
        return "The OpenRouter request timed out. Check your internet connection or try again."

    if isinstance(error, ConnectionError):
        return (
            "The connection to OpenRouter failed before a response was received. "
            "This is usually caused by internet, VPN, proxy, firewall, or DNS issues. "
            f"Details: {error}"
        )

    return f"OpenRouter request failed. Details: {error}"


def get_demo_responses(question):
    """Return simulated responses so the project works without an API key."""
    if "docker" in question.lower():
        return {
            "Normal LLM Response": (
                "Docker is a tool used to package and run applications in containers. "
                "A container includes the application code and the dependencies needed "
                "to run it."
            ),
            "Role Prompting Response": (
                "Docker helps developers put an application into a small, portable "
                "package called a container. For beginners, you can think of it like a "
                "software lunchbox: it carries the app and the things the app needs so "
                "it can run in the same way on different computers."
            ),
            "Few-Shot Prompting Response": (
                "Docker is a tool that packages an application with everything it needs "
                "to run, such as code, libraries, and settings. This package is called "
                "a container. Docker helps the application run the same way on a "
                "developer laptop, test server, or cloud server."
            ),
            "Role + Few-Shot Prompting Response": (
                "Simple definition:\n"
                "Docker is a tool for packaging and running applications in containers.\n\n"
                "Explanation:\n"
                "A container bundles an application with the code, libraries, and "
                "settings it needs. This helps the application run consistently across "
                "different environments.\n\n"
                "Real-world example:\n"
                "A developer can package a web app in a Docker container and run the "
                "same container on a laptop, testing server, or cloud server.\n\n"
                "Key points:\n"
                "- Docker improves consistency between environments.\n"
                "- Containers are lightweight compared to virtual machines.\n"
                "- Docker makes application setup and deployment easier."
            ),
        }

    return {
        "Normal LLM Response": (
            f"{question}\n\n"
            "Prompt engineering is the process of writing instructions for an AI model "
            "so it gives a useful answer."
        ),
        "Role Prompting Response": (
            "Think of prompt engineering as learning how to ask an AI assistant a clear "
            "question. When your instruction is specific, the assistant can give an "
            "answer that is easier to understand and more useful for your goal."
        ),
        "Few-Shot Prompting Response": (
            "Prompt engineering means designing the input given to an AI model.\n\n"
            "It usually includes:\n"
            "- A clear task\n"
            "- Helpful context\n"
            "- Examples of the expected answer\n"
            "- Instructions about tone, format, or detail\n\n"
            "For example, if you show the model two sample beginner-friendly answers, "
            "it is more likely to answer the next question in the same style."
        ),
        "Role + Few-Shot Prompting Response": (
            "Simple definition:\n"
            "Prompt engineering is the practice of giving clear and useful instructions "
            "to an AI model so it produces better responses.\n\n"
            "Explanation:\n"
            "A prompt tells the model what you want. By adding a role, examples, and a "
            "specific response format, you guide the model toward a clearer and more "
            "complete answer.\n\n"
            "Real-world example:\n"
            "Instead of asking, 'Explain APIs,' you can ask, 'You are a beginner-friendly "
            "tutor. Explain APIs with a simple definition, example, and key points.'\n\n"
            "Key points:\n"
            "- Normal prompts often produce basic answers.\n"
            "- Role prompts improve tone and explanation style.\n"
            "- Few-shot prompts show the model the expected pattern.\n"
            "- Combining role and few-shot prompting usually gives the clearest result."
        ),
    }


def generate_responses(question, config, include_warning=False):
    """Generate responses using OpenRouter, or fallback to demo mode."""
    if not config["api_key"]:
        print("Warning: OPENROUTER_API_KEY was not found. Running in DEMO_MODE.\n")
        warning = "OPENROUTER_API_KEY was not found."
        if include_warning:
            return get_demo_responses(question), True, warning
        return get_demo_responses(question), True

    responses = {}
    try:
        for title, prompt_builder in PROMPT_STYLES:
            prompt = prompt_builder(question)
            responses[title] = call_openrouter(prompt, config)
        if include_warning:
            return responses, False, ""
        return responses, False
    except RequestException as exc:
        warning = format_api_warning(exc)
        print(f"Warning: {warning}")
        print("Running in DEMO_MODE so the project can still be demonstrated.\n")
        if include_warning:
            return get_demo_responses(question), True, warning
        return get_demo_responses(question), True
    except (ValueError, RuntimeError) as exc:
        warning = str(exc)
        print(f"Warning: {warning}")
        print("Running in DEMO_MODE so the project can still be demonstrated.\n")
        if include_warning:
            return get_demo_responses(question), True, warning
        return get_demo_responses(question), True


def print_section(index, title, response):
    """Print one response section in the required terminal format."""
    print("=" * 30)
    print(f"{index}. {title}")
    print("=" * 30)
    print(response)
    print()


def build_markdown_output(question, responses, demo_mode, model):
    """Create the Markdown content saved to sample_output.md."""
    mode = "DEMO_MODE" if demo_mode else "OpenRouter API"
    lines = [
        f"# {FULL_APP_TITLE} Sample Output",
        "",
        f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"Mode: {mode}",
        f"Model: {model}",
        "",
        f"## User Question",
        "",
        question,
        "",
    ]

    for index, (title, _) in enumerate(PROMPT_STYLES, start=1):
        lines.extend(
            [
                f"## {index}. {title}",
                "",
                responses[title],
                "",
            ]
        )

    lines.extend(
        [
            "## Observation",
            "",
            "The normal prompt gives a simple answer. The role prompt gives a more "
            "beginner-friendly answer. The few-shot prompt gives a better structured "
            "answer. The role + few-shot prompt gives the clearest and most complete "
            "answer.",
            "",
            "The Role + Few-Shot response is usually more clear, structured, and "
            "beginner-friendly compared to the normal response.",
            "",
            "Results may vary depending on the selected LLM model.",
            "",
        ]
    )
    return "\n".join(lines)


def save_output(question, responses, demo_mode, model):
    """Save the comparison output to sample_output.md."""
    markdown = build_markdown_output(question, responses, demo_mode, model)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write(markdown)


def main():
    """Run the terminal app."""
    config = get_env_config()

    print(FULL_APP_TITLE)
    print("-" * len(FULL_APP_TITLE))
    question = input("Enter your question: ").strip()

    if not question:
        print("No question entered. Please run the program again.")
        return

    responses, demo_mode = generate_responses(question, config)

    print("User Question:")
    print(question)
    print()

    for index, (title, _) in enumerate(PROMPT_STYLES, start=1):
        print_section(index, title, responses[title])

    observation = (
        "Observation: The Role + Few-Shot response is usually more clear, "
        "structured, and beginner-friendly compared to the normal response."
    )
    print(observation)

    save_output(question, responses, demo_mode, config["model"])
    print(f"\nOutput saved to {os.path.basename(OUTPUT_FILE)}")


if __name__ == "__main__":
    main()
