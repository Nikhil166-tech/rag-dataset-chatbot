import os
from pathlib import Path

import requests
import streamlit as st

from src.chatbot import answer_question
from src.data_loader import load_records
from src.retriever import Retriever


@st.cache_resource
def load_retriever(path: Path, modified_time: int) -> Retriever:
    return Retriever(load_records(path))


st.set_page_config(page_title="College FAQ Chatbot", page_icon="🎓")
st.title("College FAQ Chatbot")
st.write("Ask about MIT admissions using the included FAQ dataset.")

dataset_path = Path(os.getenv("DATASET_PATH", "data/college_faq.csv"))
if "messages" not in st.session_state:
    st.session_state.messages = []

for role, message in st.session_state.messages:
    with st.chat_message(role):
        st.write(message)

if question := st.chat_input("Ask a question about the FAQ"):
    question = question.strip()
    if not question:
        st.stop()

    st.session_state.messages.append(("user", question))
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Searching the FAQ…"):
                retriever = load_retriever(dataset_path, dataset_path.stat().st_mtime_ns)
                answer = answer_question(question, retriever)
        except requests.RequestException:
            answer = "Could not complete the answer. Check that the local model server is running."
        except (OSError, ValueError, KeyError, IndexError) as error:
            answer = f"Could not complete the answer. {error}"

        st.write(answer)
        st.session_state.messages.append(("assistant", answer))
