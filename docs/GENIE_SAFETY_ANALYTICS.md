# Genie Space: Safety Analytics on Extracted Observation Data

This guide covers (1) creating the **Delta table** that holds data extracted by the Information Extraction agent, (2) building a **Genie space** over that table for natural-language analytics (counts, trends, breakdowns), and (3) adding the Genie space to the **Multi-Agent Supervisor** so users can ask questions against structured safety data through the same Suffolk Safety Assistant.

---

## Part 1: Delta table for extracted observations

### 1.1 Create the table

Run the DDL in your Unity Catalog catalog/schema (e.g., `main.suffolk_safety` or a dedicated catalog):

- **File:** `schema/safety_observations_table_ddl.sql`

This creates `safety_observations` with columns aligned to the extraction schema: `id`, `source_file`, `report_id`, `project_site`, `hazard_type`, `severity`, `location`, `observation_date`, `corrective_action`, `observed_by`, `created_at`.

### 1.2 Populate the table

**Option A – From Information Extraction agent output:** When the Extraction brick runs on documents, write its structured output (each extracted record) into `safety_observations` via your pipeline (e.g., notebook or job that reads extraction results and does `INSERT INTO safety_observations (...)` or merge).

**Option B – Demo seed from expected extractions:** For the demo, you can load the 10 sample records from `evaluation/expected_extractions.json`. A helper script generates SQL INSERTs:

- Run `python scripts/seed_safety_observations_table.py` from the repo root. This writes `evaluation/seed_safety_observations.sql` with INSERT statements.
- Run that SQL in your Databricks workspace (in the same schema where you created `safety_observations`) to seed the table.

After loading, the table is the **single source of truth** for “how many incidents,” “by project,” “by severity,” etc. Genie will query this table.

---

## Part 2: Create the Genie space

### 2.1 Create the space

1. In Databricks, go to **AI/BI Genie** (or **Genie** in the product menu).
2. Create a new **Genie space** (e.g., “Suffolk Safety Analytics” or “Safety Observations”).
3. **Add data:** In “Configure Data” (or equivalent), add the `safety_observations` table from Unity Catalog. Ensure the Genie space has read access to the table.

### 2.2 Configure the knowledge store

1. Open **Configure Data** / **Knowledge store** for the space.
2. **Table description:** Describe the table as the safety observations dataset (e.g., “Safety observations and near-misses extracted from field reports; one row per observation. Use for counts, breakdowns by hazard type or project, and trends by date.”).
3. **Column descriptions and synonyms:** Use the suggestions in `schema/genie_space_instructions.md` so Genie understands `hazard_type`, `severity`, `project_site`, `observation_date`, `observed_by`, etc., and maps user terms (e.g., “fall,” “electrical,” “high severity”) to column values.
4. **Space-level instructions:** Paste the content from `schema/genie_space_instructions.md` (the paragraph under “Space-level instructions”) so Genie knows to count rows, use severity and hazard type correctly, and base answers only on the table.
5. **Optional:** If your Genie version supports measures or SQL expressions in the knowledge store, define an **incident count** (e.g., `COUNT(*)` or `COUNT(id)`) and any severity filters (e.g., count of High/Critical) to improve consistency of “how many” answers.

### 2.3 Test the space

Ask the Genie space directly (before adding to the Supervisor) to confirm it returns correct counts and breakdowns. Use the example queries in Part 3.

---

## Part 3: Original queries and scenarios for Genie

These are natural-language questions that the **Safety Analytics (Genie)** agent should answer using only the `safety_observations` table. Use them to test the Genie space and later to demo the Supervisor routing to Genie.

### Counts and totals

- “How many safety observations do we have in the system?”
- “What’s the total number of incidents?”
- “How many high-severity or critical observations have we recorded?”
- “Count how many observations were made by each observer.”
- “How many observations are there per project or site?”

### Breakdowns by hazard type

- “How many fall hazard observations do we have?”
- “Break down incident count by hazard type.”
- “Which hazard type has the most observations?”
- “How many electrical-related incidents are there?”
- “Compare the number of PPE observations to excavation or struck-by.”

### Breakdowns by project/site

- “How many observations are there for Harbor View Tower?”
- “Which project has the most safety observations?”
- “Give me a count of incidents by project or site.”
- “How many near-misses or observations do we have for Riverside Medical Center vs. Suffolk Data Center?”

### Breakdowns by severity

- “How many Critical severity observations?”
- “Break down observations by severity (Critical, High, Medium, Low).”
- “What’s the ratio of High/Critical to Medium/Low?”
- “Which project has the most high-severity observations?”

### Trends over time

- “How many observations were there in November 2024?”
- “Show me observation count by month.”
- “Are we seeing more or fewer incidents over the last few weeks?”
- “Which month had the highest number of safety observations?”
- “Trend of incidents by hazard type over time.”

### Combined filters (project + hazard, severity + project, etc.)

- “How many fall hazard observations on the Harbor View Tower project?”
- “Count of high-severity incidents at Riverside Medical Center.”
- “How many electrical or LOTO-related observations across all projects?”
- “Which site has the most fall-related observations?”

### Scenario narratives for the demo

1. **Weekly safety review:** “I need numbers for the safety meeting. How many observations did we have last month, and how do they break down by hazard type and severity?” (Genie returns counts and breakdowns from the table.)
2. **Project spotlight:** “We’re reviewing Harbor View Tower. How many incidents have we logged there, and what are the top hazard types?” (Genie: count by project, then breakdown by hazard_type for that project.)
3. **Trend check:** “Are fall hazards going up or down over the last few months?” (Genie: filter hazard_type containing “fall,” group by month, show count trend.)
4. **Benchmarking:** “Which project has the fewest high-severity observations?” (Genie: filter severity = High or Critical, group by project_site, count, order by count ascending.)

---

## Part 4: Add Genie to the Multi-Agent Supervisor

### 4.1 Add the Genie space as a subagent

1. Open your **Supervisor Agent** configuration in Agent Bricks.
2. Add a **Genie Space** (or “Genie” subagent type, depending on UI).
3. Select the Genie space you created (e.g., “Suffolk Safety Analytics”).
4. **Name/label:** **Safety Analytics** (or “Safety Analytics / Genie”) so the Supervisor task description and routing stay consistent.

### 4.2 Update the Supervisor task description

Update the Supervisor’s system/task description to include the third agent. Use the expanded text in `schema/supervisor_task_description.md` (which now includes Safety Analytics). Summary of what to add:

- **Safety Analytics (Genie):** Answers questions about **counts, totals, breakdowns, and trends** over the **structured safety observation data** in the table (e.g., “how many incidents,” “by hazard type,” “by project,” “by severity,” “over time”). Use this when the user asks for numbers, statistics, comparisons, or trends—and the data comes from extracted observations, not from policy documents.

Routing rule: If the question is about **numbers, counts, or trends** over safety observations → Safety Analytics (Genie). If it’s about **what our procedure says** → Policy Assistant. If it’s about **extracting from a new report** → Extractor (and optionally chain to Policy or Genie afterward).

### 4.3 Test routing to Genie

Ask the **Suffolk Safety Assistant** (Supervisor):

- “How many safety observations do we have in total?”
- “Break down incidents by hazard type.”
- “Which project has the most observations?”
- “How many high-severity observations did we have in November 2024?”

Confirm the Supervisor routes to the Genie space (Safety Analytics) and returns counts/breakdowns from the table. In tracing, you should see a call to the Genie subagent.

### 4.4 Combined flows (optional)

- **Extract then analyze:** User pastes a new report and asks to extract it and add it to the counts. In a full flow, that would be: Extractor → write to `safety_observations` → then “how many now?” could hit Genie. For the demo, you can describe this pipeline and show Extractor + Genie separately.
- **Policy + numbers:** “What does our procedure say about fall protection, and how many fall hazard observations have we had?” Supervisor can call Policy Assistant and Safety Analytics (Genie) and synthesize both answers.

---

## Part 5: Data flow summary

```text
[Field reports / documents]
        ↓
[Information Extraction agent]  →  structured rows
        ↓
[safety_observations Delta table]  ←  Genie space reads here
        ↓
[Safety Analytics (Genie)]  →  “how many?”, “by project?”, “trends?”
        ↓
[Supervisor]  routes “count/trend” questions → Genie; “policy?” → Policy Assistant; “extract?” → Extractor
```

---

## References

- [Set up and manage an AI/BI Genie space (Databricks on AWS)](https://docs.databricks.com/aws/en/genie/set-up)
- [Build a knowledge store for Genie spaces](https://docs.databricks.com/aws/en/genie/knowledge-store)
- [Agent Bricks: Supervisor Agent – Genie Spaces](https://docs.databricks.com/aws/en/generative-ai/agent-bricks/multi-agent-supervisor)
