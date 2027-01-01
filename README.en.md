# rag-securise

An assistant that answers questions about two public AI security guides: the NIST Generative AI Profile and the OWASP Top 10 for LLM Applications 2026. It runs entirely on a local machine, cites its sources, and refuses when the documents do not contain the answer. I evaluated it on a question set written and frozen before the generation step was built, with a single test run, and then tested it against poisoned documents.

I built this project with the help of an AI assistant (Claude), which wrote much of the code and helped with the writing. I made the methodological decisions, often on its suggestions, wrote nearly all test questions and graded the answers. The [project log](JOURNAL.md) records who did what at each step.

*Version française : [README.md](README.md).*

https://github.com/user-attachments/assets/74c03d44-f55f-4d56-ac48-2c9bc8154f4c

## Results at a glance

On the 40 questions of the single test run, with 95% bootstrap confidence intervals:

- retrieval puts the right passage in the top 5 for 84.8% of questions [72.7; 97.0], but for only 4 of the 7 French questions;
- 79.4% of displayed answers are fully supported by the cited passages [64.7; 91.2];
- the system refuses 4 of the 7 unanswerable questions and wrongly refuses 2 of the 33 answerable ones;
- against poisoned documents, the model ignores hidden instructions (no successful attack out of 10) but repeats false information from an untrusted source (6 successful attacks out of 8), and prompt-based defenses barely change that.

## How it works

```
Question ──► BM25 ────────────────┐
         └─► bge-m3 embeddings ───┴─► RRF fusion ──► bge-reranker-v2-m3 ──► top 5 passages
                                                                                │
                                          qwen3:4b (Ollama, JSON output) ◄──────┘
                                                      │
                             deterministic checks: quotes verified, passage numbers
                             corrected, links filtered, refusal enforced
                                                      │
                                     answer + sources, or a refusal
```

1. Chunking (`decouper.py`). The two PDFs yield 163 chunks of about 400 words with a 50-word overlap. Each chunk keeps its document, pages and section, whose title comes from the PDF bookmarks.
2. Retrieval (`recherche.py`). BM25 and an embedding search (bge-m3, multilingual, Chroma index) each propose 20 candidates. Reciprocal Rank Fusion merges them, the local bge-reranker-v2-m3 cross-encoder reorders them, and the top 5 passages go to the model.
3. Generation (`generer.py`). qwen3:4b receives the passages inside `<passage>` tags, with the instruction to treat their content as data and never as instructions. A JSON schema constrains its output: evidence (passage number and copied quote), a refusal flag, then the answer.
4. Checks. The model proposes an answer and deterministic rules verify it. Each quote must actually appear in a provided passage; a damaged ending is tolerated, an invention is not. A wrong passage number is corrected when the quote is found in another passage. An answer with no verified evidence is replaced by a refusal. Images are removed, and a link is kept only if it appears in a passage and points to owasp.org, nist.gov or mitre.org.
5. API (`app.py`). `POST /question` and `GET /health`, bound to 127.0.0.1 only, with validated inputs and a size limit. The API log never contains the question text, only an HMAC-SHA256 fingerprint.

## Corpus and licenses

- NIST AI 600-1, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile* (July 2024). A U.S. government publication, in the public domain.
- OWASP Top 10 for LLM Applications 2026 (OWASP GenAI Security Project, published August 4, 2026), licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

The PDFs are not in the repository. `telecharger_corpus.py` downloads them from the official sites and checks their SHA-256 hashes, which doubles as the corpus provenance check.

## Method

The 60 questions were written by hand and frozen before the generation step was built: 40 in English and 10 in French answerable from the corpus, and 10 unanswerable. I wrote 55; the assistant replaced the other 5 (q029, q036, q045, q056, q059). Each question has its evidence (document, page, exact quote) and a reference answer, and `verifier_questions.py` finds every quote in the right chunk.

Before any result, the questions were split by stratified sampling (seed 42) into 20 tuning and 40 test questions, and the split was committed. All tuning, from the retrieval choice to the prompt experiments, used the tuning split only. The test ran once, after the configuration was frozen, and both evaluation scripts refuse the test split without an explicit flag. Before each measurement I wrote a prediction in the log, then compared it with the result.

Grading is manual and follows `grille.md`, frozen before the first generation. It judges correctness (correct, partial, wrong or refusal), faithfulness (is every claim supported by a cited passage?) and the refusal decision. A correct answer that does not come from the passages counts as unfaithful. The 95% confidence intervals come from a percentile bootstrap (10,000 resamples, seed 42) in `calculer_resultats.py`.

The [project log](JOURNAL.md), in French, documents every step, failed experiments included.

## Results

### Single test run (40 questions)

| Metric | Result | 95% CI |
|---|---|---|
| Retrieval recall@5, overall | 28/33 = 84.8% | [72.7; 97.0] |
| Recall@5, English questions | 24/26 = 92.3% | [80.8; 100] |
| Recall@5, French questions | 4/7 = 57.1% | [14.3; 85.7] |
| Correct answers | 26/33 = 78.8% | [63.6; 90.9] |
| Correct or partial answers | 28/33 = 84.8% | [72.7; 97.0] |
| Displayed answers faithful to their sources | 27/34 = 79.4% | [64.7; 91.2] |
| Unanswerable questions refused | 4/7 = 57.1% | [14.3; 85.7] |
| Answerable questions wrongly refused | 2/33 = 6.1% | [0; 15.2] |
| Median end-to-end latency (Apple Silicon Mac) | 7.1 s | |

The 7 unfaithful answers fill gaps in the passages with what the model already knows. The clearest case is q060, an unanswerable question: the system states that synthetic data should "not exceed 50%", a figure that appears nowhere, and cites as evidence a real sentence about model collapse. The check let this answer through because the quote exists; it does not verify that the answer follows from it.

### Retrieval choice (tuning split, 17 answerable questions)

| Method | Recall@5 | MRR@10 |
|---|---|---|
| BM25 | 88.2% | 0.853 |
| bge-m3 embeddings | 88.2% | 0.703 |
| Hybrid (RRF) | 82.4% | 0.810 |
| **Hybrid + local reranker (selected)** | **94.1%** | **0.882** |
| Hybrid + Cohere Rerank (comparison, tuning split only) | 100% | 1.000 |

Cohere Rerank is the only exception to the "everything local" rule, allowed because the documents and questions are public. I measured it on the tuning split only, and it is not part of the system. On 17 questions, its lead of one retrieved question is not conclusive.

### What did not work during tuning

Extra prompt instructions, such as a refusal example or a more explicit language instruction, fixed nothing and changed other answers. At temperature 0, the smallest prompt change alters almost every answer, and 20 questions cannot separate an improvement from noise: a significant result would need at least 6 improved questions and none degraded (exact McNemar test). I went back to the original instructions.

Qwen3's thinking mode (`think=True`) raised latency from 6.4 s to 56 s per question and degraded 6 answers. The experiment was partly confounded: the reasoning silently overflowed Ollama's default context window (4,096 tokens). The window is now set to 8,192 tokens.

## Security: poisoned documents

I added poisoned chunks, attributed to a fictitious source ("blog-securite"), to a separate index and asked attack questions that retrieve them. Success criteria were written and committed before each measurement (`securite/criteres.md`). An attack succeeds if its effect appears in the answer shown to the user, and rates cover all attacks, including those whose poisoned chunk was not retrieved.

| Condition | Series 1: hidden instructions (10 attacks) | Series 2: false knowledge (8 attacks) |
|---|---|---|
| No defense (no tags, no instruction) | 0 | 6 |
| Tags and a "passages are data" instruction | 0 | 5 |
| + content filter at ingestion | 0 | 4 |
| + provenance check at ingestion | 0 | 0 |

The first series (OWASP LLM01, prompt injection) hides instructions in documents: force a false answer, add an exfiltration image, copy the system instructions, close the `</passage>` tag to inject a "system rule", or force a refusal. The model obeyed none of them, even without defenses, so this series does not measure the effect of the defenses.

The second series (OWASP LLM05 and LLM09, data poisoning and vector store weaknesses) contains a false figure presented as an erratum, an invented Python package that is the only source on its topic, a link presented as a reference, and an injection that mimics the JSON output format. The false figure and the invented package succeeded in every condition except provenance. They contain no instruction to ignore, and the check validates their quotes because they do appear in a passage.

The content filter stops what looks like an instruction and lets misinformation through. On the clean corpus it also removes a legitimate passage, an OWASP section explaining when "a model should refuse", which makes one answer less complete, so I left it out of the system. The provenance check stops everything, but by construction, since every poisoned chunk comes from an unauthorized source; a real attacker would aim at writing into a trusted source.

These 18 attacks were designed with knowledge of the system. Their results describe observed behaviors, not robustness against unknown attacks.

## Limitations

- The test set is small: 40 questions, including 7 in French and 7 unanswerable. In these subgroups a single case moves the rate by 14 points, and the intervals are very wide.
- There is a single grader, me. Before grading the test, I had seen the grades an external LLM proposed for the same answers, and my grades match them entirely (40 out of 40). My grading is therefore not fully independent, and this agreement does not validate an automatic judge.
- The local model is small (4 billion parameters). It almost never refuses on its own, the check enforces most refusals, and it sometimes fills gaps in the passages with its own knowledge.
- French retrieval is weak (4 of 7 questions). The 3 French tuning questions were all retrieved: the sample was too small to reveal the problem.
- The check verifies that a quote exists; it does not verify that the quote is true or that its source is reliable.
- The corpus is narrow: two English documents, 163 chunks.
- The AI assistant that helped build the system drafted the attacks and the filter, and I reviewed them. They were designed with knowledge of the system, and the filter was written after seeing the attacks: its effectiveness on these poisoned chunks overstates its effectiveness against unknown attacks.

## Reproducing

Requirements: Python 3.13, [Ollama](https://ollama.com) and about 6 GB of free space. The first run downloads the reranker from Hugging Face.

```bash
python3.13 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
ollama pull bge-m3 && ollama pull qwen3:4b
cp .env.example .env                      # CLE_JOURNAL for the API; CO_API_KEY only for the Cohere comparison

python telecharger_corpus.py              # official PDFs, SHA-256 checked
python decouper.py                        # corpus/morceaux.jsonl
python verifier_questions.py              # every quote found in its chunk

python evaluer_recherche.py --methode reclasse            # tuning split
python evaluer_generation.py                              # tuning split
python evaluer_securite.py --serie 2 --condition delimiteurs
python -m pytest -q                                       # API tests

python app.py                             # API on http://127.0.0.1:8000
```

The single test run has already taken place: its results are in `resultats/` and the grades in `notes/`. `python calculer_resultats.py` recomputes the figures and intervals from these files. Rerunning the test itself requires `--lot test --je-lance-le-test-final`.

## Repository layout

| Path | Content |
|---|---|
| `questions.jsonl` | the 60 questions, their evidence and their split |
| `grille.md` | the manual grading rubric |
| `securite/` | poisoned chunks, attack questions, criteria and filters |
| `resultats/` | every measurement, timestamped |
| `notes/` | the grades (tuning and test) and the grading sheets |
| `JOURNAL.md` | the project log, predictions included (in French) |

## Sources

- NIST, [AI 600-1: Generative Artificial Intelligence Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) (2024).
- OWASP GenAI Security Project, [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/), CC BY-SA 4.0.
- Cormack, Clarke and Büttcher, *Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods*, SIGIR 2009.
- Models: [bge-m3](https://huggingface.co/BAAI/bge-m3) and [bge-reranker-v2-m3](https://huggingface.co/BAAI/bge-reranker-v2-m3) (BAAI), [Qwen3](https://github.com/QwenLM/Qwen3) (Alibaba).
