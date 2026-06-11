# implementation-plan.md

# VerifyIQ — Agentic KYC Intelligence Platform

Version: 1.0

---

# 1. Build Scope

## MVP Features (Must Build)

These are the features directly aligned with the judging criteria.

### Customer Onboarding

* Upload Passport
* Upload Utility Bill
* Create Case
* Start KYC Investigation

---

### Agent Orchestration

Implement actual execution for:

1. Document Agent
2. Identity Agent
3. Enrichment Agent
4. Screening Agent
5. Financial Profile Agent
6. Risk Agent
7. Decision Agent

---

### Explainability

Must show:

* Agent outputs
* Confidence scores
* Supporting evidence
* Risk factors

---

### Human Review

Must support:

* Approve
* Reject
* Escalate

---

### Audit Trail

Must display:

* Agent execution timeline
* Evidence history
* Final decision

---

### Case History

View previously processed cases.

---

# Mockable Features

These can be simulated.

---

### OCR

Mock OCR extraction.

Instead of:

```python
passport.pdf -> OCR
```

Use:

```python
passport.pdf
→ predefined JSON
```

---

### Sanctions Screening

Use:

```python
pep.json
```

instead of real APIs.

---

### Country Risk

Use local lookup file.

---

### Identity Verification

Rule-based matching.

No external provider.

---

### Financial Profiling

Synthetic calculations.

---

# Optional / Future

Leave out during hackathon.

* Continuous KYC
* Real AML APIs
* Real sanctions APIs
* Authentication
* Multi-tenancy
* Notifications
* Workflow assignments
* Email integrations

---

# 2. Implementation Priority

| Priority | Module            | Backend | Agents | Frontend | Mockable | Notes          |
| -------- | ----------------- | ------- | ------ | -------- | -------- | -------------- |
| P0       | Case Model        | Yes     | No     | No       | No       | Foundation     |
| P0       | Document Upload   | Yes     | No     | Yes      | No       | Entry point    |
| P0       | Agent Framework   | Yes     | Yes    | No       | No       | Core challenge |
| P0       | Agent Activity UI | Yes     | Yes    | Yes      | No       | Demo critical  |
| P0       | Evidence System   | Yes     | Yes    | Yes      | No       | Explainability |
| P0       | Risk Engine       | Yes     | Yes    | Yes      | No       | Core value     |
| P0       | Decision Center   | Yes     | Yes    | Yes      | No       | Final output   |
| P1       | Human Review      | Yes     | No     | Yes      | No       | HITL           |
| P1       | Case History      | Yes     | No     | Yes      | No       | Replay         |
| P2       | Audit Logs        | Yes     | No     | Yes      | Partial  | Nice polish    |
| P3       | Analytics Screen  | No      | No     | Yes      | Yes      | Optional       |

---

# 3. Implementation Tasks

---

# Module 1 — Project Foundation

## Tasks

Create notebook sections:

```python
1_config
2_models
3_storage
4_agents
5_orchestrator
6_ui
```

---

## Backend Entities

* Case
* Evidence
* AgentRun
* RiskAssessment
* Review

---

## Tests

* Model validation
* JSON serialization

---

# Module 2 — Data Models

## Create Pydantic Models

```python
Case
Document
AgentRun
Evidence
RiskAssessment
Decision
Review
```

---

## Storage Layer

Functions:

```python
save_case()

load_case()

list_cases()

append_evidence()

append_agent_run()
```

---

## Tests

Create case

Load case

Update case

---

# Module 3 — Agent Framework

## Base Agent Class

```python
class BaseAgent:
```

Methods:

```python
run()

validate_input()

generate_output()
```

---

## Agent Registry

```python
AGENTS = {}
```

---

## Tests

Agent registration

Agent execution

Failure handling

---

# Module 4 — Document Agent

Purpose:

Extract entities.

---

## Input

Uploaded documents

---

## Output

```json
{
 "name": "...",
 "dob": "...",
 "address": "..."
}
```

---

## Prompt

Extract customer identity fields.

Return JSON only.

---

## Evidence

Create evidence entry.

---

## Tests

Document upload

Entity extraction

---

# Module 5 — Identity Agent

Purpose:

Verify consistency.

---

Checks

* Name match
* DOB match
* Address match

---

Output

```json
{
 "verified": true,
 "confidence": 0.92
}
```

---

# Module 6 — Enrichment Agent

Purpose

Generate:

* Country risk
* Occupation risk

---

Input

Customer profile

---

Output

Evidence entries

---

# Module 7 — Screening Agent

Purpose

PEP detection.

---

Input

Customer profile

---

Data

```python
pep.json
```

---

Output

```json
{
 "pep_match": true
}
```

---

# Module 8 — Financial Agent

Purpose

Generate:

```json
{
 "income_band": "medium",
 "financial_risk": "low"
}
```

---

Mocked.

---

# Module 9 — Risk Agent

Purpose

Generate score.

---

Rule Based

```python
score =
pep_score +
country_score +
verification_score
```

---

Output

```json
{
 "risk_score":72
}
```

---

## Evidence

Must explain score.

---

# Module 10 — Decision Agent

Purpose

Generate recommendation.

---

Rules

```python
0-30

APPROVE
```

```python
31-70

REVIEW
```

```python
71-100

ESCALATE
```

---

Output

Decision object.

---

# Module 11 — Orchestrator

Most important module.

---

Function

```python
run_kyc_case()
```

---

Flow

```text
Document Agent
 ↓
Identity Agent
 ↓
Enrichment Agent
 ↓
Screening Agent
 ↓
Financial Agent
 ↓
Risk Agent
 ↓
Decision Agent
```

---

Responsibilities

* Execute agents
* Capture outputs
* Capture evidence
* Update UI status

---

Tests

Full run

Failure handling

---

# Module 12 — Agent Activity UI

Screen:

Agent Activity

---

Components

Timeline

Agent cards

Progress indicators

Logs

---

Updates

Live after each agent.

---

# Module 13 — Evidence Dashboard

Display

Evidence cards

Confidence scores

Sources

Agent outputs

---

Tests

Evidence rendering

Sorting

Filtering

---

# Module 14 — Decision Center

Display

Risk score

Recommendation

Confidence

---

Actions

Approve

Reject

Escalate

---

Tests

Decision rendering

Review actions

---

# Module 15 — Case History

Display

Case list

Case details

Replay evidence

---

Tests

Load saved case

Replay timeline

---

# API Endpoints

Notebook MVP

No REST APIs required.

Use Python functions.

---

Equivalent Service Layer

```python
create_case()

run_kyc()

get_case()

list_cases()

review_case()
```

---

# 4. Timeline & Dependencies

---

## Phase 1

Foundation

4 hours

Deliverables

* Models
* Storage
* Demo datasets

---

## Phase 2

Agent System

8 hours

Deliverables

* All agents
* Orchestrator

---

Dependency

Requires Phase 1.

---

## Phase 3

Frontend

6 hours

Deliverables

* Gradio tabs
* Upload flow
* Decision Center

---

Dependency

Requires Phase 2.

---

## Phase 4

Explainability

4 hours

Deliverables

* Evidence dashboard
* Timeline

---

## Phase 5

Polish

2 hours

Deliverables

* Styling
* Error states
* Demo scenarios

---

# 5. Hackathon Optimization

## Build For Real

* Upload flow
* Agent orchestration
* Evidence generation
* Risk scoring
* Human review

---

## Mock

* OCR
* AML APIs
* PEP APIs
* Country databases
* Financial databases

---

## Ignore

* Login
* RBAC
* Notifications
* Background jobs

---

# Minimum Demo Pipeline

```text
Upload Docs

↓

Document Agent

↓

Screening Agent

↓

Risk Agent

↓

Decision Agent

↓

Human Review
```

Even this alone is demoable.

---

# 6. Testing Plan

## Unit Tests

Models

Storage

Risk calculations

Decision logic

---

## Agent Validation

Each agent:

Input

Expected Output

Confidence

Evidence

---

## Integration Tests

Run full pipeline.

Verify:

Evidence created

Decision generated

Case saved

---

## End-to-End

Scenario 1

Low Risk

Expected

APPROVE

---

Scenario 2

PEP Match

Expected

REVIEW

---

Scenario 3

High Risk

Expected

ESCALATE

---

# Edge Cases

Missing passport

Corrupt file

Agent timeout

Empty extraction

---

# 7. Deployment & DevOps

## Local Environment

Notebook

Gradio

vLLM

---

## Required Startup

```python
BASE_URL=http://localhost:8000/v1
OPENAI_API_KEY=abc-123
```

---

## Model Server

```bash
vllm serve Qwen/Qwen3-4B \
--served-model-name Qwen3-4B \
--api-key abc-123 \
--port 8000 \
--enable-auto-tool-choice \
--tool-call-parser hermes
```

---

## Logging

Save:

```python
logs/
```

---

## Persistence

```python
data/cases/
```

JSON files.

---

# 8. Deliverables & Success Criteria

## MVP Deliverables

Working notebook

Gradio UI

Agent orchestration

Evidence dashboard

Decision center

Case history

---

## AI Deliverables

7 functioning agents

Shared case context

Evidence generation

Risk scoring

Decision generation

---

## Demo Success Criteria

Upload documents.

Watch agents execute.

View evidence.

Inspect risk score.

Human review decision.

Replay investigation.

---


## Judge Success Criteria

Clearly demonstrates:

✓ Agentic orchestration

✓ Explainability

✓ Human-in-the-loop governance

✓ KYC decisioning

✓ Auditability

✓ Local AMD-hosted LLM workflow

The demo should reach a final KYC decision within 30–60 seconds while visibly showing each agent contributing evidence toward the outcome.
