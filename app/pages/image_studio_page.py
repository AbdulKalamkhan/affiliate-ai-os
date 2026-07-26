from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout
from PySide6.QtCore import Qt


class ImageStudioPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        label = QLabel("🖼 Image Studio (Coming Soon)")
        label.setAlignment(Qt.AlignCenter)

        label.setStyleSheet("""
            font-size:24px;
            color:white;
        """)

        layout.addWidget(label)