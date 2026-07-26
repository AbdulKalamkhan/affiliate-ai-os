from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTextEdit,
    QComboBox,
    QMessageBox,
)

from app.database.database import Database
from app.services.seo_service import SEOService


class AIStudioPage(QWidget):

    def __init__(self):
        super().__init__()

        self.db = Database()
        self.seo = SEOService()

        self.build_ui()
        self.load_products()

    # ==================================================
    # UI
    # ==================================================

    def build_ui(self):

        root = QVBoxLayout(self)

        # Title

        title = QLabel("🤖 AI SEO Studio")

        title.setStyleSheet("""
            color:white;
            font-size:28px;
            font-weight:bold;
            padding:10px;
        """)

        root.addWidget(title)

        # Product Selection

        row = QHBoxLayout()

        label = QLabel("Select Product")

        label.setStyleSheet("""
            color:white;
            font-size:15px;
        """)

        self.product_combo = QComboBox()

        self.product_combo.setMinimumHeight(40)

        self.product_combo.setStyleSheet("""
            QComboBox{
                background:#2b2b2b;
                color:white;
                border:1px solid #444;
                border-radius:8px;
                padding:6px;
            }
        """)

        row.addWidget(label)
        row.addWidget(self.product_combo)

        root.addLayout(row)

        # Generate Button

        self.generate_btn = QPushButton("🤖 Generate SEO")

        self.generate_btn.setMinimumHeight(45)

        self.generate_btn.setStyleSheet("""
            QPushButton{
                background:#D4AF37;
                color:black;
                border:none;
                border-radius:8px;
                font-size:15px;
                font-weight:bold;
            }

            QPushButton:hover{
                background:#f2c94c;
            }
        """)

        self.generate_btn.clicked.connect(self.generate_seo)

        root.addWidget(self.generate_btn)

        # SEO Title

        root.addWidget(self.make_label("SEO Title"))

        self.seo_title = QTextEdit()
        self.seo_title.setFixedHeight(70)
        root.addWidget(self.seo_title)

        # Pinterest Title

        root.addWidget(self.make_label("Pinterest Title"))

        self.pin_title = QTextEdit()
        self.pin_title.setFixedHeight(70)
        root.addWidget(self.pin_title)

        # Description

        root.addWidget(self.make_label("Pinterest Description"))

        self.description = QTextEdit()
        self.description.setFixedHeight(130)
        root.addWidget(self.description)

        # Amazon Description

        root.addWidget(self.make_label("Amazon Description"))

        self.amazon_description = QTextEdit()
        self.amazon_description.setFixedHeight(130)
        root.addWidget(self.amazon_description)

        # Hashtags

        root.addWidget(self.make_label("Hashtags"))

        self.hashtags = QTextEdit()
        self.hashtags.setFixedHeight(120)
        root.addWidget(self.hashtags)

        # GEO

        root.addWidget(self.make_label("GEO Keywords"))

        self.geo = QTextEdit()
        self.geo.setFixedHeight(90)
        root.addWidget(self.geo)

        # AEO

        root.addWidget(self.make_label("AEO Keywords"))

        self.aeo = QTextEdit()
        self.aeo.setFixedHeight(90)
        root.addWidget(self.aeo)

        # Save Button

        self.save_btn = QPushButton("💾 Save SEO Package")

        self.save_btn.setMinimumHeight(45)

        self.save_btn.setStyleSheet("""
            QPushButton{
                background:#27ae60;
                color:white;
                border:none;
                border-radius:8px;
                font-size:15px;
                font-weight:bold;
            }

            QPushButton:hover{
                background:#2ecc71;
            }
        """)

        self.save_btn.clicked.connect(self.save_package)

        root.addWidget(self.save_btn)

        root.addStretch()

        # Theme

        self.setStyleSheet("""
            QWidget{
                background:#181818;
            }

            QLabel{
                color:white;
            }

            QTextEdit{
                background:#232323;
                color:white;
                border:1px solid #444;
                border-radius:8px;
                padding:8px;
                font-size:13px;
            }
        """)

    # ==================================================
    # Label
    # ==================================================

    def make_label(self, text):

        label = QLabel(text)

        label.setStyleSheet("""
            color:#D4AF37;
            font-size:15px;
            font-weight:bold;
            padding-top:10px;
        """)

        return label

    # ==================================================
    # Load Products
    # ==================================================

    def load_products(self):

        self.product_combo.clear()

        products = self.db.get_products()

        for product in products:

            product_id = product[0]
            name = product[1]

            self.product_combo.addItem(
                f"{product_id} - {name}",
                product
            )

    # ==================================================
    # Generate SEO
    # ==================================================

    def generate_seo(self):

        product = self.product_combo.currentData()

        if not product:

            QMessageBox.warning(
                self,
                "No Product",
                "Please import a product first."
            )

            return

        package = self.seo.generate_package(product)

        self.seo_title.setPlainText(package["seo_title"])

        self.pin_title.setPlainText(package["pinterest_title"])

        self.description.setPlainText(package["description"])

        self.amazon_description.setPlainText(
            package["amazon_description"]
        )

        self.hashtags.setPlainText(
            "\n".join(package["hashtags"])
        )

        self.geo.setPlainText(
            "\n".join(package["geo_keywords"])
        )

        self.aeo.setPlainText(
            "\n".join(package["aeo_keywords"])
        )

    # ==================================================
    # Save
    # ==================================================

    def save_package(self):

        QMessageBox.information(

            self,

            "Coming Soon",

            "Database saving will be added in the next step."

        )