from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt


class DashboardPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("🏠 Dashboard")
        title.setAlignment(Qt.AlignLeft)

        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
            color:white;
            padding:10px;
        """)

        layout.addWidget(title)
        layout.addStretch()