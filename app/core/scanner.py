from pathlib import Path

MEDIA_EXTENSIONS = {".jpg", ".jpeg", ".png", ".mp4", ".mov", ".avi"}

def scan_media(root_path: Path):
    albums = {}

    for path in root_path.rglob("*"):
        if path.is_file() and path.suffix.lower() in MEDIA_EXTENSIONS:
            album = path.parent
            albums.setdefault(album, []).append(path)

    return albums
