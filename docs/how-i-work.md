---
description: Engineering practices and AI-assisted workflow of a hands-on data engineer.
---

# How I work

## Hands-on and end to end

I like the build. I'd rather ship a small working version, learn from it and improve it than plan for a long time. I carry work from design through ingestion, transformation and visualization, so I understand where each choice shows up downstream.

## Engineering practices

- **Everything as code.** Infrastructure, pipelines and dashboards live in version control and are promoted through environments.
- **Tests as guardrails.** Contract tests on upstream data, and data-quality checks that run on every change.
- **Safe change.** Side-by-side builds, rehearsed cutovers and written rollback plans.
- **Write it down.** Runbooks, conventions and decision notes so the next person (or agent) can pick the work up.

## AI in my workflow

I'm bullish on AI for engineering. I use agentic coding tools daily and run both local and cloud models, choosing on privacy, cost and fit for the task.

- Repos carry versioned `AGENTS.md` guidance so agents follow the project's conventions.
- Tests and review stay the guardrails, whoever or whatever wrote the change.
- Sensitive data stays local, and cloud models are used where the data allows it.

<!-- TODO: add one small public example, e.g. a repo or write-up on choosing local vs cloud models -->
