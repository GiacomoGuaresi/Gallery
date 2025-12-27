from pathlib import Path
from datetime import datetime
from db.database import get_connection
from utils.hashing import file_hash
from utils.thumbnails import generate_thumbnail

MEDIA_EXTENSIONS = {".jpg", ".jpeg", ".png", ".mp4", ".mov"}

def index_album_tree(root_album: Path, thumb_root: Path):
    conn = get_connection()
    cur = conn.cursor()

    album_map = {}

    for folder in sorted(root_album.rglob("*")):
        if not folder.is_dir():
            continue

        parent = folder.parent
        parent_id = album_map.get(parent)

        cur.execute(
            """
            INSERT OR IGNORE INTO albums (path, name, parent_id)
            VALUES (?, ?, ?)
            """,
            (str(folder), folder.name, parent_id)
        )

        cur.execute("SELECT id FROM albums WHERE path = ?", (str(folder),))
        album_id = cur.fetchone()["id"]
        album_map[folder] = album_id

        for file in folder.iterdir():
            if file.is_file() and file.suffix.lower() in MEDIA_EXTENSIONS:
                stat = file.stat()

                thumb = None
                if file.suffix.lower() in {".jpg", ".jpeg", ".png"}:
                    thumb = generate_thumbnail(file, thumb_root)

                cur.execute(
                    """
                    INSERT OR IGNORE INTO media_files
                    (album_id, path, filename, type, thumbnail_path,
                     size, modified_at, hash)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        album_id,
                        str(file),
                        file.name,
                        file.suffix.lower(),
                        str(thumb) if thumb else None,
                        stat.st_size,
                        datetime.fromtimestamp(stat.st_mtime).isoformat(),
                        file_hash(file)
                    )
                )

    conn.commit()
    conn.close()
