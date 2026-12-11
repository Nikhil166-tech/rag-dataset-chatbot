from pathlib import Path

import pandas as pd


def load_records(path: Path) -> list[dict]:
    """Read a CSV or a JSON array of FAQ records."""
    if path.suffix.lower() == ".csv":
        data = pd.read_csv(path)
    elif path.suffix.lower() == ".json":
        data = pd.read_json(path)
    else:
        raise ValueError("Choose a CSV or JSON file.")

    required = {"question", "answer"}
    if not required.issubset(data.columns):
        raise ValueError("The dataset needs question and answer columns.")

    for column in required:
        data[column] = data[column].astype("string").str.strip()

    data = data.dropna(subset=["question", "answer"])
    data = data[(data["question"] != "") & (data["answer"] != "")]
    data = data.drop_duplicates(subset=["question", "answer"]).fillna("")
    if data.empty:
        raise ValueError("The dataset contains no complete FAQ records.")

    records = data.to_dict("records")
    for number, record in enumerate(records, start=1):
        record["id"] = str(record.get("id") or number)
        record["source_url"] = str(record.get("source_url", ""))
        record["text"] = f"Question: {record['question']}\nAnswer: {record['answer']}"
    return records
