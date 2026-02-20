#!/usr/bin/env python3
"""
Seed safety_observations Delta table from evaluation/expected_extractions.json for demo.
Run from repo root. Outputs SQL INSERT statements you can run in Databricks, or use
databricks-sql-connector / spark to write directly (adapt as needed for your environment).
"""
import json
import uuid
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
EXPECTED_PATH = REPO_ROOT / "evaluation" / "expected_extractions.json"
OUT_SQL_PATH = REPO_ROOT / "evaluation" / "seed_safety_observations.sql"


def escape_sql(s: str | None) -> str:
    if s is None or (isinstance(s, str) and s.strip().upper() in ("NULL", "")):
        return "NULL"
    return "'" + str(s).replace("'", "''") + "'"


def main() -> None:
    with open(EXPECTED_PATH) as f:
        items = json.load(f)

    inserts = []
    for item in items:
        src = item["source_file"]
        exp = item["expected"]
        row_id = str(uuid.uuid4())
        report_id = exp.get("report_id")
        project_site = exp.get("project_site") or "Unknown"
        hazard_type = exp.get("hazard_type") or ""
        severity = exp.get("severity") or ""
        location = exp.get("location") or ""
        date_val = exp.get("date")  # YYYY-MM-DD
        corrective_action = exp.get("corrective_action") or ""
        observed_by = exp.get("observed_by")

        observation_date = f"CAST({escape_sql(date_val)} AS DATE)" if date_val else "NULL"
        inserts.append(
            f"INSERT INTO safety_observations (id, source_file, report_id, project_site, hazard_type, severity, location, observation_date, corrective_action, observed_by) "
            f"VALUES ({escape_sql(row_id)}, {escape_sql(src)}, {escape_sql(report_id)}, {escape_sql(project_site)}, {escape_sql(hazard_type)}, {escape_sql(severity)}, {escape_sql(location)}, {observation_date}, {escape_sql(corrective_action)}, {escape_sql(observed_by)});"
        )

    sql_content = "-- Seed safety_observations from expected_extractions.json for Genie demo.\n"
    sql_content += "-- Run in your Unity Catalog schema after creating the table (schema/safety_observations_table_ddl.sql).\n\n"
    sql_content += "\n".join(inserts) + "\n"

    OUT_SQL_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_SQL_PATH, "w") as f:
        f.write(sql_content)
    print(f"Wrote {len(inserts)} INSERT statements to {OUT_SQL_PATH}")


if __name__ == "__main__":
    main()
