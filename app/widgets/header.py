from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QHBoxLayout,
    QLineEdit,
)
from PySide6.QtCore import Qt


class Header(QWidget):
    def __init__(self):
        super().__init__()

        layout = QHBoxLayout(self)

        title = QLabel("Dashboard")
        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
        """)

        search = QLineEdit()
        search.setPlaceholderText("Search...")
        search.setFixedWidth(300)
        search.setStyleSheet("""
            QLineEdit{
                padding:8px;
                border:1px solid #cccccc;
                border-radius:8px;
                background:white;
            }
        """)

        user = QLabel("👤 Abdul Wahid")
        user.setStyleSheet("""
            font-size:16px;
            font-weight:bold;
        """)

        layout.addWidget(title)
        layout.addStretch()
        layout.addWidget(search)
        layout.addSpacing(20)
        layout.addWidget(user)