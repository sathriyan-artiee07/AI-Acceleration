from db_connection import get_connection

conn = get_connection()

if conn:
    print("Connection established!")

    conn.close()

    print("Connection closed!")
else:
    print("Unable to connect to database.")