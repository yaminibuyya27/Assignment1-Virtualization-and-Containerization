import os, sys, time, json
import psycopg

# Read environment variables (Docker will provide these)
DB_HOST = os.getenv("DB_HOST", "db")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_USER = os.getenv("DB_USER", "appuser")
DB_PASS = os.getenv("DB_PASS", "secretpw")
DB_NAME = os.getenv("DB_NAME", "appdb")
TOP_N   = int(os.getenv("APP_TOP_N", "5"))

def connect_with_retry(retries=10, delay=2):
    for _ in range(retries):
        try:
            return psycopg.connect(
                host=DB_HOST,
                port=DB_PORT,
                user=DB_USER,
                password=DB_PASS,
                dbname=DB_NAME,
            )
        except Exception:
            print("Waiting for database...", file=sys.stderr)
            time.sleep(delay)
    sys.exit("Could not connect to database")

def main():
    conn = connect_with_retry()
    with conn, conn.cursor() as cur:

        # Total number of trips
        cur.execute("SELECT COUNT(*) FROM trips;")
        total_trips = cur.fetchone()[0]

        # Average fare per city
        cur.execute("""
            SELECT city, AVG(fare)
            FROM trips
            GROUP BY city
            ORDER BY city;
        """)
        by_city = [
            {"city": c, "avg_fare": float(a)}
            for c, a in cur.fetchall()
        ]

        # Top N trips by minutes
        cur.execute("""
            SELECT city, minutes, fare
            FROM trips
            ORDER BY minutes DESC
            LIMIT %s;
        """, (TOP_N,))
        top = [
            {"city": c, "minutes": m, "fare": float(f)}
            for c, m, f in cur.fetchall()
        ]

    summary = {
        "total_trips": total_trips,
        "avg_fare_by_city": by_city,
        "top_by_minutes": top
    }

    # Write output file
    os.makedirs("/out", exist_ok=True)
    with open("/out/summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    # Print to terminal
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
