# reporter.py

import sqlite3
from datetime import datetime

DB_NAME = "storage.db"
OUTPUT_FILE = "report.md"


def generate_report():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
    SELECT title, company, score, created_at
    FROM jobs
    ORDER BY score DESC, created_at DESC
    LIMIT 20
    """)

    rows = c.fetchall()
    conn.close()

    now = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")

    lines = []
    lines.append(f"# Opportunity Report\n")
    lines.append(f"Generated: {now}\n")
    lines.append(f"Total items: {len(rows)}\n\n")

    for r in rows:
        lines.append(f"- [{r[2]}] **{r[0]}** @ {r[1]} ({r[3]})")

    content = "\n".join(lines)

    with open(OUTPUT_FILE, "w") as f:
        f.write(content)

    print(f"\nReport written to {OUTPUT_FILE}")
