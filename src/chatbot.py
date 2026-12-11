import os

import requests

from src.retriever import Retriever

FALLBACK = "I could not find this information in the provided dataset."
SYSTEM_PROMPT = """Use only the numbered FAQ rows to answer the question.
Return the number of the row whose Answer explicitly answers it, even when it is paraphrased.
A statement that something is prohibited or does not happen can answer a yes/no question.
Return 0 only if the requested fact is missing. A related topic alone is not enough.
For example, a fee waiver does not state the fee amount.
Output only one number."""


def answer_question(question: str, retriever: Retriever) -> str:
    records = retriever.search(question)
    if not records:
        return FALLBACK

    context = "\n\n".join(
        f"Row {number}\n{record['text']}"
        for number, record in enumerate(records, start=1)
    )
    base_url = os.getenv("LLM_BASE_URL", "http://127.0.0.1:8089/v1")
    response = requests.post(
        f"{base_url.rstrip('/')}/chat/completions",
        json={
            "model": "qwen-faq",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
            ],
            "stream": False,
            "temperature": 0,
            "max_tokens": 8,
        },
        timeout=120,
    )
    response.raise_for_status()
    choice = response.json()["choices"][0]["message"]["content"].strip()
    answers = {str(number): record["answer"] for number, record in enumerate(records, start=1)}
    return answers.get(choice, FALLBACK)
