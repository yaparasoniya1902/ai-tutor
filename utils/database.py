import mysql.connector
import hashlib


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Chandhu@123",
        database="studypro"
    )


# ---------------- PASSWORD ----------------

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# ---------------- USER AUTH ----------------

def add_user(email, password):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (email, password) VALUES (%s, %s)",
            (email, hash_password(password))
        )
        conn.commit()
        return True
    except:
        return False
    finally:
        cursor.close()
        conn.close()


def verify_user(email, password):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT password FROM users WHERE email=%s",
        (email,)
    )

    result = cursor.fetchone()

    cursor.close()
    conn.close()

    return result and result[0] == hash_password(password)


# ---------------- USER STATS ----------------

def get_user_stats(email):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT topics_learned, quizzes_taken, slides_created
        FROM users
        WHERE email=%s
    """, (email,))

    result = cursor.fetchone()

    cursor.close()
    conn.close()

    return result if result else (0, 0, 0)


def update_stat(email, field):

    allowed_fields = ["topics_learned", "quizzes_taken", "slides_created"]

    if field not in allowed_fields:
        return

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(f"""
        UPDATE users
        SET {field} = {field} + 1
        WHERE email=%s
    """, (email,))

    conn.commit()
    cursor.close()
    conn.close()


# ---------------- QUIZ HISTORY ----------------

def save_quiz_history(email, topic, score, total):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO quiz_history (email, topic, score, total)
        VALUES (%s, %s, %s, %s)
    """, (email, topic, score, total))

    conn.commit()
    cursor.close()
    conn.close()


def get_quiz_history(email):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT topic, score, total, created_at
        FROM quiz_history
        WHERE email=%s
        ORDER BY created_at DESC
    """, (email,))

    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result


# ---------------- CONTENT HISTORY (Tutor) ----------------

def save_content(email, content_type, topic, content):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO content_history (email, type, topic, content)
        VALUES (%s, %s, %s, %s)
    """, (email, content_type, topic, content))

    conn.commit()
    cursor.close()
    conn.close()


def get_content_history(email, content_type):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT topic, created_at
        FROM content_history
        WHERE email=%s AND type=%s
        ORDER BY created_at DESC
    """, (email, content_type))

    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result


# ---------------- SLIDE HISTORY ----------------

def save_slide_history(email, topic, slide_count):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO slides_history (email, topic, slide_count)
        VALUES (%s, %s, %s)
    """, (email, topic, slide_count))

    conn.commit()
    cursor.close()
    conn.close()


def get_slide_history(email):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT topic, slide_count, created_at
        FROM slides_history
        WHERE email=%s
        ORDER BY created_at DESC
    """, (email,))

    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result
def get_daily_activity(email):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT DATE(created_at) as day, COUNT(*) as total
        FROM (
            SELECT created_at FROM quiz_history WHERE email=%s
            UNION ALL
            SELECT created_at FROM content_history WHERE email=%s
            UNION ALL
            SELECT created_at FROM slides_history WHERE email=%s
        ) as activity
        GROUP BY day
        ORDER BY day
    """, (email, email, email))

    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result