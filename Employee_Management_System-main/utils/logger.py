from config.database import get_connection

def log_action(action):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO audit_log(action)
        VALUES(%s)
        """,
        (action,)
    )

    conn.commit()

    cursor.close()
    conn.close()