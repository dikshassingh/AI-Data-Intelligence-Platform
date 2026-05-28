import sqlite3

# Create connection
conn = sqlite3.connect(
    "dataset_history.db",
    check_same_thread=False
)

cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS uploads (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    filename TEXT,

    rows INTEGER,

    columns_count INTEGER,

    upload_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()

# --------------------------------
# Save upload history
# --------------------------------

def save_upload_history(
    filename,
    rows,
    columns_count
):

    cursor.execute("""
    INSERT INTO uploads (
        filename,
        rows,
        columns_count
    )

    VALUES (?, ?, ?)
    """, (
        filename,
        rows,
        columns_count
    ))

    conn.commit()

# --------------------------------
# Fetch upload history
# --------------------------------

def get_upload_history():

    cursor.execute("""
    SELECT * FROM uploads
    ORDER BY upload_time DESC
    """)

    return cursor.fetchall()