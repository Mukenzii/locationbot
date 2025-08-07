import psycopg2


class DataBase:
    def __init__(self, name, password, host, user):
        self.database = psycopg2.connect(
            database=name,
            password=password,
            host=host,
            user=user
        )

    def manager(self, sql, *args, commit: bool = False,
                fetchone: bool = False,
                fetchall: bool = False):
        with self.database as db:
            with db.cursor() as cursor:
                cursor.execute(sql, args)
                if commit:
                    return db.commit()
                elif fetchone:
                    return cursor.fetchone()
                elif fetchall:
                    return cursor.fetchall()

    def create_users(self):
        sql = '''CREATE TABLE IF NOT EXISTS users(
            telegram_id BIGINT PRIMARY KEY,
            contact VARCHAR(20) UNIQUE
        )'''
        self.manager(sql, commit=True)

    def check_users(self, telegram_id):
        sql = '''SELECT * FROM users WHERE telegram_id = %s'''

        return self.manager(sql, telegram_id, fetchone=True)


    def insert_information(self, telegram_id, contact):
        sql = '''INSERT INTO users (telegram_id, contact)
        VALUES (%s, %s)
        ON CONFLICT (telegram_id) DO NOTHING'''

        return self.manager(sql, telegram_id, contact, commit=True)