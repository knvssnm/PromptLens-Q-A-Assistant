# Project Title

PromptLens Q&A Assistant: Comparing Normal, Role-Based, Few-Shot, and Role + Few-Shot Prompting

# Objective

The objective of this project is to build a simple web-based PromptLens Q&A Assistant that demonstrates how different prompt engineering techniques affect the quality, tone, and structure of LLM responses.

The same user question is tested with four prompt styles:

1. Normal prompting
2. Role-based prompting
3. Few-shot prompting
4. Role + few-shot prompting

The project does not include any evaluator, scoring system, or automatic grading logic. The comparison is visual, allowing the user to observe how the responses change.

# Tools Used

- Python 3
- Flask
- Docker
- OpenRouter Chat Completions API
- requests
- python-dotenv
- HTML, CSS, and JavaScript
- Browser interface
- Ubuntu, WSL, or Linux-compatible environment

# Architecture

The project uses a simple modular structure:

- `app.py` is the Flask web application.
- `Dockerfile` packages the web application so it can run in a container.
- `.dockerignore` keeps local secrets, virtual environments, and cache files out of the Docker image.
- `templates/index.html` provides the browser interface.
- `static/styles.css` styles the comparison page.
- `static/app.js` handles sample-question buttons and form loading state.
- `smart_qa_assistant.py` is the main terminal application.
- `prompts.py` stores all prompt templates and prompt-building functions.
- `.env` stores local environment configuration such as the OpenRouter API key and model name.
- `sample_questions.txt` provides demonstration questions.
- `sample_output.md` stores generated comparison output.

The user enters one question in the browser. The application sends that same question through four prompt-building functions. Each function creates a different prompt style, and the responses are displayed side by side with clear headings.

The terminal version is also kept for command-line demonstration.

If an OpenRouter API key is not available, or if the API request fails, the application runs in demo mode using predefined responses.

# How the LLM is Connected

The application connects to OpenRouter using the chat completions endpoint:

```text
https://openrouter.ai/api/v1/chat/completions
```

The following environment variables are used:

- `OPENROUTER_API_KEY` stores the API key.
- `OPENROUTER_MODEL` stores the model name.
- `SITE_URL` identifies the local site or app URL.
- `APP_NAME` identifies the application name.

The `python-dotenv` package loads these values from a `.env` file. The `requests` package sends HTTP POST requests to OpenRouter.

If `OPENROUTER_API_KEY` is missing, the program automatically uses demo mode. If the request fails because of internet issues, API errors, or model errors, the program prints a friendly warning and also falls back to demo mode.

# Prompting Techniques Used

## Normal Prompting

Normal prompting sends the user question directly to the model without extra instructions.

This usually gives a basic answer. It may be correct, but it may not always be structured or beginner-friendly.

## Role-Based Prompting

Role prompting adds this instruction:

```text
You are a helpful tutor who explains concepts clearly for beginners.
```

This improves the tone and explanation style because the model is guided to answer like a beginner-friendly tutor.

## Few-Shot Prompting

Few-shot prompting gives the model example question-and-answer pairs before asking the actual user question.

This project includes examples for:

- Explain cloud computing.
- Explain APIs.

The examples help the model understand the expected style and level of explanation.

## Role + Few-Shot Prompting

Role + few-shot prompting combines:

- A tutor role
- Example Q&A pairs
- A required output format
- The final user question

The required output format asks for:

- Simple definition
- Explanation
- Real-world example
- Key points

This technique usually gives the clearest and most complete result because it combines persona, examples, and structure.

# Output Comparison Method

The same question is tested with all four prompt styles. The responses are displayed on the web page with headings:

1. Normal LLM Response
2. Role Prompting Response
3. Few-Shot Prompting Response
4. Role + Few-Shot Prompting Response

The user visually compares the responses. No score is calculated.

# Sample Comparison

Sample question:

```text
What is prompt engineering?
```

Normal prompting gives a basic definition.

Role prompting explains the idea in a more beginner-friendly teaching style.

Few-shot prompting gives a more structured answer because examples are provided before the actual question.

Role + few-shot prompting gives the most complete answer because it includes a clear role, examples, and a specific response format.

# Key Observations

- The same question can produce different styles of answers depending on the prompt.
- Normal prompting gives a basic answer.
- Role prompting improves tone and explanation style.
- Few-shot prompting improves structure and helps the model follow an expected pattern.
- Role + few-shot prompting gives the best result because it combines persona, examples, and response format.
- Results may vary depending on the selected LLM model.

# Conclusion

This project demonstrates that prompt engineering can significantly improve LLM responses. By comparing normal prompting, role prompting, few-shot prompting, and role + few-shot prompting side by side, users can clearly see how better prompts produce clearer, more structured, and more beginner-friendly answers.

The project is simple, web-based, and ready for assessment submission. It can run with an OpenRouter API key or in demo mode without any API access.
