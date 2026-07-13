from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QMessageBox,
)

from app.database.database import Database
from app.dialogs.product_dialog import ProductDialog


class ProductsPage(QWidget):

    def __init__(self):
        super().__init__()

        self.db = Database()

        self.setStyleSheet("""
        QWidget{
            background:#181818;
            color:white;
        }

        QLabel{
            color:white;
        }

        QLineEdit{
            background:#2b2b2b;
            color:white;
            border:1px solid #444;
            border-radius:8px;
            padding:8px;
        }

        QPushButton{
            background:#D4AF37;
            color:black;
            border:none;
            border-radius:8px;
            padding:10px;
            font-weight:bold;
        }

        QPushButton:hover{
            background:#f2c94c;
        }

        QTableWidget{
            background:#202020;
            color:white;
            border:none;
            gridline-color:#333;
        }

        QHeaderView::section{
            background:#D4AF37;
            color:black;
            font-weight:bold;
            padding:8px;
        }
        """)

        root = QVBoxLayout(self)

        title = QLabel("📦 Product Manager")
        title.setStyleSheet("""
            font-size:26px;
            font-weight:bold;
        """)

        root.addWidget(title)

        # ---------------- Top Bar ----------------

        top = QHBoxLayout()

        self.search = QLineEdit()
        self.search.setPlaceholderText("Search Product...")
        self.search.textChanged.connect(self.search_products)

        self.add_btn = QPushButton("➕ Add Product")
        self.refresh_btn = QPushButton("🔄 Refresh")
        self.delete_btn = QPushButton("🗑 Delete Selected")

        self.add_btn.clicked.connect(self.add_product)
        self.refresh_btn.clicked.connect(self.load_products)
        self.delete_btn.clicked.connect(self.delete_product)

        top.addWidget(self.search)
        top.addWidget(self.add_btn)
        top.addWidget(self.refresh_btn)
        top.addWidget(self.delete_btn)

        root.addLayout(top)

        # ---------------- Table ----------------

        self.table = QTableWidget()

        self.table.setColumnCount(6)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "Product",
            "Price",
            "Pinterest",
            "SEO",
            "Created"
        ])

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.table.verticalHeader().setVisible(False)

        root.addWidget(self.table)

        self.load_products()

    # -----------------------------------------

    def load_products(self):

        products = self.db.get_products()

        self.products = products

        self.fill_table(products)

    # -----------------------------------------

    def fill_table(self, products):

        self.table.setRowCount(len(products))

        for row, product in enumerate(products):

            (
                pid,
                name,
                price,
                affiliate,
                image,
                description,
                pin_status,
                seo_status,
                created
            ) = product

            self.table.setItem(row,0,QTableWidgetItem(str(pid)))
            self.table.setItem(row,1,QTableWidgetItem(name))
            self.table.setItem(row,2,QTableWidgetItem(f"₹ {price}"))
            self.table.setItem(row,3,QTableWidgetItem(pin_status))
            self.table.setItem(row,4,QTableWidgetItem(seo_status))
            self.table.setItem(row,5,QTableWidgetItem(str(created)))

    # -----------------------------------------

    def search_products(self):

        keyword = self.search.text().lower()

        if keyword == "":
            self.fill_table(self.products)
            return

        filtered = []

        for product in self.products:

            if keyword in product[1].lower():
                filtered.append(product)

        self.fill_table(filtered)

    # -----------------------------------------

    def add_product(self):

        dialog = ProductDialog()

        if dialog.exec():

            self.load_products()

    # -----------------------------------------

    def delete_product(self):

        row = self.table.currentRow()

        if row < 0:

            QMessageBox.warning(
                self,
                "Delete Product",
                "Please select a product."
            )
            return

        product_id = int(
            self.table.item(row,0).text()
        )

        reply = QMessageBox.question(

            self,

            "Delete",

            "Delete selected product?"

        )

        if reply == QMessageBox.Yes:

            self.db.delete_product(product_id)

            self.load_products()