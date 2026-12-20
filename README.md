# Incident response AI portfolio

AI-assisted prototypes for local study. All data and candidate answers are synthetic.
Use Python 3.11+ in a virtual environment. Run from the extracted folder.

    python -m pip install -r requirements.txt
    python runbooks.py "Why am I getting HTTP 429?"
    python evaluate.py
    python -m unittest -v
    python response_audit.py < examples.jsonl

For PowerShell use Get-Content examples.jsonl | python response_audit.py for the last command.

## 1. Runbook retrieval and optional generation
TF-IDF scores words and word pairs by their rarity. Normalized dot products give cosine similarity.
Keep at most two passages scoring at least 0.12. This heuristic can miss synonyms.
Try "lunch menu" to see abstention. Try "too many requests" to see a vocabulary gap.
The 24 hand-written questions reuse runbook language. The results in retrieval.txt measure ranking only.
To extend the evaluation, collect independent paraphrases and score no-match cases separately.

The optional --live flag sends your question and retrieved passages to OpenAI and may incur charges.
Set OPENAI_API_KEY in the environment and optionally OPENAI_MODEL. Use public data only.
Live generation verified on Windows using restricted API permissions. The HTTP 429 response correctly cited API02, and an unrelated question returned no evidence. See evidence/live-http429.json and evidence/abstention-test.json. These are functional tests, not a model accuracy benchmark.

## 2. Structured response audit
A separate deterministic checker for model outputs in JSON. Each input line wraps a ticket ID and
a response string. Use known ticket IDs from LEDGER. The first example passes. The second reports
citation and status errors. The suite checks seven variants for each of three tickets plus two
retrieval behaviors. It does not score free-form reasoning or measure real model accuracy.

## Before presenting
Run both examples, change one test and explain the result. Know why a correct citation alone
cannot prove the answer is accurate. Describe which parts were generated with AI assistance.

## 3. Agent evaluation harness

Open Report.html offline. Reproduce the report with the following commands.

    python benchmark.py
    python report.py

Each policy can search, read and cite one retrieved source, or explicitly abstain after an empty search.
An invalid action or exhausted budget is always a failure. New searches clear old evidence.
The grader checks routing and abstention, not the quality of generated prose.

| Policy | Development | Additional challenge |
| --- | --- | --- |
| TF-IDF | 26/28 | 9/12 |
| Retry after an empty result for "too many requests" | 27/28 | 9/12 |
| Also normalize "out of storage" to "disk full" | 28/28 | 9/12 |

The retry alone misses a confident but irrelevant match on storage. Normalizing before retrieval fixes that development example. Neither rule helped on the additional questions. Two paraphrases produced empty results and a tax question matched a queue guide on the word "rate". A useful next experiment is measuring false positives as the similarity threshold changes on a larger independent set.

The 33 automated tests are separate from the 40 synthetic questions. The API integration test uses a mock.
The portfolio covers retrieval, simulated agent evaluation and structured response auditing. SPARK and the infrastructure API are separate projects.

