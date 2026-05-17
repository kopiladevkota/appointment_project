import psycopg2
def get_connection():
  return psycopg2.connect(
      host="localhost",
      database="appointment_mgmt_sys",
      user="postgres",
      password="az@1234",
      port="5432"
  )
def create_table():
  conn = get_connection()
  cur = conn.cursor()
  cur.execute("""
 CREATE TABLE IF NOT EXISTS appointments (
            id SERIAL PRIMARY KEY,
            name VARCHAR(255),
            DATE DATE,
            TIME TIME,
            reason VARCHAR(255)
        )
    """)

  conn.commit()
  cur.close()
  conn.close()
