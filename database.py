import sqlite3
import uuid
from datetime import datetime



DB_NAME = "results.db"



def create_database():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS results (

        id TEXT PRIMARY KEY,

        title TEXT,

        summary TEXT,

        strengths TEXT,

        created_at TEXT,

        views INTEGER DEFAULT 0

    )
    """)


    conn.commit()

    conn.close()




def save_result(profile):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()


    result_id = str(uuid.uuid4())[:8]


    cursor.execute(
        """
        INSERT INTO results
        (
        id,
        title,
        summary,
        strengths,
        created_at,
        views
        )

        VALUES (?,?,?,?,?,?)
        """,
        (
            result_id,
            profile["title"],
            profile["summary"],
            str(profile["strengths"]),
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            0
        )
    )


    conn.commit()

    conn.close()


    return result_id





def get_result(result_id):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT * FROM results WHERE id=?
        """,
        (result_id,)
    )


    result = cursor.fetchone()


    # زيادة عدد الزيارات

    if result:

        cursor.execute(
            """
            UPDATE results
            SET views = views + 1
            WHERE id=?
            """,
            (result_id,)
        )

        conn.commit()


    conn.close()


    return result





def get_statistics():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()


    cursor.execute(
        "SELECT COUNT(*) FROM results"
    )

    total = cursor.fetchone()[0]


    cursor.execute(
        """
        SELECT title, COUNT(*)
        FROM results
        GROUP BY title
        ORDER BY COUNT(*) DESC
        LIMIT 5
        """
    )


    popular = cursor.fetchall()


    conn.close()


    return {
        "total": total,
        "popular": popular
    }