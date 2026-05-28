import sqlite3
from datetime import datetime

# --------------------------------
# Database connection
# --------------------------------

conn = sqlite3.connect(
    "history.db",
    check_same_thread=False
)

cursor = conn.cursor()

# --------------------------------
# Create history table
# --------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS upload_history (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    filename TEXT,

    rows INTEGER,

    columns INTEGER,

    upload_time TEXT
)
""")

conn.commit()

# --------------------------------
# Save upload history
# --------------------------------

def save_history(
    filename,
    rows,
    columns
):

    upload_time = str(
        datetime.now()
    )

    cursor.execute("""
    INSERT INTO upload_history
    (
        filename,
        rows,
        columns,
        upload_time
    )

    VALUES (?, ?, ?, ?)
    """, (
        filename,
        rows,
        columns,
        upload_time
    ))

    conn.commit()

# --------------------------------
# Get upload history
# --------------------------------

def get_history():

    cursor.execute("""
    SELECT * FROM upload_history
    ORDER BY id DESC
    """)

    data = cursor.fetchall()

    return data