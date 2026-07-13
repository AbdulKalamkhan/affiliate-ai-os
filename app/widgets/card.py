from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout
from PySide6.QtCore import Qt


class DashboardCard(QFrame):
    def __init__(self, title, value):
        super().__init__()

        self.setFixedSize(220, 120)

        self.setStyleSheet("""
            QFrame{
                background:white;
                border-radius:12px;
                border:1px solid #dddddd;
            }
        """)

        layout = QVBoxLayout(self)

        value_label = QLabel(value)
        value_label.setAlignment(Qt.AlignCenter)
        value_label.setStyleSheet("""
            font-size:30px;
            font-weight:bold;
        """)

        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("""
            font-size:14px;
            color:gray;
        """)

        layout.addStretch()
        layout.addWidget(value_label)
        layout.addWidget(title_label)
        layout.addStretch()