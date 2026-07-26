from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
)

from app.widgets.stat_card import StatCard
from app.dialogs.product_dialog import ProductDialog
from app.database.database import Database


class DashboardPage(QWidget):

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

        QTableWidget{
            background:#202020;
            color:white;
            border:none;
            gridline-color:#333;
            border-radius:10px;
        }

        QHeaderView::section{
            background:#D4AF37;
            color:black;
            padding:8px;
            font-weight:bold;
            border:none;
        }

        QPushButton{
            background:#D4AF37;
            color:black;
            border:none;
            border-radius:8px;
            font-weight:bold;
            padding:12px;
            font-size:14px;
        }

        QPushButton:hover{
            background:#f2c94c;
        }
        """)

        root = QVBoxLayout(self)

        # -----------------------------
        # Statistics
        # -----------------------------

        stats_layout = QHBoxLayout()

        self.products_card = StatCard("Products", "0")
        self.pin_card = StatCard("Pins Ready", "0")
        self.seo_card = StatCard("SEO Ready", "0")
        self.revenue_card = StatCard("Revenue", "₹0")

        stats_layout.addWidget(self.products_card)
        stats_layout.addWidget(self.pin_card)
        stats_layout.addWidget(self.seo_card)
        stats_layout.addWidget(self.revenue_card)

        root.addLayout(stats_layout)

        # -----------------------------
        # Recent Products
        # -----------------------------

        title = QLabel("Recent Products")
        title.setStyleSheet("""
            font-size:24px;
            font-weight:bold;
            padding-top:20px;
            padding-bottom:10px;
        """)

        root.addWidget(title)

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

        # -----------------------------
        # Quick Actions
        # -----------------------------

        action = QLabel("Quick Actions")

        action.setStyleSheet("""
            font-size:22px;
            font-weight:bold;
            padding-top:20px;
        """)

        root.addWidget(action)

        button_layout = QHBoxLayout()

        self.import_btn = QPushButton("📦 Import Product")
        self.import_btn.clicked.connect(self.open_product_dialog)

        self.seo_btn = QPushButton("🤖 Generate SEO")
        self.pin_btn = QPushButton("📌 Pinterest Package")
        self.image_btn = QPushButton("🖼 Luxury Image")

        button_layout.addWidget(self.import_btn)
        button_layout.addWidget(self.seo_btn)
        button_layout.addWidget(self.pin_btn)
        button_layout.addWidget(self.image_btn)

        root.addLayout(button_layout)

        root.addStretch()

        self.load_products()

    # ----------------------------------
    # Load Products
    # ----------------------------------

    def load_products(self):

        products = self.db.get_products()

        self.table.setRowCount(len(products))

        total_products = len(products)
        total_revenue = 0

        pins_ready = 0
        seo_ready = 0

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

            total_revenue += price if price else 0

            if pin_status == "Ready":
                pins_ready += 1

            if seo_status == "Ready":
                seo_ready += 1

            self.table.setItem(
                row,
                0,
                QTableWidgetItem(str(pid))
            )

            self.table.setItem(
                row,
                1,
                QTableWidgetItem(name)
            )

            self.table.setItem(
                row,
                2,
                QTableWidgetItem(f"₹ {price}")
            )

            self.table.setItem(
                row,
                3,
                QTableWidgetItem(pin_status)
            )

            self.table.setItem(
                row,
                4,
                QTableWidgetItem(seo_status)
            )

            self.table.setItem(
                row,
                5,
                QTableWidgetItem(str(created))
            )

        self.products_card.setValue(total_products)
        self.pin_card.setValue(pins_ready)
        self.seo_card.setValue(seo_ready)
        self.revenue_card.setValue(f"₹ {total_revenue:,.0f}")

    # ----------------------------------
    # Import Product
    # ----------------------------------

    def open_product_dialog(self):

        dialog = ProductDialog()

        if dialog.exec():

            self.load_products()