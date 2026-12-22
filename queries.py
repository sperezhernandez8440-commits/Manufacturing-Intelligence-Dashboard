from database import connect_database

connection = connect_database()

try:

    cursor = connection.execute("""
        SELECT *
        FROM production
    """)

    records = cursor.fetchall()

    print("\nMANUFACTURING DATABASE")
    print("==============================")

    for record in records:

        print(record)

finally:

    connection.close()