import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vova2010!__",
    database="movie_db",
)

cursor = conn.cursor()

cursor.execute("SELECT * FROM movies")

for row in cursor.fetchall():
    print(row)

conn.close()