import pyodbc

def create_connection():
    connection_string = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "Server=localhost,1433;"
        "DATABASE=ComputerRepair;"
        "Trusted_Connection=yes;"
        "Encrypt=yes;"
        "TrustServerCertificate=yes;"
    )

    conn = pyodbc.connect(connection_string)

    try:
        cursor = conn.cursor()
        return conn, cursor

    except Exception:
        conn.close()
        raise