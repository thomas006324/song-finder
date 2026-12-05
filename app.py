"""Song Finder: a small Flask site that puts the Lesson 13 Songs queries behind a search page."""

import sqlite3

from flask import Flask, render_template, request

app = Flask(__name__)
DATABASE = "songs.db"


def query(sql, *args):
    """Run one SQL query with ? placeholders and return the rows as dictionaries."""
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    rows = connection.execute(sql, args).fetchall()
    connection.close()
    return [dict(row) for row in rows]


@app.route("/")
def index():
    # The search box uses GET, so the search shows in the URL and can be shared
    q = request.args.get("q", "").strip()
    songs = []
    if q:
        # User input only ever goes in through ? placeholders, never pasted into the SQL
        songs = query(
            """
            SELECT songs.name AS song, artists.name AS artist, songs.energy,
                   songs.danceability, songs.tempo
            FROM songs JOIN artists ON songs.artist_id = artists.id
            WHERE songs.name LIKE ? OR artists.name LIKE ?
            ORDER BY artists.name, songs.name
            """,
            "%" + q + "%",
            "%" + q + "%",
        )
    return render_template("index.html", q=q, songs=songs)


@app.route("/stats")
def stats():
    # The same questions as Lesson 13, now answered on a web page
    overall = query("SELECT COUNT(*) AS total, AVG(energy) AS energy, AVG(danceability) AS dance FROM songs")[0]
    longest = query(
        "SELECT name, duration_ms FROM songs ORDER BY duration_ms DESC LIMIT 5"
    )
    danceable = query(
        "SELECT name FROM songs WHERE danceability > 0.75 AND energy > 0.75 AND valence > 0.75"
    )
    artists = query(
        """
        SELECT artists.name AS artist, COUNT(*) AS songs, AVG(songs.energy) AS energy
        FROM songs JOIN artists ON songs.artist_id = artists.id
        GROUP BY artists.id
        ORDER BY songs DESC, artist
        LIMIT 10
        """
    )
    return render_template(
        "stats.html", overall=overall, longest=longest, danceable=danceable, artists=artists
    )
