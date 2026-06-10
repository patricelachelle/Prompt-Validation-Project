# Prompt Validation Project

This repository showcases a compact AI quality-assurance workflow for two realistic enterprise scenarios:

- Product operations triage, where noisy bug reports need consistent severity and taxonomy assignment.
- Benefits eligibility validation, where model outputs must stay aligned with rule-based thresholds and operational workflow states.

For a recruiter or hiring manager, this project demonstrates how I turn vague LLM behavior into something measurable, reviewable, and operationally useful through prompts, Python validation harnesses, SQL reporting, and artifact-driven analysis.

## What This Project Demonstrates

- Prompt engineering with explicit guardrails and few-shot examples.
- Python-based validation harnesses for catching classification drift.
- SQL analysis for tracking model accuracy and failure rates at scale.
- Business-minded QA thinking across risk, routing, compliance, and edge cases.
- Clear documentation of outputs instead of treating AI work as a black box.

## Repository Contents

### `validation_engine_prodops.py`
Simulates a product operations triage queue and compares baseline model classifications against a stricter ground-truth taxonomy. This is useful for identifying when a model downplays crashes, misroutes functional issues, or misses privacy/security escalation signals.

### `validation_engine_benefits.py`
Reads a localized Excel caseload and applies deterministic validation logic to either:

- benefits income-limit decisions, or
- document-workflow status checks

This shows how AI-related workflows can be audited with standard Python data tooling and concrete business rules.

### `validation_queries.sql`
Contains reporting queries that calculate failure counts, model accuracy percentages, and critical miss patterns for both benefits and product-operations evaluation streams.

### `PROMPTS.txt`
Includes the prompt frameworks used to constrain model behavior for both domains, with clear taxonomy boundaries, operational guardrails, and few-shot examples.

### `FebruaryCaseloadWithUpdatedCases.xlsx`
Local sample dataset used by the benefits validation engine.

## Screenshots

### 1. Benefits Taxonomy Prompt Design
This prompt artifact shows how the evaluation rules are constrained before the model ever produces an answer. It emphasizes household-specific thresholds, explicit output tokens, and regression-protection examples.

![Benefits taxonomy disambiguation prompt](BENEFITS%20TAXONOMY%20DISAMBIGUATION.png)

### 2. ProdOps Triage Prompt Design
This prompt focuses on real-world bug routing: distinguishing security issues from crashes, feature defects, and UI issues while preventing misleading keywords from skewing classification.

![Bug categorization and triage prompt](BUG%20CATEGORIZATION%20AND%20TRIAGE.png)

### 3. Product Operations Validation Output
The triage validation engine surfaces logical drift between baseline model outputs and the expected operational taxonomy. In this run, every sample ticket exposes a classification mismatch, which is exactly the kind of regression signal a QA workflow should catch early.

![ProdOps validation engine output](validation_engine_prodops.png)

### 4. Benefits Validation Output
The benefits engine demonstrates a second validation path against a 53-record local caseload. In the captured run, the workflow audit confirms there were no pending cases left idling after documents were received.

![Benefits validation engine output](validation_engine_benefits.png)

### 5. SQL Accuracy Reporting
The SQL layer translates validation logic into dashboard-ready metrics, including total cases evaluated, systematic failures, critical security misses, and accuracy percentages by queue or taxonomy target.

![Validation SQL queries](validation_queries.png)

## Why This Matters

Many AI demos stop at generation. This project focuses on the harder and more valuable layer after generation:

- defining what "correct" means,
- measuring drift against business rules,
- separating low-risk errors from critical ones, and
- making model behavior inspectable by operations teams

That combination is directly relevant to AI QA, prompt engineering, operations analytics, trust and safety, product operations, and applied AI roles.

## Tech Stack

- Python
- Pandas
- OpenPyXL
- SQL
- Excel-based local datasets
- Prompt engineering / LLM evaluation design

## Running The Project

### Prerequisites

- Python 3.11+
- A local virtual environment
- Installed dependencies from `requirements.txt`

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the product operations validator

```bash
python validation_engine_prodops.py
```

### Run the benefits validator

```bash
python validation_engine_benefits.py
```

## Recruiter-Friendly Summary

If you are reviewing this project quickly, the headline is simple: this is a practical example of applied AI validation work. Instead of asking a model to "be smarter," the project creates measurable rules, testable outputs, and operational reporting that help teams trust or challenge model behavior in production-like workflows.
