import csv
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vova2010!__",
    database="movie_db"
)

cursor = conn.cursor()

with open("movies.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    count = 0

    for row in reader:
        if count >= 1000:
            break

        title = row["name"]
        year = row.get("year") or row.get("release_year")
        genre = row.get("genre") or row.get("genres")

        poster = "https://picsum.photos/300/450?random=" + str(count)

        cursor.execute(
            "INSERT INTO movies (title, year, genre, poster) VALUES (%s, %s, %s, %s)",
            (title, year, genre, poster)
        )

        count += 1

conn.commit()
conn.close()

print("✅ 1000 реальных фильмов добавлено")