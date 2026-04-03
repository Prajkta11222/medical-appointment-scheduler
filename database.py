import sqlite3

DB = "appointments.db"

def add_missing_columns():
    """Safely add missing columns to existing tables for backward compatibility"""
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    
    try:
        # Check if specialty column exists in doctors table
        cursor.execute("PRAGMA table_info(doctors)")
        columns = [col[1] for col in cursor.fetchall()]
        
        if "specialty" not in columns:
            cursor.execute("ALTER TABLE doctors ADD COLUMN specialty TEXT")
            conn.commit()
            print("✓ Added 'specialty' column to doctors table")
        
        # Check if status column exists in appointments table
        cursor.execute("PRAGMA table_info(appointments)")
        columns = [col[1] for col in cursor.fetchall()]
        
        if "status" not in columns:
            cursor.execute("ALTER TABLE appointments ADD COLUMN status TEXT DEFAULT 'Confirmed'")
            conn.commit()
            print("✓ Added 'status' column to appointments table")
    except Exception as e:
        print(f"Migration note: {e}")
    finally:
        conn.close()

def init_db():
    # Run migrations first
    add_missing_columns()
    
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    cursor.execute("""
CREATE TABLE IF NOT EXISTS doctors(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    specialty TEXT
)
""")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS appointments(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient TEXT,
        doctor TEXT,
        time TEXT,
        status TEXT DEFAULT 'Confirmed'
    )
    """)

    conn.commit()
    conn.close()