# migrate_prediction_column.py
# Run this ONCE to fix the prediction column type in PostgreSQL
# Usage: python migrate_prediction_column.py

from sqlalchemy import create_engine, text
from app.config import settings

engine = create_engine(settings.DATABASE_URL)

ALTER_SQL = """
ALTER TABLE spam_requests
ALTER COLUMN prediction TYPE VARCHAR(50)
USING CASE
    WHEN prediction = TRUE  THEN 'Spam'
    WHEN prediction = FALSE THEN 'Not Spam'
    ELSE 'Unknown'
END;
"""

try:
    with engine.connect() as conn:
        conn.execute(text(ALTER_SQL))
        conn.commit()
    print("✅ SUCCESS: 'prediction' column changed from BOOLEAN to VARCHAR(50)")
    print("   Existing TRUE  values → 'Spam'")
    print("   Existing FALSE values → 'Not Spam'")
    print("\nNow restart your uvicorn server and test again.")
except Exception as e:
    print(f"❌ ERROR: {e}")
    print("\nIf the table has no data yet, try dropping it instead:")
    print("  python drop_spam_table.py")
