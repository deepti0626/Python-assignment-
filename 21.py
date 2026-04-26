import sqlite3

conn = sqlite3.connect("test.db")
cur = conn.cursor()

cur.execute("CREATE TABLE student(id INT, name TEXT)")
conn.commit()
conn.close()