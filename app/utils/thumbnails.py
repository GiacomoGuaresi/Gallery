from PIL import Image
from pathlib import Path
import hashlib

THUMB_SIZE = (256, 256)

def thumbnail_path_for(file_path: Path, thumb_root: Path):
    h = hashlib.sha1(str(file_path).encode()).hexdigest()
    sub = h[:2]
    return thumb_root / sub / f"{h}.jpg"

def generate_thumbnail(file_path: Path, thumb_root: Path):
    thumb_path = thumbnail_path_for(file_path, thumb_root)
    thumb_path.parent.mkdir(parents=True, exist_ok=True)

    if thumb_path.exists():
        return thumb_path

    try:
        with Image.open(file_path) as img:
            img.thumbnail(THUMB_SIZE)
            img.convert("RGB").save(thumb_path, "JPEG", quality=85)
        return thumb_path
    except Exception:
        return None
