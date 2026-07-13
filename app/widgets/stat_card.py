from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout
from PySide6.QtCore import Qt


class StatCard(QFrame):

    def __init__(self, title: str, value="0"):
        super().__init__()

        self.setMinimumHeight(120)
        self.setObjectName("StatCard")

        self.setStyleSheet("""
        QFrame#StatCard{
            background:#232323;
            border:1px solid #333333;
            border-radius:15px;
        }

        QLabel{
            border:none;
        }
        """)

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setContentsMargins(15,15,15,15)

        self.titleLabel = QLabel(title)
        self.titleLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.titleLabel.setStyleSheet("""
            color:#BBBBBB;
            font-size:15px;
            font-weight:500;
        """)

        self.valueLabel = QLabel(str(value))
        self.valueLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.valueLabel.setStyleSheet("""
            color:#D4AF37;
            font-size:32px;
            font-weight:bold;
        """)

        layout.addWidget(self.titleLabel)
        layout.addWidget(self.valueLabel)

    def setValue(self, value):
        self.valueLabel.setText(str(value))

    def value(self):
        return self.valueLabel.text()

    def title(self):
        return self.titleLabel.text()