# backend-schema.md

# VerifyIQ — Agentic KYC Intelligence Platform

Version: 1.0

---

# 1. Database Overview

## Database Type

MVP / Hackathon:

```text
SQLite + JSON Files
```

Future:

```text
PostgreSQL
```

---

## Data Architecture

The platform revolves around a single primary entity:

```text
Case
```

Every onboarding investigation creates one case.

Everything else is attached to the case:

```text
Case
├── Documents
├── Agent Runs
├── Evidence
├── Risk Assessment
├── Review
├── Decision
└── Audit Logs
```

---

## Data Ownership Model

```text
User
  ↓
Case
  ↓
Investigation Data
```

A case owns:

* uploaded documents
* extracted entities
* screening results
* risk assessments
* evidence
* decisions

---

## Multi-Tenant Strategy

Not required.

Single organization MVP.

Can be added later.

---

# 2. Entity Relationship Overview

```text
Users
  │
  └── Cases
         │
         ├── Documents
         │
         ├── Agent Runs
         │       │
         │       └── Agent Outputs
         │
         ├── Evidence
         │
         ├── Risk Assessments
         │
         ├── Reviews
         │
         ├── Decisions
         │
         └── Audit Logs
```

---

# Relationship Summary

## User → Cases

One-to-many

---

## Case → Documents

One-to-many

---

## Case → Agent Runs

One-to-many

---

## Agent Run → Agent Outputs

One-to-many

---

## Case → Evidence

One-to-many

---

## Case → Reviews

One-to-many

---

## Case → Decisions

One-to-many

---

## Case → Audit Logs

One-to-many

---

# 3. User & Authentication Tables

Authentication is optional in MVP.

Keep schema ready.

---

# users

Purpose:

Compliance analysts and reviewers.

## Columns

| Column     | Type         |
| ---------- | ------------ |
| id         | UUID         |
| email      | VARCHAR(255) |
| name       | VARCHAR(255) |
| role       | VARCHAR(50)  |
| status     | VARCHAR(50)  |
| created_at | TIMESTAMP    |
| updated_at | TIMESTAMP    |

---

## Allowed Roles

```text
ADMIN
ANALYST
REVIEWER
AUDITOR
```

---

## Indexes

```text
PRIMARY KEY(id)

UNIQUE(email)

INDEX(role)
```

---

## Example

```json
{
  "id": "usr_001",
  "email": "analyst@verifyiq.ai",
  "role": "ANALYST"
}
```

---

# user_sessions

Future table.

Not required for MVP.

---

# 4. Core Business Tables

# cases

Purpose:

Primary investigation record.

---

## Columns

| Column           | Type         |
| ---------------- | ------------ |
| id               | UUID         |
| case_number      | VARCHAR(50)  |
| customer_name    | VARCHAR(255) |
| status           | VARCHAR(50)  |
| assigned_user_id | UUID         |
| risk_score       | INTEGER      |
| recommendation   | VARCHAR(50)  |
| final_decision   | VARCHAR(50)  |
| created_at       | TIMESTAMP    |
| completed_at     | TIMESTAMP    |

---

## Status Values

```text
CREATED

PROCESSING

REVIEW_REQUIRED

APPROVED

REJECTED

ESCALATED
```

---

## Recommendation Values

```text
APPROVE

REVIEW

ESCALATE
```

---

## Indexes

```text
INDEX(status)

INDEX(case_number)

INDEX(created_at)
```

---

# documents

Purpose:

Uploaded KYC files.

---

## Columns

| Column            | Type         |
| ----------------- | ------------ |
| id                | UUID         |
| case_id           | UUID         |
| document_type     | VARCHAR(50)  |
| file_path         | TEXT         |
| file_name         | TEXT         |
| mime_type         | VARCHAR(100) |
| extraction_status | VARCHAR(50)  |
| uploaded_at       | TIMESTAMP    |

---

## Types

```text
PASSPORT

UTILITY_BILL

NATIONAL_ID

BUSINESS_DOCUMENT
```

---

## Indexes

```text
INDEX(case_id)

INDEX(document_type)
```

---

# extracted_entities

Purpose:

Structured customer information.

---

## Columns

| Column            | Type      |
| ----------------- | --------- |
| id                | UUID      |
| case_id           | UUID      |
| full_name         | TEXT      |
| date_of_birth     | DATE      |
| address           | TEXT      |
| nationality       | TEXT      |
| identifier_number | TEXT      |
| confidence_score  | FLOAT     |
| created_at        | TIMESTAMP |

---

## Notes

Stores OCR results.

---

# 5. AI & Agent Tables

# agents

Purpose:

Registry of available agents.

---

## Columns

| Column      | Type         |
| ----------- | ------------ |
| id          | UUID         |
| name        | VARCHAR(100) |
| description | TEXT         |
| version     | VARCHAR(50)  |
| active      | BOOLEAN      |

---

## Seed Records

```text
Document Agent

Identity Agent

Entity Resolution Agent

Enrichment Agent

Screening Agent

Financial Agent

Risk Agent

Decision Agent
```

---

# agent_runs

Purpose:

Track every agent execution.

---

## Columns

| Column            | Type        |
| ----------------- | ----------- |
| id                | UUID        |
| case_id           | UUID        |
| agent_id          | UUID        |
| status            | VARCHAR(50) |
| started_at        | TIMESTAMP   |
| completed_at      | TIMESTAMP   |
| execution_time_ms | INTEGER     |

---

## Status

```text
PENDING

RUNNING

COMPLETED

FAILED
```

---

# agent_outputs

Purpose:

Store outputs from agent execution.

---

## Columns

| Column       | Type      |
| ------------ | --------- |
| id           | UUID      |
| agent_run_id | UUID      |
| output_json  | JSON      |
| confidence   | FLOAT     |
| created_at   | TIMESTAMP |

---

## Example

```json
{
  "pep_match": true,
  "country_risk": "high"
}
```

---

# evidence

Purpose:

Explainability layer.

Most important table.

---

## Columns

| Column        | Type        |
| ------------- | ----------- |
| id            | UUID        |
| case_id       | UUID        |
| agent_run_id  | UUID        |
| title         | TEXT        |
| finding       | TEXT        |
| confidence    | FLOAT       |
| evidence_type | VARCHAR(50) |
| source        | TEXT        |
| created_at    | TIMESTAMP   |

---

## Example

```json
{
  "title": "PEP Match Found",
  "finding": "Customer matched PEP dataset",
  "confidence": 0.88
}
```

---

# risk_assessments

Purpose:

Risk scoring output.

---

## Columns

| Column       | Type        |
| ------------ | ----------- |
| id           | UUID        |
| case_id      | UUID        |
| score        | INTEGER     |
| risk_level   | VARCHAR(50) |
| factors_json | JSON        |
| created_at   | TIMESTAMP   |

---

## Risk Levels

```text
LOW

MEDIUM

HIGH
```

---

## Example

```json
{
  "score": 72,
  "risk_level": "HIGH"
}
```

---

# decisions

Purpose:

Final recommendation.

---

## Columns

| Column         | Type        |
| -------------- | ----------- |
| id             | UUID        |
| case_id        | UUID        |
| recommendation | VARCHAR(50) |
| confidence     | FLOAT       |
| rationale      | TEXT        |
| created_at     | TIMESTAMP   |

---

# 6. Workflow Tables

# reviews

Purpose:

Human review actions.

---

## Columns

| Column      | Type        |
| ----------- | ----------- |
| id          | UUID        |
| case_id     | UUID        |
| reviewer_id | UUID        |
| action      | VARCHAR(50) |
| notes       | TEXT        |
| created_at  | TIMESTAMP   |

---

## Actions

```text
APPROVE

REJECT

ESCALATE

REQUEST_DOCUMENTS
```

---

# status_history

Purpose:

Track workflow transitions.

---

## Columns

| Column     | Type        |
| ---------- | ----------- |
| id         | UUID        |
| case_id    | UUID        |
| old_status | VARCHAR(50) |
| new_status | VARCHAR(50) |
| changed_by | UUID        |
| changed_at | TIMESTAMP   |

---

# 7. Audit & Compliance Tables

# audit_logs

Purpose:

Regulatory audit trail.

---

## Columns

| Column        | Type         |
| ------------- | ------------ |
| id            | UUID         |
| case_id       | UUID         |
| user_id       | UUID         |
| action        | VARCHAR(255) |
| metadata_json | JSON         |
| created_at    | TIMESTAMP    |

---

## Example Actions

```text
DOCUMENT_UPLOADED

AGENT_STARTED

AGENT_COMPLETED

RISK_GENERATED

CASE_APPROVED

CASE_ESCALATED
```

---

# system_events

Purpose:

Internal debugging.

---

## Columns

| Column       | Type         |
| ------------ | ------------ |
| id           | UUID         |
| event_type   | VARCHAR(100) |
| payload_json | JSON         |
| created_at   | TIMESTAMP    |

---

# 8. File Storage Design

## Storage Structure

```text
data/

uploads/

  case_001/
      passport.pdf
      utility_bill.pdf

cases/

  case_001.json

audit/

  audit_logs.json
```

---

## Naming Convention

```text
CASEID_DOCUMENTTYPE_TIMESTAMP
```

Example:

```text
CASE001_PASSPORT_20260611.pdf
```

---

## Metadata Location

Stored in:

```text
documents
```

table.

---

## Retention

MVP:

Retain all uploaded files.

---

# 9. Sensitive Data Handling

# PII Fields

Encrypted at rest.

Fields:

```text
full_name

date_of_birth

address

identifier_number
```

---

# Compliance Fields

```text
screening_results

risk_assessments

decisions
```

Must be auditable.

Never delete.

---

# Masking Rules

UI Displays

```text
Passport:
XXXXXX1234

DOB:
1990-XX-XX
```

---

# 10. Indexing Strategy

# Primary

All IDs

---

# Case Search

```text
cases(case_number)

cases(status)
```

---

# Evidence Retrieval

```text
evidence(case_id)
```

---

# Review Queue

```text
cases(status, risk_score)
```

Composite Index

---

# Agent Analysis

```text
agent_runs(case_id)
```

---

# 11. Row Level Security

# Admin

Full access.

---

# Analyst

Can:

* create cases
* view cases
* upload documents

Cannot:

* modify audit logs

---

# Reviewer

Can:

* approve
* reject
* escalate

Cannot:

* delete evidence

---

# Auditor

Read-only access.

Everything visible.

Nothing editable.

---

# Agent Service

Can:

* create evidence
* create outputs
* create assessments

Cannot:

* approve cases

---

# 12. API Resource Mapping

```text
cases
→ /api/cases

documents
→ /api/documents

agents
→ /api/agents

evidence
→ /api/evidence

reviews
→ /api/reviews

risk_assessments
→ /api/risk

audit_logs
→ /api/audit
```

---

# 13. Event Architecture

## Events

```text
CaseCreated

DocumentUploaded

ExtractionCompleted

IdentityVerified

EntityResolved

EnrichmentCompleted

ScreeningCompleted

RiskCalculated

DecisionGenerated

ReviewStarted

ReviewCompleted

CaseApproved

CaseRejected

CaseEscalated
```

---

# 14. Seed Data Strategy

## Demo Users

```text
admin@verifyiq.ai

reviewer@verifyiq.ai

analyst@verifyiq.ai
```

---

## Demo Cases

### Case 1

Low Risk

Approved

---

### Case 2

PEP Match

Review Required

---

### Case 3

High Risk Geography

Escalated

---

## Demo Datasets

```text
pep.json

sanctions.json

country_risk.json
```

---

# 15. MVP Schema

## Must Build

```text
users

cases

documents

agent_runs

agent_outputs

evidence

risk_assessments

decisions

reviews

audit_logs
```

Total:

10 tables

---

## Can Mock

```text
agents
```

Hardcoded in Python.

---

## Future Tables

```text
user_sessions

system_events

ownership_structures

transaction_monitoring

continuous_kyc
```

---

# 16. Migration Strategy

Phase 1

```text
users

cases

documents
```

---

Phase 2

```text
agent_runs

agent_outputs

evidence
```

---

Phase 3

```text
risk_assessments

decisions

reviews
```

---

Phase 4

```text
audit_logs

system_events
```

---

# 17. Final Schema Summary

## Total MVP Tables

10

## Core Entity

```text
Case
```

Everything revolves around the case lifecycle.

---

## Key Relationships

```text
Case
├── Documents
├── Agent Runs
├── Evidence
├── Risk Assessments
├── Decisions
├── Reviews
└── Audit Logs
```

---

## Security Model

Role-based access:

* Admin
* Analyst
* Reviewer
* Auditor

PII encrypted.

Audit records immutable.

---

## Audit Model

Every meaningful action produces:

1. Audit Log
2. Evidence Record
3. Status History Entry

This ensures explainability, regulatory traceability, and replayability of every KYC investigation.

---

## Hackathon Recommendation

Do **not** start with PostgreSQL.

Implement these entities as:

```python
Pydantic Models
      +
SQLite
      +
JSON Files
```

inside the notebook.

The schema is already PostgreSQL-compatible, so migration later will be straightforward while keeping the MVP implementation extremely fast.
