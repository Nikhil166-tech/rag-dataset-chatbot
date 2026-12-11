# College FAQ Chatbot

A Streamlit chatbot that answers questions from a small MIT Admissions FAQ dataset. The CSV contains paraphrased summaries and links to the original public FAQ pages. This is an assignment project. [MIT Admissions FAQ](https://mitadmissions.org/help/faq/)

## How it works

Pandas reads the CSV or a JSON array, drops incomplete and duplicate rows, and prepares one text document per FAQ. Sentence Transformers embeds each document once per dataset version. FAISS searches those embeddings using cosine similarity. It returns up to three rows with scores of at least 0.30. A local llama.cpp server runs the Hugging Face Qwen2.5 1.5B Instruct model and receives the current question and those rows. The model selects the FAQ that answers the question. Python displays the selected row’s answer verbatim to prevent the model from changing facts. If retrieval finds no match or the model selects no answer, the reply is:

> I could not find this information in the provided dataset.

## Run locally

Install Python 3.10 or later and download the [llama.cpp release](https://github.com/ggml-org/llama.cpp/releases/tag/b5300) for your system. Download `qwen2.5-1.5b-instruct-q4_k_m.gguf` from [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF). Start the server in a separate terminal and leave it running.

```sh
llama-server -m /path/to/qwen2.5-1.5b-instruct-q4_k_m.gguf --alias qwen-faq --host 127.0.0.1 --port 8089 -c 2048
```

If the executable is outside your PATH, run it by its full path. On Linux, if the release archive's shared libraries are beside the executable, set `LD_LIBRARY_PATH` to that directory before starting the server.

From the project directory:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py --browser.gatherUsageStats false
```

On Windows PowerShell, activate the venv with `.\.venv\Scripts\Activate.ps1`. Initial setup requires internet access to install dependencies and download both models. Local generation uses no API key.

Optional environment variables:

| Variable | Default | Purpose |
|---|---|---|
| `DATASET_PATH` | `data/college_faq.csv` | Path to a CSV or JSON array with `question` and `answer` fields. `id` and `source_url` are optional. |
| `LLM_BASE_URL` | `http://127.0.0.1:8089/v1` | Base URL of the local llama.cpp chat API. |

## Try these questions

- Can international applicants request a fee waiver? The answer should say yes and identify the Fee Waiver Request section.
- Can I decide what to study after enrolling? The answer should say students choose their major at the end of their first year.
- How much is the MIT application fee? The chatbot should return the fallback because the FAQ dataset covers waiver eligibility but contains no fee amount.

See [the test report](test_report.md) for actual answers and rubric coverage. See [screenshots](screenshots/) for the working app.
