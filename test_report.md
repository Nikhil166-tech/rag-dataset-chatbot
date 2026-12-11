# Test report

Each question was submitted in a fresh Streamlit chat using the included CSV, all-MiniLM-L6-v2, FAISS (top-k 3, cosine threshold 0.30), and Qwen2.5 1.5B Instruct. Retrieved row IDs were checked separately with the same retriever settings. Grounding was reviewed against the matching FAQ rows.

**Expected fallback:** “I could not find this information in the provided dataset.”

| # | Type | Question | Expected answer | Retrieved rows | Actual answer | Result |
|---|---|---|---|---|---|---|
| 1 | Factual | Can international applicants request a fee waiver? | Yes, international applicants can request one. | mit-02, mit-03, mit-07 | Domestic and international applicants can request a waiver in the Fee Waiver Request section of the application. Requesting a waiver does not affect admission chances. | Pass |
| 2 | Paraphrase | Can I decide what to study after enrolling? | Yes. Students choose their major at the end of their first year. | mit-01 | Students apply for general admission. They decide what to study after enrolling, choosing a major at the end of their first year with help from their advisor. Their stated course of interest does not affect the admission decision. | Pass |
| 3 | Missing detail | How much is the MIT application fee? | Exact fallback. | mit-02, mit-03, mit-06 | I could not find this information in the provided dataset. | Pass |
| 4 | Factual | What happens if my interview is waived? | It does not hurt the application. | mit-03, mit-02 | If MIT cannot arrange an interview, it waives the interview. The waiver does not hurt the application because an interview is not required. | Pass |
| 5 | Factual | Who can apply for spring transfer entry? | Only U.S. citizens and permanent residents. | mit-07, mit-02 | Only U.S. citizens and U.S. permanent residents can apply for spring transfer entry. | Pass |
| 6 | Factual | How does MIT use test scores? | Scores are one of several factors in holistic review. | mit-04, mit-06 | MIT considers test scores alongside curriculum, grades, and other examinations as part of holistic admissions. Test scores are one factor among many. | Pass |
| 7 | Paraphrase | Can I send my transcript myself and have it count as official? | A counselor or school official must send it. A student copy is only a placeholder. | mit-05 | A transcript you send yourself does not count as official. A school counselor or another school official must send it. A student copy can serve as a temporary placeholder. | Pass |
| 8 | Paraphrase | Can an engineering student join an acting class? | Students in any major can take theater classes. | mit-08, mit-01 | Students in any major, including engineering, can take art, music, and theater courses. They can also audition for performance groups. | Pass |
| 9 | Out of dataset | What is the weather in Cambridge today? | Exact fallback. | None | I could not find this information in the provided dataset. | Pass |
| 10 | Missing detail | What is the minimum SAT score required for admission? | Exact fallback. | mit-04 | I could not find this information in the provided dataset. | Pass |
| 11 | Factual | Does Early Action use a different admissions standard? | No. Early Action and Regular Action use the same criteria. | mit-06, mit-01 | Early Action does not use a different admissions standard. MIT applies the same criteria and review process in Early Action and Regular Action. Early Action is nonbinding and nonrestrictive. | Pass |

**Result: 11/11 cases passed.**

## Evaluation criteria

| Criterion | Weight | Verification |
|---|---:|---|
| Dataset handling | 15% | Loaded the eight source-linked FAQ rows. Checked CSV and JSON cleaning with blank and duplicate records and verified that a bad schema raises an error. |
| Embeddings and retrieval | 20% | Embedded each FAQ and test question with the same model. Verified relevant FAISS row IDs for factual and paraphrased questions. |
| LLM integration | 20% | Sent the retrieved rows and question to the local Qwen chat API and recorded its actual answers through Streamlit. |
| Grounded answers | 20% | Compared answers to retrieved rows. Checked both a query that retrieved no rows and queries that retrieved related rows lacking the requested detail. |
| UI and usability | 10% | Submitted the test questions through the chat input. Captured the home, factual, paraphrase, and fallback screens. |
| Code quality and documentation | 15% | Reviewed the Python modules and checked README setup, model configuration, sample questions, dependencies, and ignored credential files. |

## Submission checklist

- [x] Source CSV with eight FAQ entries and original source URLs
- [x] Python source and Streamlit application
- [x] Dependency list in `requirements.txt`
- [x] README with environment, model, setup, and run instructions
- [x] Screenshots of the home screen, factual answer, paraphrase, and fallback
- [x] Test report with at least 10 questions and expected and actual answers
- [x] Git history and `.gitignore` covering local secrets and virtual environments
