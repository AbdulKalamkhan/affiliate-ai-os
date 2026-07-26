from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel,
)
from PySide6.QtCore import Signal, Qt


class Sidebar(QWidget):
    dashboard_clicked = Signal()
    products_clicked = Signal()
    ai_clicked = Signal()
    image_clicked = Signal()
    pinterest_clicked = Signal()
    settings_clicked = Signal()

    def __init__(self):
        super().__init__()

        self.setFixedWidth(240)

        self.setStyleSheet("""
            QWidget{
                background:#202123;
                color:white;
            }

            QPushButton{
                background:#2c2f33;
                color:white;
                border:none;
                text-align:left;
                padding-left:15px;
                font-size:14px;
                height:45px;
            }

            QPushButton:hover{
                background:#3b82f6;
            }
        """)

        layout = QVBoxLayout(self)

        title = QLabel("Affiliate AI OS")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            font-size:20px;
            font-weight:bold;
            padding:20px;
        """)

        layout.addWidget(title)

        # Dashboard
        self.dashboard_btn = QPushButton("🏠 Dashboard")
        self.dashboard_btn.clicked.connect(self.dashboard_clicked.emit)
        layout.addWidget(self.dashboard_btn)

        # Products
        self.products_btn = QPushButton("📦 Products")
        self.products_btn.clicked.connect(self.products_clicked.emit)
        layout.addWidget(self.products_btn)

        # AI Studio
        self.ai_btn = QPushButton("🤖 AI Studio")
        self.ai_btn.clicked.connect(self.ai_clicked.emit)
        layout.addWidget(self.ai_btn)

        # Image Studio
        self.image_btn = QPushButton("🖼 Image Studio")
        self.image_btn.clicked.connect(self.image_clicked.emit)
        layout.addWidget(self.image_btn)

        # Pinterest
        self.pinterest_btn = QPushButton("📌 Pinterest")
        self.pinterest_btn.clicked.connect(self.pinterest_clicked.emit)
        layout.addWidget(self.pinterest_btn)

        # Settings
        self.settings_btn = QPushButton("⚙ Settings")
        self.settings_btn.clicked.connect(self.settings_clicked.emit)
        layout.addWidget(self.settings_btn)

        layout.addStretch()