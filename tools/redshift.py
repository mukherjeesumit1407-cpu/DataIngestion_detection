import psycopg2
from config.settings import *

def conn():

    return psycopg2.connect(
        host=REDSHIFT_HOST,
        dbname=REDSHIFT_DB,
        user=REDSHIFT_USER,
        password=REDSHIFT_PASS
    )

def query(sql):

    c = conn()
    cur = c.cursor()
    cur.execute(sql)
    rows = cur.fetchall()

    cur.close()
    c.close()

    return rows