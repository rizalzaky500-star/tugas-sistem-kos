import os

import mysql.connector


class ConnectionHelper:
    """Satu-satunya pintu koneksi ke MySQL. Kredensial dapat diganti lewat
    environment variable (KOS_DB_HOST, KOS_DB_USER, KOS_DB_PASSWORD, ...)."""

    HOST = os.getenv("KOS_DB_HOST", "localhost")
    PORT = int(os.getenv("KOS_DB_PORT", "3306"))
    USER = os.getenv("KOS_DB_USER", "root")
    PASSWORD = os.getenv("KOS_DB_PASSWORD", "")
    DATABASE = os.getenv("KOS_DB_NAME", "db_kos")

    @classmethod
    def get_connection(cls):
        return mysql.connector.connect(
            host=cls.HOST, port=cls.PORT, user=cls.USER,
            password=cls.PASSWORD, database=cls.DATABASE,
        )
