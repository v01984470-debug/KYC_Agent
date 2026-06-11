# Technical Architecture (Notebook-First)

## Architecture Philosophy

Instead of:

```text
Frontend
 ↓
API Gateway
 ↓
Services
 ↓
Agent Orchestrator
 ↓
Database
```

Use:

```text
Gradio UI
    ↓
Master Orchestrator
    ↓
Specialized Agents
    ↓
Shared Case State
    ↓
Decision Engine
```

Everything lives inside one notebook.

---

# Updated System Architecture

```text
┌────────────────────┐
│     Gradio UI      │
└─────────┬──────────┘
          │
          ▼
┌────────────────────┐
│ Master Orchestrator│
└─────────┬──────────┘
          │
 ┌────────┼────────┐
 ▼        ▼        ▼

Document  Identity  Screening
 Agent    Agent     Agent

 ▼
 Enrichment Agent

 ▼
 Financial Agent

 ▼
 Risk Agent

 ▼
 Decision Agent

 ▼
 Human Review Layer

 ▼
 Evidence Timeline
```

No backend.

No FastAPI.

No PostgreSQL.

No Redis.

No Celery.

No deployment complexity.

---

# Notebook Folder Structure

Inside a single notebook:

```python
# Cell 1
Configuration

# Cell 2
Model Client

# Cell 3
Schemas

# Cell 4
Agent Definitions

# Cell 5
Tools

# Cell 6
Orchestrator

# Cell 7
Risk Engine

# Cell 8
Gradio UI

# Cell 9
Launch App
```

---

# LLM Configuration

Your configuration is already sufficient:

```python
import os

BASE_URL = "http://localhost:8000/v1"

os.environ["BASE_URL"] = BASE_URL
os.environ["OPENAI_API_KEY"] = "abc-123"
```

---

# vLLM Launch

```bash
VLLM_USE_TRITON_FLASH_ATTN=0 \
vllm serve Qwen/Qwen3-4B \
--served-model-name Qwen3-4B \
--api-key abc-123 \
--port 8000 \
--enable-auto-tool-choice \
--tool-call-parser hermes \
--trust-remote-code \
--max_model_len 24272
```

Good choice because:

* Local
* Fast
* Tool calling enabled
* AMD compatible
* No external API costs

---

# Recommended Agent Framework

Do NOT use:

* LangGraph
* CrewAI
* AutoGen

inside a notebook hackathon.

Reason:

You'll spend more time fighting frameworks than building the demo.

Instead:

Build lightweight agent classes.

Example:

```python
class DocumentAgent:

    def run(self, state):
        ...
        return state
```

---

# Shared State Design

Single Python dictionary.

```python
state = {
    "customer_data": {},
    "documents": [],
    "identity_check": {},
    "screening_results": {},
    "financial_profile": {},
    "risk_score": 0,
    "decision": None,
    "evidence": []
}
```

Every agent modifies state.

---

# Agent Design

## 1. Document Agent

Input:

```python
passport.pdf
utility_bill.pdf
```

Output:

```python
{
  "name": "John Doe",
  "address": "..."
}
```

---

## 2. Identity Agent

Checks:

```python
name_match
address_match
dob_match
```

Produces:

```python
{
  "verified": True,
  "confidence": 0.92
}
```

---

## 3. Enrichment Agent

Adds:

```python
country_risk
occupation_risk
```

Can be mocked.

---

## 4. Screening Agent

Uses:

```python
sanctions.json
pep.json
```

Local files.

No APIs.

---

## 5. Financial Profile Agent

Computes:

```python
low
medium
high
```

---

## 6. Risk Agent

Produces:

```python
{
  "risk_score": 72,
  "factors": [...]
}
```

---

## 7. Decision Agent

```python
if score < 30:
    APPROVE

elif score < 70:
    REVIEW

else:
    ESCALATE
```

---

# Explainability Layer

This is likely where judges will spend most attention.

Every agent returns:

```python
{
  "agent": "Screening Agent",
  "finding": "PEP match detected",
  "confidence": 0.88,
  "evidence": [...]
}
```

Append to:

```python
state["evidence"]
```

---

# Evidence Timeline

Display in Gradio:

```text
[1] Document Agent
Passport extracted

[2] Identity Agent
Identity verified

[3] Screening Agent
PEP match detected

[4] Risk Agent
Score = 72

[5] Decision Agent
Review Required
```

This is a major demo differentiator.

---

# Human-in-the-Loop Design

Add Gradio buttons:

```python
Approve
Reject
Request Documents
```

When risk > threshold:

```python
Human Review Required
```

---

# Gradio Layout

## Tab 1

Customer Onboarding

```text
Upload Passport
Upload Utility Bill
Run KYC
```

---

## Tab 2

Agent Activity

Live execution log.

```text
Document Agent ✓
Identity Agent ✓
Screening Agent ✓
```

---

## Tab 3

Evidence Dashboard

Show:

```json
[
  {
    "agent": "...",
    "finding": "..."
  }
]
```

---

## Tab 4

Decision Center

```text
Risk Score: 72

Recommendation:
REVIEW

Approve
Reject
Escalate
```

---

# Data Storage

For notebook MVP:

Use local files.

```python
cases/
uploads/
mock_data/
```

Store:

```python
case_001.json
```

No database needed.

---

# Mock Data

Create:

```python
sanctions.json
pep.json
country_risk.json
```

Example:

```json
{
  "John Doe": true
}
```

Enough for demo.

---

# Libraries

Keep it minimal:

```bash
pip install

gradio
openai
pydantic
pandas
pymupdf
pillow
rapidfuzz
```

Optional:

```bash
pip install paddleocr
```

---

# Revised MVP Scope

## Build For Real

✅ Gradio UI

✅ Multi-agent orchestration

✅ Local Qwen3 agent reasoning

✅ Evidence generation

✅ Risk scoring

✅ Human review

✅ Audit trail

---

## Mock

✅ Government databases

✅ Sanctions APIs

✅ PEP APIs

✅ Financial intelligence APIs

✅ Adverse media

---

# What Judges Will Actually Care About

For this challenge, scoring will likely focus on:

1. Agentic orchestration
2. Explainability
3. Human oversight
4. AMD utilization
5. End-to-end workflow

Not:

* PostgreSQL
* Kubernetes
* Microservices
* Redis
* Production architecture

If I were building this in a single notebook hackathon, I'd target **~800–1200 lines of code total**, with roughly:

```text
200 lines → Gradio UI
300 lines → Agents
150 lines → Orchestrator
100 lines → Risk Engine
100 lines → Mock datasets/tools
```

