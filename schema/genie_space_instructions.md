# Genie Space – Safety Analytics: Instructions and Knowledge Store Tips

Use this when configuring the **AI/BI Genie space** over the `safety_observations` table so Genie understands safety terminology and returns accurate counts and trends.

---

## Space-level instructions (paste into Genie space configuration)

**This space contains Suffolk Construction safety observation data.** Each row is one observation or near-miss that was extracted from field reports. Use it to answer questions about **how many** incidents, **where** they occurred, **which** hazard types or projects, and **trends over time**. Always base answers on the data in the table; do not invent numbers. When counting, count rows (e.g., "number of observations" or "incident count"). Severity values are: Critical, High, Medium, Low. Hazard types include Fall hazard, Electrical, Struck-by, Respiratory/silica, Fire/hot work, PPE, Housekeeping, Excavation (and variants). Project/site names identify the job. Use `observation_date` for time-based questions (by month, quarter, or date range).

---

## Knowledge store suggestions (Configure Data in Genie)

- **Table description:** "Safety observations and near-misses extracted from field reports; one row per observation. Use for counts, breakdowns by hazard type or project, and trends by date."
- **Column descriptions / synonyms:**
  - `hazard_type`: "Category of hazard (e.g., Fall hazard, Electrical, Struck-by)." Synonyms: hazard category, observation type, incident type.
  - `severity`: "Risk level: Critical, High, Medium, Low." Synonyms: risk level, severity level.
  - `project_site`: "Project or job site name." Synonyms: project, site, job.
  - `observation_date`: "Date the observation was made." Synonyms: date, observation date.
  - `observed_by`: "Person or role who made the observation." Synonyms: observer, reporter.
- **Measures (if Genie supports SQL expressions in knowledge store):**
  - **Incident count** (or "Number of observations"): `COUNT(*)` or `COUNT(id)`.
  - **High/Critical count**: count where `severity IN ('High', 'Critical')`.
- **Prompt matching:** Add common hazard type phrases (e.g., "fall", "electrical", "LOTO", "excavation", "silica", "PPE", "hot work") so Genie maps them to `hazard_type` values in the table.
