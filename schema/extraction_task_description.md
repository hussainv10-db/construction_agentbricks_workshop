# Agent Bricks Information Extraction – Task Description

Use this natural-language task description when configuring the **Information Extraction** brick in Agent Bricks for the Suffolk safety observations demo.

---

## Task description (paste into Agent Bricks)

**Extract structured safety observation data from construction site reports.**

From each document (safety observation reports, near-miss reports, inspection notes, and corrective action logs), extract the following fields:

- **hazard_type**: The category of hazard (e.g., Fall hazard, Electrical, Struck-by, Respiratory/silica, Fire/hot work, PPE, Housekeeping, Excavation). Use the exact phrasing from the document when present.
- **severity**: One of Critical, High, Medium, or Low.
- **location**: The specific location on site (building, floor, area, grid, or zone).
- **date**: Date of the observation in YYYY-MM-DD format.
- **corrective_action**: The action taken or required to address the hazard.
- **observed_by**: Name or role of the person who made the observation (e.g., superintendent, safety officer).
- **report_id**: Report or reference number if present (e.g., SV-2024-0892, NM-2024-1103).
- **project_site**: The project or site name.

Documents may use different headings and formats (e.g., "OBSERVATION", "Finding", "DESCRIPTION"). Extract from the full text; if a field is not stated, leave it blank or omit it. Prefer values explicitly stated in the document over inference.

---

## Schema reference

The JSON schema for the output is in `safety_observation_schema.json`. Map the extracted fields to that schema when configuring the brick or when validating evaluation outputs.
