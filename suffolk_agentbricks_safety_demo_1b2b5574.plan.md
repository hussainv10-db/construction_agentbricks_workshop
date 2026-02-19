---
name: Suffolk AgentBricks Safety Demo
overview: A demo plan for showcasing Databricks Agent Bricks to Suffolk Construction using a high-risk safety observations use case, with two bricks (Information Extraction and Knowledge Assistant) and clear emphasis on tracing, evaluation, and ALHF-driven automatic improvement.
todos: []
isProject: false
---

# Suffolk Construction Agent Bricks Demo Plan

## Demo objective

Show Suffolk Construction how Agent Bricks can turn **high-risk safety observations** (a real, high-stakes construction use case) into production-ready AI—using **two bricks** and highlighting what sets Agent Bricks apart: **tracing**, **evaluation**, and **automatic improvement from human feedback (ALHF)**.

---

## Use case: High-risk safety observations

**Problem**: Safety officers and superintendents deal with large volumes of unstructured data: field observation reports, near-miss write-ups, inspection notes, and corrective action logs. Finding patterns, extracting structured risk data, and answering “what does our policy say?” or “what happened in similar cases?” is manual and slow.

**Demo angle**: Use Agent Bricks to (1) **extract** structured risk data from observation text, and (2) **answer questions** over safety policies and past observations—then show how **feedback from a safety expert** improves the system without code or full retraining.

---

## Two bricks to showcase


| Brick                      | Role in demo                                                                                                                                                     | Suffolk benefit                                                                                  |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| **Information Extraction** | Turn sample safety observation reports / field notes into structured fields (e.g., hazard type, severity, location, date, corrective action, responsible party). | Replace manual data entry; feed dashboards and trend analysis; support audits and compliance.    |
| **Knowledge Assistant**    | Q&A over safety manuals, SOPs, and (optionally) past observation write-ups. Experts ask policy and precedent questions and get cited answers.                    | Instant access to “what’s our procedure?” and “what did we do in similar cases?” with citations. |


Both run on **Suffolk’s own data** in Databricks (Unity Catalog), so the demo is domain-specific and production-relevant.

---

## Differentiators to emphasize

### 1. Tracing and observability

- **What to show**: In Databricks, open the **Agent Bricks / Mosaic AI** evaluation and monitoring views (and MLflow where applicable). Walk through a single request and show:
  - Which documents or chunks were retrieved (Knowledge Assistant).
  - How the extraction agent produced each field (Information Extraction).
  - Latency and token usage per step.
- **Message**: “You can see every step the agent took—no black box. That’s critical for safety and compliance.”

### 2. Evaluation (automatic and task-aware)

- **What to show**: Agent Bricks **auto-generates** evaluation benchmarks from your task description and data (synthetic examples or custom LLM judges). Show:
  - A small **evaluation set** (e.g., 10–20 safety observations with expected extractions, or Q&A pairs from docs).
  - **Scores** for quality (and optionally cost) before and after optimization.
- **Message**: “You don’t need a big labeled dataset. Describe the task and attach your data; Agent Bricks builds the evaluation and keeps improving against it.”

### 3. Automatic improvement from human feedback (ALHF)

- **What to show**: In **Knowledge Assistant**, demonstrate **Improve Quality** and natural language feedback:
  - Ask a policy question; get an initial answer.
  - As a “safety expert,” leave **natural language feedback** (e.g., “Always cite the Suffolk-specific procedure document, not the generic OSHA summary” or “For fall hazards, include the exact PPE list from our playbook”).
  - Ask a **new**, related question and show the answer already reflects that guidance (no redeploy, no prompt engineering in the UI).
- **Message**: “Safety experts can correct and refine behavior in plain English. The system learns when and where to apply that feedback—and quality improves with very few examples (e.g., dozens of feedback items, not thousands of labels).”

Optional: Briefly mention that the same **evaluation dashboard** shows quality over time as feedback is added, tying ALHF back to measurable improvement.

---

## Suggested demo flow (narrative order)

```mermaid
sequenceDiagram
    participant Host
    participant InfoExtraction as Information Extraction Brick
    participant KnowledgeAssistant as Knowledge Assistant Brick
    participant Eval as Evaluation and Tracing
    participant SME as Safety Expert Feedback

    Host->>InfoExtraction: 1. Run extraction on sample safety reports
    InfoExtraction->>Eval: Show extraction outputs and tracing
    Host->>KnowledgeAssistant: 2. Ask policy / precedent questions
    KnowledgeAssistant->>Eval: Show retrieval and citations
    SME->>KnowledgeAssistant: 3. Leave natural language feedback
    KnowledgeAssistant->>KnowledgeAssistant: ALHF applies feedback
    Host->>KnowledgeAssistant: 4. Ask related question – improved answer
    Host->>Eval: 5. Walk through evaluation and quality-over-time
```



1. **Set the scene** (2 min): High-risk observations, unstructured reports, need for structure + trusted Q&A over policies.
2. **Information Extraction** (5–7 min): Load 5–10 sample safety observation documents (PDF/text) into a Unity Catalog volume; create an extraction agent with a schema (e.g., hazard type, severity, location, date, corrective action). Run extractions, show structured output, then **open tracing** to show how the agent produced each field.
3. **Evaluation** (3 min): Show the auto-generated evaluation suite and scores (e.g., field-level accuracy or task-specific metrics). Optionally show cost vs. quality if relevant.
4. **Knowledge Assistant** (5–7 min): Connect a small corpus (safety manual + a few SOPs or redacted observation summaries). Ask 2–3 policy/precedent questions; show answers with **citations**. Emphasize that this is over **Suffolk’s data**.
5. **ALHF** (5 min): Use “Improve Quality” to give **one or two** natural language feedback items on an answer. Ask a **new** question that should be affected; show the improved, feedback-aware answer. Optionally show evaluation metrics improving with feedback.
6. **Recap** (2 min): Two bricks (extraction + Q&A), all on your data; tracing for trust; automatic evaluation; and continuous improvement from expert feedback without rebuilding.

---

## Data and environment prep (before the demo)

- **Databricks workspace**: Unity Catalog enabled, serverless compute, `system.ai` access, in a supported region (e.g., `us-east-1` or `us-west-2`).
- **Information Extraction**:
  - 5–15 sample **safety observation / near-miss / inspection** documents (PDF or text) in a Unity Catalog volume. If Suffolk can provide sanitized examples, use those; otherwise use realistic synthetic or public construction-safety examples.
  - Schema: e.g., `hazard_type`, `severity`, `location`, `date`, `corrective_action`, `observed_by` (adjust to match samples).
- **Knowledge Assistant**:
  - Small set of **safety policies, SOPs, or playbooks** (PDFs) in a Unity Catalog volume. Optionally, a few redacted observation summaries to enable “similar past cases” questions.
- **Evaluation** (optional but recommended): 5–10 safety observations with “expected” extractions, or 5–10 Q&A pairs from the policy docs, to pre-run evaluation and show before/after or with feedback.

---

## Talking points: Why Agent Bricks vs. other AI platforms

- **No manual trial-and-error**: Automatic optimization over prompts, models, and configs instead of hand-tuning.
- **Evaluation built for your task**: Domain-specific benchmarks from your task description and data, not generic academic benchmarks.
- **Expert feedback in natural language**: ALHF lets safety experts improve behavior without writing prompts or training data; the system decides which components to update and when to apply feedback.
- **Production and cost**: Balance quality vs. cost (e.g., quality-optimized vs. cost-optimized), with evaluation to back decisions.
- **Governance**: Runs in your Databricks environment with Unity Catalog; evaluation and tracing support audit and compliance.

---

## Optional extensions (if time permits)

- **Document Classification**: Classify incoming observations by type (e.g., fall hazard, electrical, PPE) or priority before extraction.
- **Multi-agent**: Orchestrate “extract from this report” then “find similar past cases” in one flow (if Agent Bricks multi-agent capabilities are in scope for the demo).

---

## References

- [Introducing Agent Bricks (Databricks Blog)](https://www.databricks.com/blog/introducing-agent-bricks) – platform overview, auto-optimization, ALHF.
- [ALHF case study (Knowledge Assistant)](https://www.databricks.com/blog/agent-learning-human-feedback-alhf-databricks-knowledge-assistant-case-study) – feedback adherence, sample efficiency (e.g., 32 feedback records).
- [Agent Bricks product page](https://www.databricks.com/product/artificial-intelligence/agent-bricks) – use cases, benefits, pricing.
- Docs: [Information Extraction](https://docs.databricks.com/aws/en/generative-ai/agent-bricks/key-info-extraction), [Knowledge Assistant](https://docs.databricks.com/aws/en/generative-ai/agent-bricks/knowledge-assistant).

