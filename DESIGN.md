# design.md

# VerifyIQ — Agentic KYC Intelligence Platform

Version: 1.0

---

# Product Design Philosophy

## Product Category

Enterprise FinTech + Compliance + AI Agent Platform

The product is not a consumer application.

It is a compliance operations workspace where trust, explainability, and auditability are more important than visual creativity.

---

## Primary Users

### Compliance Analyst

Reviews customer onboarding cases.

Needs:

* Fast decision making
* Clear evidence
* Minimal cognitive load

---

### Compliance Reviewer

Handles escalated cases.

Needs:

* Confidence in AI outputs
* Full explainability
* Audit-ready evidence

---

### Auditor

Reviews historical investigations.

Needs:

* Transparency
* Traceability
* Decision reconstruction

---

## UX Goals

### Primary

Make AI decisions understandable.

### Secondary

Show agent collaboration.

### Tertiary

Enable fast human approval.

---

## Emotional Goals

Users should feel:

* In control
* Informed
* Confident
* Trusting

Never:

* Surprised
* Confused
* Overwhelmed

---

## Brand Personality

Professional

Analytical

Transparent

Trustworthy

Modern Enterprise

Not playful.

Not futuristic.

Not consumer-focused.

---

# Theme

## Primary Mode

Dark Mode

Reason:

* Better demo impact
* Better agent activity visualization
* Better dashboards

---

## Secondary Mode

Light Mode

Optional.

Not required for MVP.

---

# Design Inspiration

## Primary Reference

Stripe Dashboard

Copy:

* Information density
* Table layouts
* Status indicators
* Audit views

Do NOT copy:

* Billing workflows

---

## Secondary Reference

Linear

Copy:

* Activity timelines
* Clean layouts
* Compact information architecture

Do NOT copy:

* Minimal contrast patterns

---

## Third Reference

Persona

Copy:

* Identity verification UI
* Evidence presentation
* Risk displays

Do NOT copy:

* Customer onboarding marketing UX

---

## Fourth Reference

Retool

Copy:

* Internal tool patterns
* Data inspection interfaces

Do NOT copy:

* Heavy form-builder feel

---

## Fifth Reference

Vercel

Copy:

* Status indicators
* Operational dashboards

Do NOT copy:

* Developer-centric terminology

---

# Design Tokens — Colors

## Brand

--color-brand-primary: #3B82F6
Usage:
Primary CTA

---

--color-brand-secondary: #2563EB
Usage:
Hover states

---

## Background

--color-bg-primary: #0B1220

Main app background

---

--color-bg-secondary: #111827

Panels

---

--color-bg-tertiary: #1F2937

Cards

---

## Surfaces

--color-surface: #111827

---

--color-surface-hover: #1F2937

---

## Borders

--color-border-primary: #374151

--color-border-secondary: #4B5563

---

## Text

--color-text-primary: #F9FAFB

--color-text-secondary: #D1D5DB

--color-text-muted: #9CA3AF

---

## Success

--color-success: #10B981

Usage:

Approved

Verified

Passed

---

## Warning

--color-warning: #F59E0B

Usage:

Review Required

---

## Error

--color-error: #EF4444

Usage:

Escalated

Failed Verification

---

## Info

--color-info: #3B82F6

Usage:

Agent Updates

---

## Risk Scale

Low Risk:
#10B981

Medium Risk:
#F59E0B

High Risk:
#EF4444

---

# Typography

## Font Family

Primary

Inter

Fallback

system-ui

---

## Mono

JetBrains Mono

Used for:

* IDs
* Confidence values
* JSON evidence

---

# Type Scale

Display

48px
Weight 700

---

H1

36px
Weight 700

---

H2

30px
Weight 600

---

H3

24px
Weight 600

---

H4

20px
Weight 600

---

Body Large

16px
Weight 400

---

Body

14px
Weight 400

---

Caption

12px
Weight 400

---

Tiny

11px
Weight 500

---

Line Heights

Headings:
1.2

Body:
1.6

---

# Spacing & Layout

Base Unit

4px

---

Scale

4
8
12
16
20
24
32
40
48
64

---

Max Content Width

1600px

---

Dashboard Padding

24px

---

Card Padding

16px

---

Section Gap

24px

---

# Border Radius

Buttons

10px

---

Inputs

10px

---

Cards

14px

---

Tables

12px

---

Modals

16px

---

# Elevation

Level 1

0 1px 2px rgba(0,0,0,0.2)

---

Level 2

0 4px 12px rgba(0,0,0,0.3)

---

Level 3

0 8px 24px rgba(0,0,0,0.4)

Used for:

* Modals
* Drawers

---

# Component System

# Buttons

## Primary

Blue background

White text

Used for:

* Run KYC
* Approve

---

## Secondary

Outlined

Used for:

* View Evidence

---

## Danger

Red

Used for:

* Reject
* Escalate

---

# Inputs

Standard enterprise form inputs.

Height:

44px

Label always visible.

Never use placeholder-only labels.

---

# File Upload Component

Critical component.

Display:

Upload Zone

Passport.pdf ✓

UtilityBill.pdf ✓

---

States:

Idle

Uploading

Uploaded

Error

---

# Tabs

Top Navigation

Customer Onboarding

Agent Activity

Evidence Dashboard

Decision Center

Case History

---

Active Tab

Blue underline

Bold label

---

# Cards

Primary container pattern.

Used for:

* Risk score
* Agent status
* Evidence

---

# Agent Status Card

Contains:

Agent Name

Status

Confidence

Execution Time

---

Status Colors

Pending → Gray

Running → Blue

Completed → Green

Failed → Red

---

# Evidence Panel

Most important component.

Structure:

Finding

Confidence

Evidence Source

Supporting Data

---

Example:

PEP Match Found

Confidence: 88%

Source: Mock Dataset

---

# Risk Score Component

Large central display.

Example:

72

Review Required

---

Color Rules

0-30

Green

---

31-70

Amber

---

71-100

Red

---

# Human Review Panel

Contains:

Approve

Reject

Escalate

Request Documents

---

Must remain visible near decision.

---

# Timeline Component

Critical for demo.

Display:

Document Agent

↓

Identity Agent

↓

Screening Agent

↓

Risk Agent

↓

Decision Agent

---

Each item:

Status

Timestamp

Evidence Link

---

# Toast Notifications

Success

Green

---

Warning

Amber

---

Error

Red

---

# Loading States

Agent execution should appear sequential.

Never show a generic spinner.

Display:

✓ Document Agent

✓ Identity Agent

⟳ Screening Agent

Pending Risk Agent

---

This creates perceived intelligence.

---

# Empty States

Customer Onboarding

"Upload customer documents to begin."

---

Evidence Dashboard

"No evidence available yet."

---

Case History

"No completed investigations."

---

# Error States

Document Extraction Failed

Show:

Retry

Upload New Document

---

Model Offline

Show:

Reconnect Model

Retry

---

# Data Visualization

## Risk Gauge

Primary visualization.

Display:

0–100

Color-coded

---

## Agent Progress Tracker

Horizontal pipeline.

Document → Identity → Screening → Risk → Decision

---

## Confidence Indicator

Progress bar

Color coded

Green > 80

Amber 50-80

Red < 50

---

## Screening Results

Badge layout.

Examples:

PEP Match

Sanctions Match

Country Risk

---

# Page Templates

# Customer Onboarding

Layout

Two-column

Left

Document Upload

Right

Customer Summary

Bottom

Run KYC Button

---

# Agent Activity

Layout

Full-width

Agent Timeline

Execution Log

Current Status

---

# Evidence Dashboard

Layout

3 Columns

Evidence List

Evidence Detail

Agent Trace

---

# Decision Center

Layout

Centered

Risk Score

Recommendation

Reviewer Actions

---

# Case History

Layout

Table

Columns:

Case ID

Customer

Risk Score

Status

Date

---

# Imagery

Photography

None

---

Illustrations

Minimal

Enterprise style only

---

Icons

Lucide Icons

Recommended

---

Agent Icons

Document Agent → File

Identity Agent → Shield

Screening Agent → Search

Risk Agent → Alert Triangle

Decision Agent → Check Circle

---

# Accessibility

Minimum Contrast

WCAG AA

---

Text

Never below 12px

---

Focus States

2px blue outline

---

Keyboard Support

All controls navigable

---

Screen Reader Labels

Required on:

Buttons

Inputs

Uploads

---

# Responsive Design

# Desktop

Primary target

1440px+

Optimized

---

# Tablet

Collapse panels

Keep tabs visible

---

# Mobile

Not required

Hackathon only

Support basic viewing

---

# Do's and Don'ts

## Do

Show evidence near decisions.

Show confidence scores.

Show agent execution progress.

Use color consistently.

Keep actions obvious.

---

## Don't

Hide evidence.

Use AI jargon.

Use excessive animations.

Use neon cyberpunk themes.

Create mystery around decisions.

---

# Agent Prompt Guide

When generating UI:

1. Use dark enterprise dashboard aesthetics.
2. Use blue as primary action color.
3. Use green/amber/red risk indicators.
4. Risk score must be prominent.
5. Evidence panels must always accompany AI decisions.
6. Agent execution should appear as a visual timeline.
7. Human review actions must remain visible.
8. Tables should resemble Stripe-style dashboards.
9. Prioritize readability over visual complexity.
10. Design for compliance operations, not consumers.

---

# Quick Start CSS Variables

:root {
--color-bg-primary: #0B1220;
--color-bg-secondary: #111827;
--color-surface: #1F2937;

--color-primary: #3B82F6;
--color-success: #10B981;
--color-warning: #F59E0B;
--color-error: #EF4444;

--color-text-primary: #F9FAFB;
--color-text-secondary: #D1D5DB;
--color-text-muted: #9CA3AF;

--radius-card: 14px;
--radius-button: 10px;
--radius-input: 10px;
}

---

# Tailwind Theme Extension

colors:
primary: "#3B82F6"
success: "#10B981"
warning: "#F59E0B"
danger: "#EF4444"
surface: "#111827"
background: "#0B1220"

borderRadius:
card: "14px"
button: "10px"

fontFamily:
sans: ["Inter"]
mono: ["JetBrains Mono"]

---

# MVP Design Priority

If development time is limited:

1. Customer Onboarding
2. Agent Activity Timeline
3. Evidence Dashboard
4. Risk Score Component
5. Human Review Panel
6. Case History

Everything else is secondary.

The strongest demo is not visual polish; it is making the agent reasoning, evidence trail, risk assessment, and human oversight immediately understandable within 30 seconds of viewing the application.
