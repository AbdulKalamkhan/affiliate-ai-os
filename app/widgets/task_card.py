from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QVBoxLayout,
)

from PySide6.QtCore import Qt


class TaskCard(QFrame):

    def __init__(self):

        super().__init__()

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

        title = QLabel("Today's Tasks")

        title.setStyleSheet("""

        font-size:20px;

        font-weight:bold;

        color:#D4AF37;

        """)

        layout.addWidget(title)

        tasks = [

            "📦 Import Products",

            "✨ Generate SEO",

            "🖼 Luxury Image",

            "📌 Pinterest Upload",

            "📤 Export Package"

        ]

        for task in tasks:

            lbl = QLabel("☐  " + task)

            lbl.setStyleSheet("""

            font-size:15px;

            padding:6px;

            """)

            layout.addWidget(lbl)

        layout.addStretch()