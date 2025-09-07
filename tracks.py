import sqlite3

# create/connect to database
conn = sqlite3.connect("trackdb.sqlite")
cur = conn.cursor()

# drop table if already exists
cur.executescript(
    """
DROP TABLE IF EXISTS Artist;
DROP TABLE IF EXISTS Album;
DROP TABLE IF EXISTS Track;
DROP TABLE IF EXISTS Genre;

# create new tables

CREATE TABLE Artist (
    id  INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    name    TEXT UNIQUE
);

CREATE TABLE Genre (
    id  INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    name    TEXT UNIQUE
);

CREATE TABLE Album (
    id  INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    artist_id  INTEGER,
    title   TEXT UNIQUE
);

CREATE TABLE Track (
    id  INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    title TEXT  UNIQUE,
    album_id  INTEGER,
    genre_id  INTEGER,
    len INTEGER, rating INTEGER, count INTEGER
);
"""
)

# Ask for filename
fname = input("Enter file name: ").strip()

# Validate filename
if len(fname) < 1:
    print("Error: No file name provided.")
    quit()

try:
    handle = open(fname)
except:
    print(f"Error: File '{fname}' not found.")
    quit()

# Sample line format for csv file:
# Another One Bites The Dust,Queen,Greatest Hits,55,100,217103
#              0                      1      2    3  4    5


# process each line
for line in handle:
    line = line.strip()
    pieces = line.split(",")
    # ignore invalid lines
    if len(pieces) < 7:
        continue

    name = pieces[0]
    artist = pieces[1]
    album = pieces[2]
    count = pieces[3]
    rating = pieces[4]
    length = pieces[5]
    genre = pieces[6]

    # print out what we parsed (for debugging)
    # print(name, artist, album, count, rating, length)

    cur.execute(
        """INSERT OR IGNORE INTO Artist (name) 
        VALUES ( ? )""",
        (artist,),
    )
    cur.execute("SELECT id FROM Artist WHERE name = ? ", (artist,))
    artist_id = cur.fetchone()[0]

    cur.execute(
        """INSERT OR IGNORE INTO Genre (name) 
        VALUES ( ? )""",
        (genre,),
    )
    cur.execute("SELECT id FROM Genre WHERE name = ? ", (genre,))
    genre_id = cur.fetchone()[0]

    cur.execute(
        """INSERT OR IGNORE INTO Album (title, artist_id) 
        VALUES ( ?, ? )""",
        (album, artist_id),
    )
    cur.execute("SELECT id FROM Album WHERE title = ? ", (album,))
    album_id = cur.fetchone()[0]

    cur.execute(
        """INSERT OR REPLACE INTO Track
        (title, album_id, genre_id, len, rating, count) 
        VALUES ( ?, ?, ?, ?, ?, ? )""",
        (name, album_id, genre_id, length, rating, count),
    )

conn.commit()
conn.close()
