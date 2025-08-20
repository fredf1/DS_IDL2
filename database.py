import mysql.connector

def get_conexion():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="199620253.*-",
        database="dsi_idl2"
    )
