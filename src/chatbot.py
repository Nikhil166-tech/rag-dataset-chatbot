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


ANSWER_PROMPT = f"""Answer the user in one or two concise sentences using only the supplied FAQ answer.
Keep names, numbers, conditions, and who does what unchanged. State the direct answer first.
If the FAQ does not answer the question, return exactly: {FALLBACK}
Return only the answer text."""


def ask_model(system_prompt: str, user_prompt: str, max_tokens: int) -> str:
    base_url = os.getenv("LLM_BASE_URL", "http://127.0.0.1:8089/v1")
    response = requests.post(
        f"{base_url.rstrip('/')}/chat/completions",
        json={
            "model": "qwen-faq",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "stream": False,
            "temperature": 0,
            "max_tokens": max_tokens,
        },
        timeout=120,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"].strip()


def answer_question(question: str, retriever: Retriever) -> str:
    records = retriever.search(question)
    if not records:
        return FALLBACK

    context = "\n\n".join(
        f"Row {number}\n{record['text']}"
        for number, record in enumerate(records, start=1)
    )
    choice = ask_model(SYSTEM_PROMPT, f"Context:\n{context}\n\nQuestion: {question}", 8)
    answers = {str(number): record["answer"] for number, record in enumerate(records, start=1)}
    source_answer = answers.get(choice)
    if source_answer is None:
        return FALLBACK

    answer = ask_model(
        ANSWER_PROMPT,
        f"FAQ answer:\n{source_answer}\n\nUser question: {question}",
        120,
    )
    return answer or FALLBACK
