# Suffolk Construction – Agent Bricks Safety Demo

Demo assets and runbook for showcasing **Databricks Agent Bricks** to Suffolk Construction using a **high-risk safety observations** use case. The demo uses **Information Extraction**, **Knowledge Assistant**, a **Genie space** over extracted observation data (counts, breakdowns, trends), and an optional **Multi-Agent Supervisor** that coordinates all three, with emphasis on **tracing**, **evaluation**, and **automatic improvement from human feedback (ALHF)**.

## What’s in this repo

| Path | Description |
|------|-------------|
| **data/safety_observations/** | 10 sample safety observation / near-miss / inspection reports (text) for the Information Extraction brick. |
| **data/safety_policies/** | 7 Suffolk-style safety SOPs (leading edge, LOTO, excavation, silica, MEWP, hot work, electrical/PPE) for the Knowledge Assistant brick. |
| **schema/** | Extraction JSON schema, Delta table DDL for Genie, Genie space instructions, and task descriptions for Extraction, Knowledge Assistant, and **Supervisor Agent**. |
| **evaluation/** | Expected extractions (JSON) and sample Q&A pairs for evaluation and benchmarking. |
| **docs/DEMO_RUNBOOK.md** | Step-by-step runbook for data prep, brick setup, demo flow, and talking points in Databricks. |
| **docs/MULTI_AGENT_SUPERVISOR.md** | Multi-Agent Supervisor setup (Extractor, Policy Assistant, **Genie**), unified narrative, and example questions. |
| **docs/GENIE_SAFETY_ANALYTICS.md** | Genie: Delta table DDL, space setup, populating from extraction, **original queries and scenarios** (counts, breakdowns, trends), and adding Genie to the Supervisor. |

## Quick start

1. **Use the runbook:** Follow [docs/DEMO_RUNBOOK.md](docs/DEMO_RUNBOOK.md) for:
   - Uploading data to Unity Catalog volumes
   - Creating and configuring the Information Extraction and Knowledge Assistant agents
   - Running the demo (extraction → evaluation → Q&A → ALHF)
   - Talking points and differentiators

2. **Load data in Databricks:** Upload `data/safety_observations/` and `data/safety_policies/` to Unity Catalog volumes (or equivalent) so Agent Bricks can use them.

3. **Configure the bricks:** Use the task descriptions and schema in `schema/` when defining each agent in the Agent Bricks UI.

## Demo highlights

- **Use case:** Turn unstructured safety observation reports into structured data; answer policy questions over Suffolk’s safety manuals with citations; and ask **counts, breakdowns, and trends** over that extracted data via a Genie space. A **Supervisor** routes to the Extractor, Policy Assistant, or **Safety Analytics (Genie)** so one assistant handles “extract this report,” “what’s our procedure?,” “how many incidents?” or “break down by hazard type.”
- **Differentiators:** Full **tracing** of agent steps; **automatic, task-aware evaluation**; **ALHF**; **Genie over extracted data** for natural-language analytics; and **multi-agent orchestration** (one entry point, automatic routing to extraction, policy, or analytics).

## References

- [Introducing Agent Bricks (Databricks Blog)](https://www.databricks.com/blog/introducing-agent-bricks)
- [ALHF case study – Knowledge Assistant](https://www.databricks.com/blog/agent-learning-human-feedback-alhf-databricks-knowledge-assistant-case-study)
- [Agent Bricks – Information Extraction](https://docs.databricks.com/aws/en/generative-ai/agent-bricks/key-info-extraction)
- [Agent Bricks – Knowledge Assistant](https://docs.databricks.com/aws/en/generative-ai/agent-bricks/knowledge-assistant)
- [Agent Bricks – Supervisor Agent (multi-agent)](https://docs.databricks.com/aws/en/generative-ai/agent-bricks/multi-agent-supervisor)
