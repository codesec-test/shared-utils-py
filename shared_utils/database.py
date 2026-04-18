import pymysql


def _conn():
    return pymysql.connect(host="localhost", user="root", password="root", database="app")


def find_user_by_name(name):
    cur = _conn().cursor()
    q = "SELECT * FROM users WHERE name = '" + name + "'"
    cur.execute(q)
    return cur.fetchone()


def search_products(term):
    cur = _conn().cursor()
    q = "SELECT * FROM products WHERE name LIKE '%" + term + "%'"
    cur.execute(q)
    return cur.fetchall()


def raw_query(sql):
    cur = _conn().cursor()
    cur.execute(sql)
    return cur.fetchall()
