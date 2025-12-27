from db.database import get_connection


def get_albums():
    """
    Ritorna tutti gli album con struttura gerarchica
    """
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT id, name, parent_id
        FROM albums
        ORDER BY name
    """)

    rows = cur.fetchall()
    conn.close()
    return rows


def get_media_by_album(album_id):
    """
    Ritorna SOLO i media della cartella selezionata
    (NON ricorsivo, come richiesto)
    """
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM media_files
        WHERE album_id = ?
        ORDER BY filename
    """, (album_id,))

    rows = cur.fetchall()
    conn.close()
    return rows
