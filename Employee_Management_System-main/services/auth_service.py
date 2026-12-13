from config.database import get_connection


class AuthService:

    def register_user(self, user):

        try:

            conn = get_connection()

            cursor = conn.cursor()

            query = """
            INSERT INTO users
            (
                username,
                password,
                role
            )
            VALUES
            (%s,%s,%s)
            """

            values = (
                user.username,
                user.password,
                user.role
            )

            cursor.execute(query, values)

            conn.commit()

            print("User Registered Successfully")

        except Exception as e:

            print("Error:", e)

        finally:

            cursor.close()
            conn.close()


    def login(self, username, password):

        try:

            conn = get_connection()

            cursor = conn.cursor()

            query = """
            SELECT *
            FROM users
            WHERE username=%s
            AND password=%s
            """

            cursor.execute(
                query,
                (username, password)
            )

            user = cursor.fetchone()

            if user:

                print("Login Successful")

                return True

            else:

                print("Invalid Credentials")

                return False

        except Exception as e:

            print("Error:", e)

            return False

        finally:

            cursor.close()
            conn.close()