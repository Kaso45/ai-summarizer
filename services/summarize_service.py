import os
from openai import OpenAI
from dotenv import load_dotenv
from ..utils.config import PROMPTS_DIR

load_dotenv()

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.environ["HF_TOKEN"],
)


def load_prompt(technique: str) -> str:
    """Load a prompt from the prompts/ directory by technique name."""
    file_path = PROMPTS_DIR / f"{technique.value}.txt"
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def _build_user_prompt(content: str) -> str:
    word_count = len(content.split())
    return (
        f"Summarize the following article (~{word_count} words).\n\n"
        f"```\n{content}\n```"
    )


def summarizer(content: str, technique: str = "zero_shot"):
    system_prompt = load_prompt(technique)
    user_prompt = _build_user_prompt(content)

    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b:groq",
        messages=[
            {"role": "developer", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    )

    return completion.choices[0].message.content
