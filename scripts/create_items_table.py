from pathlib import Path

from app.db import get_connection

sql_path = Path(__file__).resolve().parent.parent / "sql" / "001_create_items.sql"
sql = sql_path.read_text(encoding="utf-8")

with get_connection() as conn:
    conn.execute(sql)

print("items table is ready")
