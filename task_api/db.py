import pyodbc


def connect_db():
    return pyodbc.connect(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=NARESHREDDY\\SQLEXPRESS13;'
        'DATABASE=connecting_api;'
        'Trusted_Connection=yes;'
        'Encrypt=no;'
    )