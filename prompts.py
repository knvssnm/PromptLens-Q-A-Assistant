"""Prompt templates for the PromptLens Q&A Assistant."""


def get_normal_prompt(question):
    """Return the user question without extra instructions."""
    return question


def get_role_prompt(question):
    """Return a prompt that gives the model a beginner-friendly tutor role."""
    return (
        "You are a helpful tutor who explains concepts clearly for beginners.\n\n"
        f"Question: {question}\n\n"
        "Answer:"
    )


def get_few_shot_prompt(question):
    """Return a prompt with example Q&A pairs before the actual question."""
    return f"""
Answer the question using the style shown in the examples.

Example 1
Question: Explain cloud computing.
Answer:
Cloud computing means using computing services such as servers, storage, databases,
and software over the internet instead of running everything on your own computer.
For example, storing files in Google Drive or running an app on AWS are examples of
cloud computing.

Example 2
Question: Explain APIs.
Answer:
An API is a way for two software applications to communicate with each other.
For example, a weather app can use an API to request today's weather data from
a weather service instead of storing all weather information itself.

Now answer this question:
Question: {question}
Answer:
""".strip()


def get_role_few_shot_prompt(question):
    """Return a prompt that combines role prompting, few-shot examples, and format."""
    return f"""
You are a helpful tutor who explains concepts clearly for beginners.

Use the examples below as a guide for clarity, structure, and beginner-friendly language.

Example 1
Question: Explain cloud computing.
Answer:
Simple definition:
Cloud computing means using computing power, storage, and software over the internet.

Explanation:
Instead of buying and managing your own physical servers, you can rent computing
services from cloud providers whenever you need them.

Real-world example:
Using Google Drive to store files online is a simple example of cloud computing.

Key points:
- Services are accessed through the internet.
- Users can scale resources up or down.
- It reduces the need to manage physical hardware.

Example 2
Question: Explain APIs.
Answer:
Simple definition:
An API is a set of rules that lets one software application communicate with another.

Explanation:
APIs allow applications to request or send information without needing to know
the internal details of how the other application works.

Real-world example:
A travel booking website can use an airline API to check available flights and
show ticket prices to users.

Key points:
- APIs help different systems work together.
- They hide complex internal logic behind simple requests.
- They are commonly used in web apps, mobile apps, and cloud services.

Now answer the user's question using this exact format:

Question: {question}

Answer:
Simple definition:

Explanation:

Real-world example:

Key points:
""".strip()
