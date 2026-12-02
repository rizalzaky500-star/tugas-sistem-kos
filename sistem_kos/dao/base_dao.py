from contextlib import closing

from util.database_connection import ConnectionHelper


class BaseDAO:
    """Helper bersama: membuka koneksi lewat ConnectionHelper dan menutupnya otomatis."""

    @staticmethod
    def _ambil(sql: str, params: tuple = ()) -> list:
        with closing(ConnectionHelper.get_connection()) as conn:
            with closing(conn.cursor()) as cur:
                cur.execute(sql, params)
                return cur.fetchall()

    @staticmethod
    def _jalankan(sql: str, params: tuple = ()) -> int:
        with closing(ConnectionHelper.get_connection()) as conn:
            with closing(conn.cursor()) as cur:
                cur.execute(sql, params)
                conn.commit()
                return cur.rowcount
