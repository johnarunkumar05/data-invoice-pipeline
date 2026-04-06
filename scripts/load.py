import sqlite3


def load_to_db(df):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    # =====================================================
    # RESET TABLES (Development Only)
    # =====================================================
    cursor.execute("DROP TABLE IF EXISTS invoices;")
    cursor.execute("DROP TABLE IF EXISTS clients;")
    cursor.execute("DROP TABLE IF EXISTS dim_date;")

    # =====================================================
    # 1. CREATE DIMENSION TABLE: CLIENTS
    # =====================================================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS clients (
        client_id INTEGER PRIMARY KEY AUTOINCREMENT,
        client_name TEXT UNIQUE
    )
    """)

    # =====================================================
    # 2. CREATE DIMENSION TABLE: DATE
    # =====================================================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS dim_date (
        date_id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_date TEXT UNIQUE,
        year INTEGER,
        month INTEGER,
        day INTEGER
    )
    """)

    # =====================================================
    # 3. CREATE FACT TABLE: INVOICES
    # =====================================================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS invoices (
        invoice_id INTEGER PRIMARY KEY,
        client_id INTEGER,
        date_id INTEGER,
        amount REAL,
        status TEXT,

        FOREIGN KEY (client_id) REFERENCES clients(client_id),
        FOREIGN KEY (date_id) REFERENCES dim_date(date_id)
    )
    """)

    # =====================================================
    # ⭐ 4. ADD INDEXES (Performance Optimization)
    # =====================================================
    cursor.execute("""
    CREATE INDEX IF NOT EXISTS idx_invoice_client
    ON invoices(client_id);
    """)

    cursor.execute("""
    CREATE INDEX IF NOT EXISTS idx_invoice_date
    ON invoices(date_id);
    """)

    cursor.execute("""
    CREATE INDEX IF NOT EXISTS idx_invoice_status
    ON invoices(status);
    """)

    print("✅ Indexes Created for Faster Joins & Filtering!")

    # =====================================================
    # 5. INSERT CLIENTS INTO DIMENSION TABLE
    # =====================================================
    for client in df["client"].unique():
        cursor.execute("""
        INSERT OR IGNORE INTO clients (client_name)
        VALUES (?)
        """, (client,))

    # =====================================================
    # 6. INSERT DATES INTO DATE DIMENSION TABLE
    # =====================================================
    for date in df["date"].unique():
        year, month, day = map(int, date.split("-"))

        cursor.execute("""
        INSERT OR IGNORE INTO dim_date (full_date, year, month, day)
        VALUES (?, ?, ?, ?)
        """, (date, year, month, day))

    # =====================================================
    # 7. INSERT INVOICES INTO FACT TABLE
    # =====================================================
    for _, row in df.iterrows():

        # Fetch client_id
        cursor.execute("""
        SELECT client_id FROM clients
        WHERE client_name = ?
        """, (row["client"],))
        client_id = cursor.fetchone()[0]

        # Fetch date_id
        cursor.execute("""
        SELECT date_id FROM dim_date
        WHERE full_date = ?
        """, (row["date"],))
        date_id = cursor.fetchone()[0]

        # Insert invoice row
        cursor.execute("""
        INSERT OR REPLACE INTO invoices
        (invoice_id, client_id, date_id, amount, status)
        VALUES (?, ?, ?, ?, ?)
        """, (
            row["invoice_id"],
            client_id,
            date_id,
            row["amount"],
            row["status"]
        ))

    # =====================================================
    # SAVE AND CLOSE
    # =====================================================
    conn.commit()
    conn.close()

    print("✅ Data Loaded into Star Schema Warehouse with Indexing!")
