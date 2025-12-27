CREATE TABLE IF NOT EXISTS albums (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    path TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL,
    parent_id INTEGER,
    FOREIGN KEY (parent_id) REFERENCES albums(id)
);

CREATE TABLE IF NOT EXISTS media_files (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    album_id INTEGER NOT NULL,
    path TEXT UNIQUE NOT NULL,
    filename TEXT NOT NULL,
    type TEXT,
    thumbnail_path TEXT,
    size INTEGER,
    modified_at TEXT,
    hash TEXT,
    FOREIGN KEY (album_id) REFERENCES albums(id)
);
