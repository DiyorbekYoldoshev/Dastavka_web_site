from django.db import connection
from contextlib import closing

def dictfetchall(cursor):
    columns = [col[0] for col in cursor.description]
    return [
        dict(zip(columns,row)) for row in cursor.fetchall()
    ]

def dictfetchone(cursor):
    row = cursor.fetchone()
    if row is None:
        return False
    columns = [col[0] for col in cursor.description]
    return dict(zip(columns,row))


def get_product_by_id(product_id):
    with closing(connection.cursor()) as cursor:
        cursor.execute("""SELECT * FROM user_product WHERE id=%s""",[product_id])
        product = dictfetchone(cursor)
        return product

def get_orderproduct_by_id(product_id):
    with closing(connection.cursor()) as cursor:
        cursor.execute("""SELECT * FROM user_order_product WHERE id=%s""",[product_id])
        order_product = dictfetchone(cursor)
        return order_product

def get_user_by_phone(phone_number):
    with closing(connection.cursor()) as cursor:
        cursor.execute("""SELECT * FROM user_customer WHERE id=%s""",[phone_number])
        user = dictfetchone(cursor)
        return user
