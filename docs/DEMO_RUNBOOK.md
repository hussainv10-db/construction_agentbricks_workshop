# Suffolk Construction – Agent Bricks Safety Demo Runbook

This runbook walks through running the high-risk safety observations demo on Databricks Agent Bricks: **Information Extraction** and **Knowledge Assistant**, with emphasis on **tracing**, **evaluation**, and **automatic improvement from human feedback (ALHF)**.

---

## Prerequisites

- **Databricks workspace** with:
  - Unity Catalog enabled
  - Serverless compute enabled
  - Access to foundation models via `system.ai`
  - Serverless budget policy with nonzero budget
  - Workspace in a supported region (e.g., `us-east-1`, `us-west-2`)

- **Demo assets** from this repo:
  - `data/safety_observations/` – 10 sample observation reports (upload to a Unity Catalog volume)
  - `data/safety_policies/` – 7 Suffolk safety SOP documents (upload to a Unity Catalog volume)
  - `schema/safety_observation_schema.json` – extraction output schema
  - `schema/extraction_task_description.md` – task description for Information Extraction
  - `schema/knowledge_assistant_task_description.md` – task description for Knowledge Assistant
  - `evaluation/expected_extractions.json` – expected extractions for evaluation
  - `evaluation/qa_pairs_knowledge_assistant.json` – sample Q&A for evaluation

---

## Part 1: Data and environment prep

### 1.1 Create Unity Catalog volumes

1. In Databricks, create two volumes (or use existing ones in your catalog/schema):
   - `safety_observations` – for observation documents
   - `safety_policies` – for policy/SOP documents

2. Upload files:
   - **Observations:** Upload all `.txt` files from `data/safety_observations/` into the `safety_observations` volume. (Alternatively use PDFs if you convert the samples.)
   - **Policies:** Upload all `.md` (or export to PDF) from `data/safety_policies/` into the `safety_policies` volume.

3. Ensure the workspace user/role that will run Agent Bricks has **read** access to these volumes.

### 1.2 Optional: Evaluation data in a table

For a more polished evaluation demo, you can create a table with expected extractions:

- Use `evaluation/expected_extractions.json` to build a Delta table with columns: `source_file`, and one column per expected field (e.g., `hazard_type`, `severity`, `location`, …).
- Or keep the JSON and reference it when configuring evaluation in Agent Bricks (if the UI supports uploading expected outputs).

---

## Part 2: Information Extraction brick

### 2.1 Create the extraction agent

1. In Databricks, go to **Agent Bricks** (or **AI Builder** > Information Extraction).
2. Create a new **Information Extraction** agent.
3. **Task description:** Paste the content from `schema/extraction_task_description.md` (the natural-language description of what to extract).
4. **Data source:** Point to the Unity Catalog volume (or table) containing the safety observation documents (e.g., the 10 sample reports).
5. **Schema / output:** Configure the output schema to match `schema/safety_observation_schema.json` (hazard_type, severity, location, date, corrective_action, observed_by, report_id, project_site). Use the schema in the UI if it supports JSON schema import.

### 2.2 Run extractions and show tracing

1. Run extraction on 3–5 documents (or all 10).
2. Show the **structured output** (table or JSON) so the audience sees hazard_type, severity, location, etc.
3. **Differentiator – Tracing:** Open the run details / MLflow or Agent Bricks tracing view. Walk through:
   - Which document was processed
   - How each field was produced (model call, prompt, etc.)
   - Latency and token usage per step  
   **Talking point:** “Every step is visible—no black box. Critical for safety and compliance.”

### 2.3 Evaluation

1. If you prepared an evaluation set (e.g., from `evaluation/expected_extractions.json`), run or point the agent’s evaluation to it.
2. Show the **auto-generated or custom evaluation** and **scores** (e.g., field-level accuracy or task-specific metrics).
3. **Talking point:** “Agent Bricks can generate domain-specific benchmarks from your task and data; you don’t need a huge labeled dataset.”

---

## Part 3: Knowledge Assistant brick

### 3.1 Create the Knowledge Assistant

1. Create a new **Knowledge Assistant** agent in Agent Bricks.
2. **Task description:** Paste the content from `schema/knowledge_assistant_task_description.md` (answer from Suffolk docs only, with citations).
3. **Knowledge sources:** Connect the agent to the Unity Catalog volume (or table) containing the safety policy documents (the 7 SOPs).
4. Complete setup and let the agent index the documents.

### 3.2 Q&A with citations

1. Ask 2–3 policy questions, for example:
   - “What is our procedure for leading edge work when temporary guardrails are removed?”
   - “When is lockout/tagout required before electrical work?”
   - “What are the egress requirements for excavations?”
2. Show answers **with citations** to the specific Suffolk documents.
3. **Talking point:** “This runs on Suffolk’s own data—your procedures, not generic web content.”

### 3.3 ALHF – Improve quality with natural language feedback

1. Ask a policy question and get an initial answer.
2. Use **Improve Quality** (or equivalent) to leave **natural language feedback**, e.g.:
   - “Always cite the Suffolk-specific procedure document, not generic OSHA.”
   - “For fall hazards, include the exact PPE and anchor requirements from our playbook.”
3. Ask a **new, related** question (e.g., another fall protection or MEWP question) and show that the answer **already reflects** the feedback (different citations, more Suffolk-specific wording).
4. **Talking point:** “Safety experts can correct behavior in plain English. The system learns when and where to apply that feedback—no redeploy, no prompt engineering in the UI. Quality improves with very few feedback examples.”

Optional: Show the **evaluation dashboard** (if available) and mention that quality can be tracked over time as feedback is added.

---

## Part 4: Demo flow (narrative order, ~25 min)

| Step | Duration | Action |
|------|----------|--------|
| 1. Set the scene | ~2 min | High-risk observations, unstructured reports, need for structure + trusted Q&A. |
| 2. Information Extraction | 5–7 min | Run extraction on sample reports → show structured output → **open tracing** and walk through one request. |
| 3. Evaluation | ~3 min | Show evaluation set and scores for the extraction agent. |
| 4. Knowledge Assistant | 5–7 min | Connect corpus; ask 2–3 policy questions; show answers with **citations**. |
| 5. ALHF | ~5 min | Give 1–2 natural language feedback items; ask a new question; show improved answer. |
| 6. Recap | ~2 min | Two bricks, your data; tracing for trust; automatic evaluation; continuous improvement from expert feedback. |

---

## Talking points: Why Agent Bricks vs. other AI platforms

- **No manual trial-and-error:** Automatic optimization over prompts, models, and configs.
- **Evaluation built for your task:** Domain-specific benchmarks from your task description and data.
- **Expert feedback in natural language:** ALHF lets safety experts improve behavior without writing prompts or training data.
- **Production and cost:** Balance quality vs. cost with evaluation to back decisions.
- **Governance:** Runs in your Databricks environment with Unity Catalog; tracing and evaluation support audit and compliance.

---

## Troubleshooting

- **Documents not found:** Confirm volume paths and permissions in Unity Catalog.
- **Extraction schema mismatch:** Ensure the UI schema matches `safety_observation_schema.json`; optional fields can be omitted if the UI does not support them.
- **Knowledge Assistant not citing:** Reinforce in the task description: “Cite the specific document and section for each part of your answer.”
- **ALHF not in UI:** Confirm your workspace has Agent Bricks with Knowledge Assistant and “Improve Quality” or equivalent; refer to [Databricks Agent Bricks docs](https://docs.databricks.com/aws/en/generative-ai/agent-bricks/knowledge-assistant).
