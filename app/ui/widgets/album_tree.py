from PyQt6.QtWidgets import QTreeWidget, QTreeWidgetItem


class AlbumTree(QTreeWidget):
    def __init__(self):
        super().__init__()
        self.setHeaderHidden(True)

    def load_albums(self, albums):
        """
        albums: rows sqlite con id, name, parent_id
        """
        self.clear()

        items = {}

        # --- PASSO 1: crea TUTTI i nodi ---
        for album in albums:
            item = QTreeWidgetItem([album["name"]])
            item.setData(0, 256, album["id"])
            items[album["id"]] = item

        # --- PASSO 2: collega la gerarchia ---
        for album in albums:
            item = items[album["id"]]
            parent_id = album["parent_id"]

            if parent_id and parent_id in items:
                items[parent_id].addChild(item)
            else:
                self.addTopLevelItem(item)

        self.expandAll()
