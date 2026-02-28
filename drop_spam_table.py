# drop_spam_table.py
# If you have no important data in spam_requests, this is the easiest fix.
# It drops spam_requests, then SQLAlchemy recreates it correctly on next startup.
# Usage: python drop_spam_table.py

from sqlalchemy import create_engine, text
from app.config import settings

engine = create_engine(settings.DATABASE_URL)

try:
    with engine.connect() as conn:
        conn.execute(text("DROP TABLE IF EXISTS spam_requests;"))
        conn.commit()
    print("✅ SUCCESS: 'spam_requests' table dropped.")
    print("   SQLAlchemy will recreate it with the correct schema on next server start.")
    print("\nNow run: uvicorn app.main:app --reload")
except Exception as e:
    print(f"❌ ERROR: {e}")
