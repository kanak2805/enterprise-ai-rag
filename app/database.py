import sqlite3
import uuid
import os

DB_PATH = "rag.db"


# -----------------------------
# CONNECTION
# -----------------------------
def get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    return conn


# -----------------------------
# INIT DB (FOR DEV)
# -----------------------------
def init_db():
    print("🟡 INIT_DB CALLED - resetting database")

    conn = get_conn()
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS query_logs")

    cursor.execute("""
    CREATE TABLE query_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        request_id TEXT,
        question TEXT,
        answer TEXT,
        latency REAL,
        cost REAL DEFAULT 0,
        has_citation INTEGER DEFAULT 0,
        num_citations INTEGER DEFAULT 0,
        success INTEGER DEFAULT 1,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

    print("🟢 DB INITIALIZED SUCCESSFULLY")


# -----------------------------
# SAVE QUERY (OBSERVABILITY CORE)
# -----------------------------
def save_query(
    request_id,
    question,
    answer,
    latency,
    cost=0,
    has_citation=0,
    num_citations=0,
    success=1
):

    print("💾 save_query CALLED")  # DEBUG 1

    # DEBUG INPUTS
    print("➡️ request_id:", request_id)
    print("➡️ question:", question)
    print("➡️ latency:", latency)
    print("➡️ cost:", cost)
    print("➡️ has_citation:", has_citation)
    print("➡️ num_citations:", num_citations)
    print("➡️ success:", success)

    conn = get_conn()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO query_logs (
                request_id,
                question,
                answer,
                latency,
                cost,
                has_citation,
                num_citations,
                success
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            request_id,
            question,
            answer,
            latency,
            cost,
            has_citation,
            num_citations,
            success
        ))

        conn.commit()

        print("✅ DB INSERT SUCCESS")  # DEBUG 2

    except Exception as e:
        print("❌ DB INSERT FAILED:", str(e))  # DEBUG 3

    finally:
        conn.close()