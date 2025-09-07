# Music Library Database Loader

This Python script ingests a CSV-formatted text file containing track metadata and populates a normalized SQLite  database (`trackdb.sqlite`). It implements a relational schema with referential integrity to support efficient  querying and analysis of music collections.

## Features
Creates and maintains four normalized tables:
    - Artist: unique artist names
    - Genre: unique genre names
    - Album: albums linked to artists
    - Track: tracks linked to albums and genres
Deduplicates records via `INSERT OR IGNORE` and ensures updates via `INSERT OR REPLACE`.
Validates file input and handles errors gracefully.

## Input Format
The program expects a comma-separated file with the following fields:
``` bash
Track Title,Artist Name,Album Title,Play Count,Rating,Length (ms),Genre
```
### Example:
```bash
Another One Bites The Dust,Queen,Greatest Hits,55,100,217103,Rock
```
## Database Schema Overview

The database is normalized into four related tables:
- Artist (`id`, `name`)
- Genre (`id`, `name`)
- Album (`id`, `title`, `artist_id` → `Artist.id`)
- Track (`id`, `title`, `album_id` → `Album.id`, `genre_id` → `Genre.id`, `len`, `rating`, `count`)

### Relationships:
- One *Artist* → Many *Albums*
- One *Album* → Many *Tracks*
- One *Genre* → Many *Tracks*

## Usage

Execute the script with Python 3:
```bash
python tracks.py
```
When prompted, provide the filename:
```bash
tracks.csv
```
The program will parse the file and populate `trackdb.sqlite`.

## Sample Data ([tracks.csv](./tracks.csv))

This repository includes a sample dataset: [tracks.csv](./tracks.csv), which contains example track records.
It allows users to test the script immediately without creating their own file.

You can explore the database afterward using an SQLite client (e.g., [DB Browser for SQLite](https://sqlitebrowser.org/)
) or custom SQL queries.

### Example Query
```sql
SELECT Track.title, Artist.name, Album.title, Genre.name, Track.rating, Track.count
FROM Track
JOIN Album  ON Track.album_id = Album.id
JOIN Artist ON Album.artist_id = Artist.id
JOIN Genre  ON Track.genre_id = Genre.id
ORDER BY Track.rating DESC, Track.count DESC
LIMIT 10;
```
## Creating Your Own CSV File
Most modern music applications allow exporting playlists or libraries to CSV or text files. These files can then be adapted to match the expected input format.

- iTunes / Apple Music
    1. Open iTunes or the Apple Music desktop client.
    2. Select your library or a playlist.
    3. Go to File → Library → Export Playlist.
    4. Choose Text File (.txt) or XML.
    5. Convert to CSV (Excel, Google Sheets, or any converter).

- Spotify

    Spotify does not provide direct CSV export. Use third-party tools such as:
    - [Exportify](https://exportify.net/) - export playlists to CSV.
    - Other Python libraries (e.g., `spotipy`) for programmatic export.

- Windows Media Player
    1. Open your library or playlist.
    2. Right-click and select Save Playlist As….
    3. Save as `.m3u` or `.wpl` file.
Use a converter (e.g., scripts, online tools, Excel) to transform into CSV.

- Other Sources (e.g., YouTube Music, VLC, foobar2000)

    Many allow exporting playlists as `.csv`, `.m3u`, or `.xml`.
These can be cleaned and reformatted to:
    ```bash
    Track Title,Artist Name,Album Title,Play Count,Rating,Length (ms),Genre
    ```
    Ensure that the CSV file you prepare has at least these seven fields in order. Missing values (e.g., play count, rating) can be set to 0.

## Requirements
1. Python 3.x (with sqlite3 standard library)
2. SQLite client (optional, for inspection)