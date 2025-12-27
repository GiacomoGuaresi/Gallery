from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QPushButton,
    QMessageBox
)
from pathlib import Path

from db.database import init_db
from core.indexer import index_album_tree
from db.queries import get_albums, get_media_by_album
from ui.widgets.album_tree import AlbumTree
from ui.widgets.gallery import GalleryWidget


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Media Manager")
        self.resize(1300, 800)

        init_db()

        # --- PATH ---
        self.project_root = Path(__file__).resolve().parents[2]
        self.album_root = self.project_root / "Album"
        self.thumb_root = self.project_root / "Thumbnails"

        # --- UI ---
        central = QWidget()
        main_layout = QHBoxLayout(central)

        # LEFT SIDEBAR
        left_panel = QVBoxLayout()

        self.index_button = QPushButton("Indicizza Album")
        self.index_button.clicked.connect(self.run_indexing)
        left_panel.addWidget(self.index_button)

        self.album_tree = AlbumTree()
        self.album_tree.itemClicked.connect(self.on_album_selected)
        left_panel.addWidget(self.album_tree)

        # RIGHT PANEL
        self.gallery = GalleryWidget()

        main_layout.addLayout(left_panel, 1)
        main_layout.addWidget(self.gallery, 4)

        self.setCentralWidget(central)

        # Initial load
        self.reload_albums()

    # -----------------------
    # ACTIONS
    # -----------------------

    def run_indexing(self):
        if not self.album_root.exists():
            QMessageBox.critical(
                self,
                "Errore",
                "La cartella 'Album' non esiste nella root del progetto"
            )
            return

        self.index_button.setEnabled(False)
        self.index_button.setText("Indicizzazione in corso...")

        index_album_tree(self.album_root, self.thumb_root)

        self.index_button.setEnabled(True)
        self.index_button.setText("Indicizza Album")

        self.reload_albums()

        QMessageBox.information(
            self,
            "Completato",
            "Indicizzazione terminata correttamente"
        )

    def reload_albums(self):
        albums = get_albums()
        self.album_tree.load_albums(albums)
        self.gallery.clear()

    def on_album_selected(self, item):
        album_id = item.data(0, 256)
        media = get_media_by_album(album_id)
        self.gallery.load_media(media)
