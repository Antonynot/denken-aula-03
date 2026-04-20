import time, psycopg2

while True:
    try:
        conn = psycopg2.connect(host="postgres", dbname="jobsdb", user="postgres", password="postgres")
        cur = conn.cursor()
        cur.execute("INSERT INTO job_log (job_name) VALUES ('job')")
        conn.commit()
        print("job inserted")
    except Exception as e:
        print(e)
    time.sleep(5)
