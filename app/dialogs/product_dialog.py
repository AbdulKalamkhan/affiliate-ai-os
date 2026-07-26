from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QFormLayout,
    QLineEdit,
    QTextEdit,
    QDoubleSpinBox,
    QPushButton,
    QHBoxLayout,
    QMessageBox,
)
from PySide6.QtCore import Qt

from app.database.database import Database


class ProductDialog(QDialog):

    def __init__(self):
        super().__init__()

        self.db = Database()

        self.setWindowTitle("Import Product")
        self.setFixedSize(650, 500)

        self.setStyleSheet("""
        QDialog{
            background:#202020;
            color:white;
        }

        QLabel{
            color:white;
            font-size:14px;
            font-weight:bold;
        }

        QLineEdit,
        QTextEdit,
        QDoubleSpinBox{
            background:#2b2b2b;
            color:white;
            border:1px solid #444;
            border-radius:8px;
            padding:8px;
            font-size:13px;
        }

        QLineEdit:focus,
        QTextEdit:focus,
        QDoubleSpinBox:focus{
            border:1px solid #D4AF37;
        }

        QPushButton{
            background:#D4AF37;
            color:black;
            border:none;
            border-radius:8px;
            padding:10px;
            font-size:14px;
            font-weight:bold;
        }

        QPushButton:hover{
            background:#f2c94c;
        }
        """)

        self.build_ui()

    # -------------------------------------------------
    # UI
    # -------------------------------------------------

    def build_ui(self):

        layout = QVBoxLayout(self)

        form = QFormLayout()

        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("Product Name")

        self.price_edit = QDoubleSpinBox()
        self.price_edit.setMaximum(99999999)
        self.price_edit.setDecimals(2)
        self.price_edit.setPrefix("₹ ")

        self.affiliate_edit = QLineEdit()
        self.affiliate_edit.setPlaceholderText(
            "https://affiliate-link.com"
        )

        self.image_edit = QLineEdit()
        self.image_edit.setPlaceholderText(
            "https://image-url.com/image.jpg"
        )

        self.description_edit = QTextEdit()
        self.description_edit.setPlaceholderText(
            "Product Description..."
        )
        self.description_edit.setMinimumHeight(120)

        form.addRow("Product Name", self.name_edit)
        form.addRow("Price", self.price_edit)
        form.addRow("Affiliate URL", self.affiliate_edit)
        form.addRow("Image URL", self.image_edit)
        form.addRow("Description", self.description_edit)

        layout.addLayout(form)

        buttons = QHBoxLayout()

        self.save_btn = QPushButton("💾 Save Product")
        self.cancel_btn = QPushButton("❌ Cancel")

        self.save_btn.clicked.connect(self.save_product)
        self.cancel_btn.clicked.connect(self.reject)

        buttons.addWidget(self.save_btn)
        buttons.addWidget(self.cancel_btn)

        layout.addStretch()
        layout.addLayout(buttons)

    # -------------------------------------------------
    # Validation
    # -------------------------------------------------

    def validate(self):

        if not self.name_edit.text().strip():

            QMessageBox.warning(
                self,
                "Validation Error",
                "Product Name is required."
            )

            return False

        if self.price_edit.value() <= 0:

            QMessageBox.warning(
                self,
                "Validation Error",
                "Price must be greater than zero."
            )

            return False

        return True

    # -------------------------------------------------
    # Save Product
    # -------------------------------------------------

    def save_product(self):

        if not self.validate():
            return

        try:

            self.db.add_product(

                self.name_edit.text().strip(),

                self.price_edit.value(),

                self.affiliate_edit.text().strip(),

                self.image_edit.text().strip(),

                self.description_edit.toPlainText().strip()

            )

            QMessageBox.information(

                self,

                "Success",

                "Product imported successfully."

            )

            self.accept()

        except Exception as e:

            QMessageBox.critical(

                self,

                "Database Error",

                str(e)

            )