import sqlite3

def test_database_connection():
    # Connect to the SQLite database
    conn = sqlite3.connect('test.db')
    cursor = conn.cursor()

    # Execute a simple query to check the connection
    cursor.execute("SELECT * from albums")
    result = cursor.fetchall()
    print(result)
    print(cursor.description)  # Print column names
    # Close the connection
    conn.close()