import pymysql

from pymysql.cursors import DictCursor
from config import DB_CONFIG

def get_conn():
    return pymysql.connect(**DB_CONFIG, cursorclass=DictCursor)

def query_one(sql, params=None):
    conn = get_conn()
    try:
        with conn.cursor() as cursor:
            cursor.execute(sql, params)
            result = cursor.fetchone()
            return result
    finally:
        conn.close()

def query_all(sql, params=None):
    conn = get_conn()
    try:
        with conn.cursor() as cursor:
            cursor.execute(sql, params)
            result = cursor.fetchall()
            return result
    finally:
        conn.close()

def execute_sql(sql, params=None):
    conn = get_conn()
    try:
        with conn.cursor() as cursor:
            cursor.execute(sql, params)
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
