# Suffolk Construction – Agent Bricks Safety Demo

Demo assets and runbook for showcasing **Databricks Agent Bricks** to Suffolk Construction using a **high-risk safety observations** use case. The demo uses two bricks—**Information Extraction** and **Knowledge Assistant**—and emphasizes **tracing**, **evaluation**, and **automatic improvement from human feedback (ALHF)**.

## What’s in this repo

| Path | Description |
|------|-------------|
| **data/safety_observations/** | 10 sample safety observation / near-miss / inspection reports (text) for the Information Extraction brick. |
| **data/safety_policies/** | 7 Suffolk-style safety SOPs (leading edge, LOTO, excavation, silica, MEWP, hot work, electrical/PPE) for the Knowledge Assistant brick. |
| **schema/** | Extraction JSON schema, extraction task description, and Knowledge Assistant task description for pasting into Agent Bricks. |
| **evaluation/** | Expected extractions (JSON) and sample Q&A pairs for evaluation and benchmarking. |
| **docs/DEMO_RUNBOOK.md** | Step-by-step runbook for data prep, brick setup, demo flow, and talking points in Databricks. |

## Quick start

1. **Use the runbook:** Follow [docs/DEMO_RUNBOOK.md](docs/DEMO_RUNBOOK.md) for:
   - Uploading data to Unity Catalog volumes
   - Creating and configuring the Information Extraction and Knowledge Assistant agents
   - Running the demo (extraction → evaluation → Q&A → ALHF)
   - Talking points and differentiators

2. **Load data in Databricks:** Upload `data/safety_observations/` and `data/safety_policies/` to Unity Catalog volumes (or equivalent) so Agent Bricks can use them.

3. **Configure the bricks:** Use the task descriptions and schema in `schema/` when defining each agent in the Agent Bricks UI.

## Demo highlights

- **Use case:** Turn unstructured safety observation reports into structured data (hazard type, severity, location, corrective action, etc.) and answer policy questions over Suffolk’s safety manuals with cited answers.
- **Differentiators:** Full **tracing** of agent steps; **automatic, task-aware evaluation**; and **ALHF**—improvement from natural language feedback from safety experts without rebuilding the agent.

## References

- [Introducing Agent Bricks (Databricks Blog)](https://www.databricks.com/blog/introducing-agent-bricks)
- [ALHF case study – Knowledge Assistant](https://www.databricks.com/blog/agent-learning-human-feedback-alhf-databricks-knowledge-assistant-case-study)
- [Agent Bricks – Information Extraction](https://docs.databricks.com/aws/en/generative-ai/agent-bricks/key-info-extraction)
- [Agent Bricks – Knowledge Assistant](https://docs.databricks.com/aws/en/generative-ai/agent-bricks/knowledge-assistant)
