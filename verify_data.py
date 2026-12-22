from database import connect_database

connection = connect_database()

try:

    cursor = connection.execute("""
        SELECT
            COUNT(*) AS total_records,
            COUNT(DISTINCT production_date) AS total_days,
            COUNT(DISTINCT line_name) AS total_lines,
            SUM(produced) AS total_production,
            SUM(defects) AS total_defects,
            SUM(downtime) AS total_downtime
        FROM production
    """)

    results = cursor.fetchone()

    print("\nMANUFACTURING DATABASE SUMMARY")
    print("================================")

    print(f"Total Records: {results[0]}")
    print(f"Total Days: {results[1]}")
    print(f"Production Lines: {results[2]}")
    print(f"Total Production: {results[3]:,}")
    print(f"Total Defects: {results[4]:,}")
    print(f"Total Downtime: {results[5]:,} minutes")

finally:

    connection.close()

    