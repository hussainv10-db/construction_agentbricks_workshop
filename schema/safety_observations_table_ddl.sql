-- Delta table for extracted safety observations.
-- Populate from Information Extraction agent output; Genie space reads this table for analytics.
-- Run in your Unity Catalog catalog/schema (e.g., main.suffolk_safety or a dedicated catalog).

CREATE TABLE IF NOT EXISTS safety_observations (
  id                    STRING   NOT NULL COMMENT 'Unique row ID (e.g., UUID or source_file + report_id)',
  source_file           STRING   COMMENT 'Original document or report identifier',
  report_id             STRING   COMMENT 'Report reference number (e.g., SV-2024-0892, NM-2024-1103)',
  project_site          STRING   NOT NULL COMMENT 'Project or site name',
  hazard_type           STRING   NOT NULL COMMENT 'Category: Fall hazard, Electrical, Struck-by, Respiratory/silica, etc.',
  severity              STRING   NOT NULL COMMENT 'Critical, High, Medium, or Low',
  location              STRING   NOT NULL COMMENT 'Building, floor, area, grid, or zone',
  observation_date      DATE    COMMENT 'Date of observation (YYYY-MM-DD)',
  corrective_action     STRING   NOT NULL COMMENT 'Action taken or required',
  observed_by           STRING   COMMENT 'Name or role of observer (superintendent, safety officer)',
  created_at            TIMESTAMP DEFAULT current_timestamp() COMMENT 'When the row was loaded'
)
USING DELTA
COMMENT 'Structured safety observations and near-misses extracted from reports; source for Genie safety analytics.';

-- Optional: create a view that adds a month column for trend queries (Genie can use it for grouping).
-- CREATE OR REPLACE VIEW safety_observations_with_month AS
-- SELECT *, date_trunc('month', observation_date) AS observation_month
-- FROM safety_observations
-- WHERE observation_date IS NOT NULL;
