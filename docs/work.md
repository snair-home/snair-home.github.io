---
description: A public data engineering demo (DuckDB, MotherDuck, dbt, GitHub Actions) with a live dashboard, plus six generalized cloud and data initiatives.
---

# Selected work

Each item follows the same shape: the problem, the approach, the stack and the outcome. The first is a public project you can inspect. The other six come from professional work, and their details are generalized on purpose.

## Public project: data-platform-demo

**Links.** [Live dashboard](https://snair-home.github.io/data-platform-demo/) · [Source code](https://github.com/snair-home/data-platform-demo) · [Agent-readable summary](https://snair-home.github.io/data-platform-demo/llms.txt)

**Problem.** Show a complete data pipeline in one small, open repository: ingestion, transformation, quality gates, orchestration and an interactive dashboard, built the way I would build it at work.
**Approach.** Public NYC TLC yellow taxi trip records are ingested into DuckDB and MotherDuck, transformed with dbt into contract-enforced marts, and guarded by singular data tests, including a reject-rate threshold that fails the build. GitHub Actions runs the pipeline daily, then publishes a static site. The dashboard runs DuckDB-WASM in the visitor's browser, so filters and a SQL console work without a server. Pull requests run the same pipeline on synthetic data with no secrets. Design choices are recorded as short decision records in the repository.
**Stack.** Python, DuckDB, MotherDuck, dbt, DuckDB-WASM, Chart.js, GitHub Actions, GitHub Pages.
**Outcome.** A live, daily-refreshed dashboard over millions of trip records, with a plain-text summary for agents and a green-or-red quality gate on every change.

```mermaid
flowchart LR
    S[NYC TLC trip files] --> L[Python load]
    L --> M[(MotherDuck)]
    M --> D[dbt models and tests]
    D --> E[CSV export]
    E --> W[Static site, DuckDB-WASM in browser]
    G[GitHub Actions, daily] -.runs.-> L
```

*Diagram, in words: public trip files are loaded by Python into MotherDuck, transformed and tested by dbt, exported as CSV, and served as a static site whose dashboard queries the data in the browser. GitHub Actions runs the whole chain daily.*

---

## Generalized professional work

## 1. On-premises to AWS migration

**Problem.** A legacy on-premises system needed to move to AWS with limited downtime and a fixed budget.
**Approach.** Phased plan with a staging environment, rehearsed cutover and a written restore runbook. Infrastructure defined as code from the start, and risk controls agreed with stakeholders before each phase.
**Stack.** Terraform, EC2, RDS (SQL Server), S3, ALB, IAM.
**Outcome.** Multi-million-dollar program delivered through a controlled production cutover. <!-- TODO: add a shareable metric, e.g. downtime window, systems moved -->

```mermaid
flowchart LR
    A[On-prem system] --> B[Staging on AWS]
    B --> C{Rehearsed cutover}
    C --> D[Production on AWS]
    C -.rollback plan.-> A
```

*Diagram, in words: on-prem system → staging on AWS → rehearsed cutover → production on AWS, with a rollback path back to on-prem.*

## 2. Serverless ingestion framework

**Problem.** Many source systems exposing APIs needed reliable, repeatable ingestion into a central store.
**Approach.** Config-driven pipelines on ECS Fargate and Lambda, with one secret per pipeline in Secrets Manager and shared conventions for naming, logging and retries.
**Stack.** Python, ECS Fargate, Lambda, S3, Secrets Manager, CloudWatch.
**Outcome.** A consistent pattern that makes adding a new pipeline a configuration task rather than a new build.

```mermaid
flowchart LR
    S[Source APIs] --> I[Fargate / Lambda ingestion]
    I --> R[(S3 raw)]
    R --> T[dbt transforms]
    T --> W[(Reporting DB)]
    W --> V[BI dashboards]
```

*Diagram, in words: source APIs → Fargate/Lambda ingestion → raw data in S3 → dbt transforms → reporting database → BI dashboards.*

## 3. Reporting layer with contract tests

**Problem.** Reports depended on upstream data whose shape and quality could change without notice.
**Approach.** dbt models from production to reporting databases, with upstream contract tests, deterministic deduplication, side-by-side models for safe cutovers, and failed-test results stored in tables so they can be inspected.
**Stack.** dbt, SQL Server, Python, shell.
**Outcome.** Changes ship with confidence, and data-quality issues are caught and explained before consumers see them.

## 4. Cloud governance baselines

**Problem.** Backup, tagging and security settings varied across many separately managed stacks.
**Approach.** Applied backup, lifecycle and threat-detection baselines across stacks through infrastructure as code, reconciled live resources with Terraform state, and gave each shared resource a single owning stack.
**Stack.** Terraform, AWS Backup, GuardDuty, S3 lifecycle rules.
**Outcome.** Consistent protection across the estate with less drift and clearer ownership.

## 5. Secure data sharing for external partners

**Problem.** Partners outside AWS needed programmatic access to data files without sharing cloud credentials.
**Approach.** API Gateway with a Lambda authorizer and Secrets Manager–backed credentials, a defined rotation policy, an onboarding guide, and a smoke-test script.
**Stack.** API Gateway, Lambda, S3, Secrets Manager, Terraform.
**Outcome.** A reusable pattern for onboarding the next partner quickly and safely.

```mermaid
flowchart LR
    P[Partner client] --> G[API Gateway]
    G --> A[Lambda authorizer]
    A --> K[(Secrets Manager)]
    G --> L[Lambda: list / get files]
    L --> B[(S3)]
```

*Diagram, in words: partner client → API Gateway → Lambda authorizer (checks credentials in Secrets Manager) → Lambda that lists and fetches files → S3.*

## 6. Scripted BI migration

**Problem.** Dozens of legacy dashboards had to move to a managed BI service, with access restricted by site.
**Approach.** Dashboards created in batches by script and promoted from dev to prod through one flag. Row-level security is driven from a database table, and viewer accounts are provisioned through SSO.
**Stack.** Python, AWS QuickSight, SQL, IAM Identity Center.
**Outcome.** A repeatable migration with access rules kept in data, not hand-edited per dashboard.
