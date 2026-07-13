from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QVBoxLayout,
)

from PySide6.QtCore import Qt


class ActivityPanel(QFrame):

    def __init__(self):
        super().__init__()

        self.setMinimumWidth(320)

        self.setStyleSheet("""
        QFrame{
            background:#1B1B1B;
            border:1px solid #2F2F2F;
            border-radius:15px;
        }

        QLabel{
            color:white;
            background:transparent;
        }
        """)

        layout = QVBoxLayout(self)

        title = QLabel("Recent Activity")

        title.setStyleSheet("""
            font-size:20px;
            font-weight:bold;
            color:#D4AF37;
            padding-bottom:10px;
        """)

        layout.addWidget(title)

        activities = [

            ("10:15", "Amazon Product Imported"),

            ("10:22", "SEO Package Generated"),

            ("10:35", "Luxury Image Ready"),

            ("10:48", "Pinterest Package Created"),

            ("11:02", "Export Completed")

        ]

        for time, text in activities:

            item = QLabel(f"🕒 {time}   {text}")

            item.setStyleSheet("""
                font-size:14px;
                padding:8px;
                border-bottom:1px solid #2F2F2F;
            """)

            layout.addWidget(item)

        layout.addStretch()