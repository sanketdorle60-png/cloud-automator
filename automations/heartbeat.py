from datetime import datetime, timezone
from shared.db import get_db

def main():
    db = get_db()
    now = datetime.now(timezone.utc).isoformat()
    print(f"[CLOUD OK] Automation runner alive at {now} | Supabase client ready: {bool(db)}")

if __name__ == "__main__":
    main()
