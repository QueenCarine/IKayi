# Ikayi

> Your shop's credit notebook, made smart.

Ikayi (Kinyarwanda for "notebook") is a digital credit ledger with an AI assistant for small shops in Rwanda. It replaces the paper notebook many shops use to track customer credit.

## The problem

Small shops often record customer credit by hand. Notebooks get lost, balances get disputed, and following up on late payers is hard. Ikayi gives shop owners a reliable record and an assistant that makes it easy to use, in Kinyarwanda, English, or a mix of both.

## Features (roadmap)

- [ ] **Credit ledger:** append-only record of credit and repayments, with balances calculated automatically
- [ ] **Natural-language entry:** "Mukamana took 5,000 on credit" becomes a ledger entry, confirmed by the owner before saving
- [ ] **Ask your books:** "Who owes me the most?" answered through safe, read-only tools
- [ ] **Credit guidance (RAG):** advice on credit limits, late payers, and repayment plans, with cited sources
- [ ] **Repayment risk scoring:** an explainable model that flags likely late payers
- [ ] **Smart reminders:** AI-drafted SMS reminders, approved by the owner before sending

## Design principles

- **Append-only ledger:** balances are never edited, only calculated from transactions. Mistakes are fixed with reversing entries.
- **Human in the loop:** the AI never changes balances on its own. Every money-related action needs owner confirmation.
- **Auditable:** every AI action is logged.

## Tech stack

| Area | Tools |
|---|---|
| Backend | Python, FastAPI, PostgreSQL (pgvector) |
| AI | Hugging Face models, Pydantic, tool calling, RAG, scikit-learn |
| Evaluation | Labeled test set, Ragas, run in CI |
| DevOps | Docker, GitHub Actions, Terraform, Kubernetes, Prometheus, Grafana |

## Getting started

```bash
git clone https://github.com/<your-username>/ikayi.git
cd ikayi
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API docs are available at `http://localhost:8000/docs`.

## Project status

Early development. Currently building the core ledger API.

## Disclaimer

Ikayi provides general guidance only, not legal or financial advice.

## Author

Queen Carine