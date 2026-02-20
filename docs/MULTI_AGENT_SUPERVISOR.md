# Multi-Agent Supervisor: Setup and Narrative Guide

This guide covers (1) how to configure the **Supervisor Agent** so it references your deployed **Information Extraction**, **Knowledge Assistant**, and **Genie (Safety Analytics)** agents, and (2) a **unified narrative** and **example questions** that tie together when to use the system and what kinds of questions to ask.

---

## Part 1: Supervisor setup instructions

### Prerequisites

- **Information Extraction** brick: Configured, deployed, and available as an **agent endpoint** (or equivalent in your workspace).
- **Knowledge Assistant** brick: Configured, deployed, and available as an **agent endpoint**.
- **Genie space (Safety Analytics):** A Genie space built over the `safety_observations` Delta table (extracted data). See [GENIE_SAFETY_ANALYTICS.md](GENIE_SAFETY_ANALYTICS.md) for table DDL, population, and Genie setup.
- **Workspace:** Unity Catalog enabled, serverless compute, foundation model access (`system.ai`), Mosaic AI Model Serving. **On-Behalf-Of-User** authorization enabled if you want the Supervisor to honor end-user permissions when calling subagents.

### Step 1: Create the Supervisor Agent

1. In Databricks, go to **Agent Bricks** (or **AI Builder**).
2. Create a new **Supervisor Agent** (multi-agent orchestration).
3. **Task description:** Paste the content from `schema/supervisor_task_description.md`. This tells the Supervisor about the three subagents (Safety Observation Extractor, Safety Policy Assistant, and Safety Analytics) and when to route to each or combine them.

### Step 2: Add subagents (agent endpoints + Genie space)

1. In the Supervisor configuration, add **Agent endpoints** (or “Subagents” / “Agents” depending on UI).
2. **First endpoint:** Your deployed **Information Extraction** agent.
   - Name/label: **Safety Observation Extractor** (or “Extractor”) so the task description and routing stay consistent.
   - Point to the endpoint URL or registered agent that runs extraction on safety observation documents.
3. **Second endpoint:** Your deployed **Knowledge Assistant** agent.
   - Name/label: **Safety Policy Assistant** (or “Policy Assistant”).
   - Point to the endpoint or registered agent that answers policy questions over the safety SOPs.
4. **Third subagent – Genie Space:** Add your **Genie space** (Safety Analytics) as a subagent.
   - Name/label: **Safety Analytics** (or “Safety Analytics / Genie”).
   - Select the Genie space that reads the `safety_observations` table (see [GENIE_SAFETY_ANALYTICS.md](GENIE_SAFETY_ANALYTICS.md)).

5. Ensure the Supervisor has permission to invoke both endpoints and to query the Genie space (same project/catalog or shared service principal with access).

### Step 3: Configure routing and synthesis

- The Supervisor uses a **dynamic supervisor pattern**: it analyzes the user question and decides which agent(s) to call. No extra routing rules are required if the task description is clear.
- If the UI offers **routing hints** or **agent descriptions**, align them with the task description:
  - Extractor: “Use for extracting structured fields from safety observation reports, near-miss reports, or inspection notes.”
  - Policy Assistant: “Use for questions about Suffolk safety procedures, requirements, and policy; answers are cited from Suffolk documents.”
  - Safety Analytics (Genie): “Use for counts, totals, breakdowns by hazard type/project/severity, and trends over time for safety observation data in the table.”

### Step 4: Deploy and test

1. Deploy the Supervisor (or use the Playground / chat UI).
2. Test the routing patterns below (extraction-only, policy-only, analytics-only, and combined) with the example questions in Part 2 and Part 2b.
3. In **tracing** (MLflow / Agent Bricks), confirm you see: user message → Supervisor → call(s) to the right subagent(s) → synthesized response.

### Optional: Governance and access

- If using On-Behalf-Of-User, the Supervisor passes the caller’s identity to subagents; each subagent’s data access (e.g., Unity Catalog volumes) should already be restricted by role so only authorized users get extraction or policy answers.
- Document the two endpoint names and purposes for auditors (who can call the Supervisor and who can access which underlying data).

---

## Part 2: Unified narrative – what this system is for

**One assistant, three capabilities:** Safety officers and superintendents need to (a) turn messy field reports into structured data for dashboards and audits, (b) look up “what does our procedure say?” without hunting through manuals, and (c) get **counts and trends** over that structured data—“how many incidents?”, “by project?”, “by hazard type?” The **Supervisor** is the single entry point: it decides whether to call the **Extractor**, the **Policy Assistant**, **Safety Analytics (Genie)**, or a combination, and returns one combined answer.

**When to use which:**

| User need | Which agent(s) | Example question type |
|-----------|-----------------|------------------------|
| Structure a report or observation | **Information Extraction** only | “Extract the hazard type, severity, location, and corrective action from this report.” |
| Look up procedure or policy | **Knowledge Assistant** only | “What is our procedure for leading edge work when guardrails are removed?” |
| Counts, breakdowns, trends over safety data | **Safety Analytics (Genie)** only | “How many safety observations do we have?” “Break down incidents by hazard type.” “Which project has the most high-severity observations?” |
| Extract and get the relevant policy | **Extractor** then **Policy Assistant** | “Here’s a near-miss report. Extract the key fields and tell me what our procedure requires for this type of hazard.” |
| Policy and numbers together | **Policy Assistant** and **Safety Analytics (Genie)** | “What’s our fall protection procedure and how many fall hazard observations have we had?” |

The narrative for the demo: **“You don’t have to know which brick to use. You ask in plain language; the Supervisor routes to the right specialist—extraction, policy, or analytics—and can combine them when the question needs both policy and numbers.”**

---

## Part 3: Example questions to use in the demo

Use these to show routing and to tie together the narrative.

### Extraction-only (Supervisor → Information Extraction)

- “Extract the hazard type, severity, location, date, and corrective action from this observation: [paste observation_001.txt or a short snippet].”
- “I have this near-miss report. Pull out the structured data we need for our safety dashboard. [paste or attach a report].”

**What to show:** Supervisor calls only the Extractor; response is structured fields (and optionally a short summary). In tracing, you see one subagent call.

### Policy-only (Supervisor → Knowledge Assistant)

- “What is our procedure for leading edge work when temporary guardrails are removed?”
- “When is lockout/tagout required before electrical work?”
- “What are the egress requirements for excavations?”
- “Is fall protection required when working from a scissor lift?”
- “What are the hot work permit and fire watch requirements?”

**What to show:** Supervisor calls only the Policy Assistant; response is cited policy. In tracing, you see one subagent call.

### Combined (Supervisor → Information Extraction, then Knowledge Assistant)

- “Here’s a safety observation: [paste observation_001.txt]. Extract the key fields and then tell me what our procedure says we should do for this type of hazard.”
- “I’m pasting a near-miss report below. Parse it into structured data and look up our policy for that hazard type so I can see if we followed procedure. [paste observation_002.txt].”
- “Extract the hazard and location from this report, then tell me what Suffolk’s procedure requires for that hazard. [paste observation_004 or 006].”

**What to show:** Supervisor calls Extractor first, then uses the extracted hazard type (and maybe severity) to ask the Policy Assistant for the relevant procedure. Response combines: “From the report we extracted: … Our procedure for this hazard requires: …” In tracing, you see two subagent calls and the synthesis step.

### Analytics-only (Supervisor → Safety Analytics / Genie)

- “How many safety observations do we have in total?”
- “Break down incident count by hazard type.”
- “Which project has the most safety observations?”
- “How many high-severity or critical observations have we recorded?”
- “Show me observation count by month” or “How many observations in November 2024?”
- “Which site has the most fall-related observations?”

**What to show:** Supervisor routes to Safety Analytics (Genie); response is counts, breakdowns, or trends from the `safety_observations` table. In tracing, you see a call to the Genie subagent.

### Combined: Policy + Analytics (Supervisor → Policy Assistant + Safety Analytics)

- “What does our procedure say about fall protection, and how many fall hazard observations have we had?”
- “What are our LOTO requirements and how many electrical-related incidents are in the system?”

**What to show:** Supervisor calls both Policy Assistant and Safety Analytics; response combines cited procedure with numbers from the table.

### Narrative closing line

- “So whether I need to structure a report, look up a procedure, get counts and trends, or combine policy with numbers, I ask the Suffolk Safety Assistant once—and it figures out which specialist (or specialists) to use.”

---

## Part 2b: Genie-specific scenarios and original queries

Use these to showcase **Safety Analytics (Genie)** and the end-to-end flow: extraction populates the table → Genie answers questions over that data.

**Scenarios:**

1. **Weekly safety review:** “I need numbers for the safety meeting. How many observations did we have last month, and how do they break down by hazard type and severity?” (Genie returns counts and breakdowns.)
2. **Project spotlight:** “We’re reviewing Harbor View Tower. How many incidents have we logged there, and what are the top hazard types?” (Genie: filter by project, count, breakdown by hazard_type.)
3. **Trend check:** “Are fall hazards going up or down over the last few months?” (Genie: filter hazard_type containing “fall,” group by month, show count trend.)
4. **Benchmarking:** “Which project has the fewest high-severity observations?” (Genie: filter severity High/Critical, group by project_site, count, order ascending.)

**Original queries (natural language):**

- “How many safety observations do we have in the system?”
- “What’s the total number of incidents?”
- “Break down incident count by hazard type.”
- “Which hazard type has the most observations?”
- “How many observations are there for Harbor View Tower?”
- “Which project has the most safety observations?”
- “How many Critical or High severity observations?”
- “Show me observation count by month.”
- “Which month had the highest number of safety observations?”
- “How many fall hazard observations on the Harbor View Tower project?”
- “Count of high-severity incidents at Riverside Medical Center.”

Full list and data-flow diagram: [GENIE_SAFETY_ANALYTICS.md](GENIE_SAFETY_ANALYTICS.md).

---

## Part 4: Demo flow with the Supervisor (add to runbook)

After demonstrating the two bricks and ALHF, add:

| Step | Duration | Action |
|------|----------|--------|
| 7. Introduce Supervisor | ~2 min | “We’ve seen extraction, policy Q&A, and analytics. Now one assistant that can use all three.” |
| 8. Show extraction-only question | ~2 min | Ask an extraction-only question; show response and tracing (one subagent). |
| 9. Show policy-only question | ~2 min | Ask a policy-only question; show response and tracing (one subagent). |
| 10. Show analytics-only question | ~2 min | Ask “How many safety observations do we have?” or “Break down by hazard type”; show response and tracing (Genie subagent). |
| 11. Show combined (extract + policy) | ~3 min | Paste a short observation; ask to extract and get the relevant procedure. Show synthesized answer and tracing. |
| 12. Show policy + analytics (optional) | ~2 min | “What’s our fall protection procedure and how many fall hazard observations have we had?” Show both answers in one response. |
| 13. Recap | ~1 min | “Single entry point: extraction, policy, and analytics over the same data—automatic routing to the right specialist.” |

**Talking point:** “The Supervisor doesn’t duplicate logic—it coordinates the specialists you already built. Extraction feeds the table; Genie answers questions over that table; Policy answers from docs. Same tracing and governance across all three.”

---

## References

- [GENIE_SAFETY_ANALYTICS.md](GENIE_SAFETY_ANALYTICS.md) – Genie table DDL, space setup, and example queries.
- [Agent Bricks: Supervisor Agent (Databricks on AWS)](https://docs.databricks.com/aws/en/generative-ai/agent-bricks/multi-agent-supervisor)
- [Agent Bricks Supervisor Agent GA blog](https://www.databricks.com/blog/agent-bricks-supervisor-agent-now-ga-orchestrate-enterprise-agents)
- [Multi-Agent Supervisor Architecture (Databricks Blog)](https://www.databricks.com/blog/multi-agent-supervisor-architecture-orchestrating-enterprise-ai-scale)
