from django.db import connection
from contextlib import closing

def dictfetchall(cursor):
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns,row)) for row in cursor.fetchall()]

def dictfetchone(cursor):
    row = cursor.fetchone()
    if row is None:
        return False
    columns = [col[0] for col in cursor.description]
    return dict(zip(columns,row))

def get_order_by_user(id):
    with closing(connection.cursor()) as cursor:
        cursor.execute(""" SELECT user_order.id, user_customer.name, user_order.address, user_order.payment_type,user_order.status,user_order.created_at from user_order 
                            INNER JOIN user_customer on user_customer.id=user_order.customer_id 
                            where user_order.customer_id =%s""", [id])
        order = dictfetchall(cursor)
        return order

def get_product_by_order(id):
    with closing(connection.cursor()) as cursor:
        cursor.execute("""SELECT user_order_product.count, user_order_product.price,
        user_order_product.created_at, user_product.title FROM user_order_product
        INNER JOIN user_product ON user_order_product.product_id=user_product.id WHERE order_id=%s""",[id])
        order_product = dictfetchall(cursor)
        return order_product


def get_table():
    with closing(connection.cursor()) as cursor:
        cursor.execute("""SELECT user_order_product.product_id,COUNT(user_order_product.product_id),user_product.title
        FROM user_order_product INNER JOIN user_product ON user_product.id=user_order_product.product_id
        GROUP BY user_order_product.product_id, user_product.title
        ORDER BY count DESC LIMIT 10""")
        table = dictfetchall(cursor)
        return table



