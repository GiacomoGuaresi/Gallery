from PyQt6.QtWidgets import (
    QWidget, QGridLayout, QLabel, QScrollArea
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt
from pathlib import Path

THUMB_SIZE = 150
COLUMNS = 5


class GalleryWidget(QScrollArea):
    def __init__(self):
        super().__init__()

        self.setWidgetResizable(True)

        self.container = QWidget()
        self.layout = QGridLayout(self.container)
        self.layout.setSpacing(10)

        self.setWidget(self.container)

        # Placeholder grigio
        self.placeholder = QPixmap(THUMB_SIZE, THUMB_SIZE)
        self.placeholder.fill(Qt.GlobalColor.lightGray)

    def clear(self):
        while self.layout.count():
            item = self.layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

    def load_media(self, media_list):
        self.clear()

        row = 0
        col = 0

        for media in media_list:
            label = QLabel()
            label.setFixedSize(THUMB_SIZE, THUMB_SIZE)
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setStyleSheet("border: 1px solid #444;")

            thumb_path = media["thumbnail_path"]

            if thumb_path and Path(thumb_path).exists():
                pixmap = QPixmap(thumb_path)
            else:
                pixmap = self.placeholder

            pixmap = pixmap.scaled(
                THUMB_SIZE,
                THUMB_SIZE,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )

            label.setPixmap(pixmap)

            self.layout.addWidget(label, row, col)

            col += 1
            if col >= COLUMNS:
                col = 0
                row += 1
