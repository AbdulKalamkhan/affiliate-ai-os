from PySide6.QtWidgets import QWidget, QLabel, QHBoxLayout


class TopBar(QWidget):

    def __init__(self):
        super().__init__()

        layout = QHBoxLayout(self)

        title = QLabel("Affiliate AI OS")

        title.setStyleSheet("""
            color:white;
            font-size:24px;
            font-weight:bold;
        """)

        layout.addWidget(title)

        layout.addStretch()

        profile = QLabel("👤 Zora Lifestyle")

        profile.setStyleSheet("""
            color:white;
            font-size:15px;
        """)

        layout.addWidget(profile)