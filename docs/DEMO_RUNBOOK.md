# Suffolk Construction – Agent Bricks Safety Demo Runbook

This runbook walks through running the high-risk safety observations demo on Databricks Agent Bricks: **Information Extraction**, **Knowledge Assistant**, **Genie (Safety Analytics)** over extracted data, and a **Multi-Agent Supervisor** that coordinates all three—with emphasis on **tracing**, **evaluation**, and **automatic improvement from human feedback (ALHF)**.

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
  - `schema/safety_observations_table_ddl.sql` – Delta table for extracted data (Genie)
  - `schema/genie_space_instructions.md` – Genie space instructions and knowledge store tips
  - [docs/GENIE_SAFETY_ANALYTICS.md](GENIE_SAFETY_ANALYTICS.md) – full Genie setup, queries, and scenarios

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

### 1.2 Safety observations table (for Genie)

Create the Delta table that will hold **extracted** observation data so Genie can answer counts and trends:

1. Run `schema/safety_observations_table_ddl.sql` in your Unity Catalog catalog/schema to create `safety_observations`.
2. Populate it either (a) from Information Extraction agent output (pipeline that writes extraction results into the table), or (b) for the demo, seed from `evaluation/expected_extractions.json` (map fields to table columns; see [GENIE_SAFETY_ANALYTICS.md](GENIE_SAFETY_ANALYTICS.md)).

### 1.3 Optional: Evaluation data in a table

For evaluation only (no Genie), you can also build a separate table from expected extractions for evaluation benchmarks. Or keep the JSON and reference it when configuring evaluation in Agent Bricks (if the UI supports uploading expected outputs).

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

## Part 3.5: Genie Safety Analytics (optional – structured data Q&A)

Use the **extracted** safety observation data so users can ask “how many incidents?”, “by hazard type?”, “by project?”, “trends over time?” in natural language.

1. **Table:** Ensure `safety_observations` exists and is populated (see §1.2). Schema: `schema/safety_observations_table_ddl.sql`.
2. **Create Genie space:** In **AI/BI Genie**, create a new space (e.g., “Suffolk Safety Analytics”). Add the `safety_observations` table. Configure the **knowledge store**: table and column descriptions, synonyms, and space-level instructions from `schema/genie_space_instructions.md`.
3. **Test Genie:** Ask the space directly: “How many safety observations do we have?” “Break down by hazard type.” “Which project has the most observations?” (See [GENIE_SAFETY_ANALYTICS.md](GENIE_SAFETY_ANALYTICS.md) for full query list and scenarios.)
4. **Talking point:** “The same data we extracted from reports is now queryable in plain language—counts, breakdowns, trends—without writing SQL.”

Full guide: **[GENIE_SAFETY_ANALYTICS.md](GENIE_SAFETY_ANALYTICS.md)**.

---

## Part 4: Multi-Agent Supervisor (optional – after bricks and Genie are deployed)

Once **Information Extraction**, **Knowledge Assistant**, and **Genie (Safety Analytics)** are configured and deployed, add a **Supervisor Agent** so one assistant can route to all three.

1. **Create Supervisor:** In Agent Bricks, create a new **Supervisor Agent** (multi-agent).
2. **Task description:** Paste from `schema/supervisor_task_description.md` so the Supervisor knows about the Extractor, Policy Assistant, and **Safety Analytics (Genie)** and when to route to each.
3. **Add subagents:**
   - **Agent endpoints:** **Safety Observation Extractor** (Information Extraction), **Safety Policy Assistant** (Knowledge Assistant).
   - **Genie Space:** **Safety Analytics** → your Genie space over `safety_observations`.
4. **Test routing:** Use extraction-only, policy-only, **analytics-only** (e.g., “How many safety observations?” “Break down by hazard type”), and combined questions (see [MULTI_AGENT_SUPERVISOR.md](MULTI_AGENT_SUPERVISOR.md) for example questions and narrative).
5. **Tracing:** Show in MLflow/Agent Bricks that the Supervisor calls the right subagent(s) and synthesizes the response.

Full setup details, narrative, and example questions: **[MULTI_AGENT_SUPERVISOR.md](MULTI_AGENT_SUPERVISOR.md)**. Genie table and space setup: **[GENIE_SAFETY_ANALYTICS.md](GENIE_SAFETY_ANALYTICS.md)**.

---

## Part 5: Demo flow (narrative order, ~25–35 min)

| Step | Duration | Action |
|------|----------|--------|
| 1. Set the scene | ~2 min | High-risk observations, unstructured reports, need for structure + trusted Q&A. |
| 2. Information Extraction | 5–7 min | Run extraction on sample reports → show structured output → **open tracing** and walk through one request. |
| 3. Evaluation | ~3 min | Show evaluation set and scores for the extraction agent. |
| 4. Knowledge Assistant | 5–7 min | Connect corpus; ask 2–3 policy questions; show answers with **citations**. |
| 5. ALHF | ~5 min | Give 1–2 natural language feedback items; ask a new question; show improved answer. |
| 6. Recap (bricks) | ~2 min | Two bricks + Genie over extracted data; tracing; evaluation; continuous improvement from expert feedback. |
| 7. **Genie** (optional) | ~3 min | Show Genie space: “How many observations?” “Break down by hazard type”; emphasize data comes from extraction table. |
| 8. **Supervisor** (optional) | ~8–10 min | Introduce single entry point; ask extraction-only, policy-only, **analytics-only** (counts/trends), then combined questions; show routing and synthesis in tracing. |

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
- **Supervisor not finding endpoints:** Ensure both bricks are deployed as agent endpoints and the Supervisor has permission to invoke them; use the same names (e.g., Safety Observation Extractor, Safety Policy Assistant, Safety Analytics) as in the task description.
- **Genie / Safety Analytics:** Ensure `safety_observations` is populated and the Genie space has the table in its knowledge store; use `schema/genie_space_instructions.md` for descriptions and synonyms so “incident count” and hazard/project terms are understood.
