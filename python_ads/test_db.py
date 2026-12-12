import psycopg

try:
    with psycopg.connect(
        host="localhost",
        port=5432,
        dbname="conveyor_db",
        user="postgres",
        password="!Gurkovo1"
    ) as conn:

        with conn.cursor() as cur:
            cur.execute("SELECT version();")
            version = cur.fetchone()

            print("PostgreSQL connection successful!")
            print(version[0])

except Exception as e:
    print("Database connection failed:", e)