-- Synthetic opportunity grain. Dates are UTC calendar dates for this fixture.
CREATE TABLE opportunity (
    id INTEGER PRIMARY KEY,
    segment TEXT NOT NULL,
    opened_at TEXT NOT NULL,
    won_at TEXT
);

WITH RECURSIVE ordinal(n) AS (
    VALUES (1) UNION ALL SELECT n + 1 FROM ordinal WHERE n < 40
)
INSERT INTO opportunity
SELECT n, 'enterprise', '2026-04-01',
       CASE WHEN n <= 12 THEN '2026-04-20' WHEN n = 40 THEN '2026-06-15' END
FROM ordinal
UNION ALL
SELECT n + 40, 'enterprise', '2026-07-01',
       CASE WHEN n <= 8 THEN '2026-07-20' WHEN n = 40 THEN '2026-09-15' END
FROM ordinal;

INSERT INTO opportunity VALUES
    (81, 'enterprise', '2026-09-30', NULL),
    (82, 'commercial', '2026-07-01', '2026-07-20');

-- Minimal provider directory and model registry for this SQLite example.
CREATE TABLE context_root (provider TEXT, key TEXT, content TEXT, PRIMARY KEY (provider, key));
INSERT INTO context_root VALUES ('sales', 'models', 'Read context_model for curated opportunities');
CREATE TABLE context_model (
    relation_name TEXT PRIMARY KEY,
    release TEXT NOT NULL,
    replacement TEXT REFERENCES context_model(relation_name)
);
INSERT INTO context_model VALUES
    ('opportunity', 'r2', NULL),
    ('opportunity_legacy', 'r1', 'opportunity');
