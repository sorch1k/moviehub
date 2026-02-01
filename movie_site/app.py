from flask import Flask, request, render_template_string
import mysql.connector

app = Flask(__name__)

# ---------- НАСТРОЙКИ БД ----------
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Vova2010!__",
    "database": "movie_db"
}

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

# ---------- HTML ШАБЛОНЫ (ВНУТРИ КОДА) ----------

INDEX_HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<title>MovieHub</title>
<style>
body {
    background: #0f0f0f;
    color: #fff;
    font-family: Arial;
}
a { color: #4da6ff; text-decoration: none; }
.grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
    gap: 20px;
}
.card {
    background: #1a1a1a;
    padding: 15px;
    border-radius: 10px;
}
</style>
</head>
<body>

<h1>🎬 MovieHub</h1>

<form method="get">
    <input name="search" placeholder="Поиск фильмов..." value="{{ search }}">
    <button type="submit">Поиск</button>
</form>

<hr>

<div class="grid">
{% for movie in movies %}
    <div class="card">
        <h3>{{ movie.title }}</h3>
        <p>{{ movie.genre }} | {{ movie.year }}</p>
        <a href="/watch/{{ movie.id }}">▶ Смотреть</a>
    </div>
{% endfor %}
</div>

</body>
</html>
"""

WATCH_HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<title>{{ movie.title }}</title>
<style>
body {
    background: #0f0f0f;
    color: #fff;
    font-family: Arial;
}
a { color: #4da6ff; }
</style>
</head>
<body>

<a href="/">← Назад</a>

<h1>{{ movie.title }}</h1>
<p><b>Жанр:</b> {{ movie.genre }}</p>
<p><b>Год:</b> {{ movie.year }}</p>
<p><b>Описание:</b></p>
<p>{{ movie.description }}</p>

</body>
</html>
"""

# ---------- ГЛАВНАЯ СТРАНИЦА ----------

@app.route("/", methods=["GET"])
def index():
    search = request.args.get("search", "")

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if search:
        cursor.execute(
            "SELECT * FROM movies WHERE title LIKE %s LIMIT 100",
            (f"%{search}%",)
        )
    else:
        cursor.execute("SELECT * FROM movies LIMIT 100")

    movies = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template_string(INDEX_HTML, movies=movies, search=search)

# ---------- СТРАНИЦА ФИЛЬМА ----------

@app.route("/watch/<int:movie_id>")
def watch(movie_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM movies WHERE id = %s",
        (movie_id,)
    )
    movie = cursor.fetchone()

    cursor.close()
    conn.close()

    if not movie:
        return "Фильм не найден", 404

    return render_template_string(WATCH_HTML, movie=movie)

# ---------- ЗАПУСК ----------

if __name__ == "__main__":
    app.run(debug=True)