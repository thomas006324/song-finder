# Song Finder

**IT 145-5 capstone (Lesson 15 proposal and first build, Lesson 16 final project) – Thomas Jara**

A small website where you type a song or an artist and instantly see matching songs from a music database, plus a page of stats about the whole collection.

## Proposal

**What it is.** A website where you type the name of a song or an artist and it shows you the matching songs, with how energetic and danceable each one is.

**Who it is for.** Honestly, it is for me. It extends my Lesson 13 *Songs* problem set: today, the only way to explore `songs.db` is to open `sqlite3` in a terminal and type SQL by hand. Song Finder puts those same questions behind a search box that anyone could use without knowing SQL.

**What it must do to count as finished.**

- Search songs by song name or artist name, with partial matches (typing "drake" finds Drake)
- Show the results in a table with the artist, energy, danceability and tempo
- A Stats page that answers the Lesson 13 questions on a web page: totals and averages, the artists with the most songs, the five longest songs and the most danceable songs
- Every query uses `?` placeholders, so a search cannot cause SQL injection
- Runs with `flask run` and is readable on a phone

**What it will not do.**

- No user accounts or logins
- No adding, editing or deleting songs: the database is read-only
- No playing music or linking to streaming services
- No public hosting: it runs locally (in the CS50 codespace)

**Built with.** Python and Flask, SQLite (the CS50 `songs.db` from Lesson 13), Jinja templates, HTML and CSS.

**What I expect to be hardest.** Getting data from a SQL query with a `JOIN` through Flask into a Jinja template, and making the search safe against SQL injection. If the Stats page defeats me, I will ship the search page alone, because that is the core of the project.

## How to run it

```
cp ../songs/songs.db .
pip install -r requirements.txt   # Flask is already installed in the CS50 codespace
flask run
```

## Files

- `app.py` – the two routes: `/` (search) and `/stats`, and a small `query()` helper that always uses `?` placeholders
- `templates/layout.html` – the shared page layout and navigation
- `templates/index.html` – the search form and results table
- `templates/stats.html` – the Stats page
- `static/style.css` – the stylesheet
