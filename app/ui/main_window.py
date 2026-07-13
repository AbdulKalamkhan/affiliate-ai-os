from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QStackedWidget,
)

from app.ui.sidebar import Sidebar
from app.ui.dashboard import DashboardPage

from app.pages.products_page import ProductsPage
from app.pages.ai_studio_page import AIStudioPage
from app.pages.image_studio_page import ImageStudioPage
from app.pages.pinterest_page import PinterestPage
from app.pages.settings_page import SettingsPage


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # ================= Window =================
        self.setWindowTitle("Affiliate AI OS")
        self.resize(1400, 900)

        # ================= Central Widget =================
        central = QWidget()
        self.setCentralWidget(central)

        # ================= Main Layout =================
        layout = QHBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # ================= Sidebar =================
        self.sidebar = Sidebar()

        # ================= Pages =================
        self.pages = QStackedWidget()

        # Create Pages
        self.dashboard_page = DashboardPage()
        self.products_page = ProductsPage()
        self.ai_page = AIStudioPage()
        self.image_page = ImageStudioPage()
        self.pinterest_page = PinterestPage()
        self.settings_page = SettingsPage()

        # Add Pages to Stack
        self.pages.addWidget(self.dashboard_page)      # Index 0
        self.pages.addWidget(self.products_page)       # Index 1
        self.pages.addWidget(self.ai_page)             # Index 2
        self.pages.addWidget(self.image_page)          # Index 3
        self.pages.addWidget(self.pinterest_page)      # Index 4
        self.pages.addWidget(self.settings_page)       # Index 5

        # ================= Navigation =================

        # Dashboard
        self.sidebar.dashboard_clicked.connect(
            lambda: self.pages.setCurrentIndex(0)
        )

        # Products
        self.sidebar.products_clicked.connect(
            lambda: self.pages.setCurrentIndex(1)
        )

        # AI Studio
        self.sidebar.ai_clicked.connect(
            lambda: self.pages.setCurrentIndex(2)
        )

        # Image Studio
        self.sidebar.image_clicked.connect(
            lambda: self.pages.setCurrentIndex(3)
        )

        # Pinterest
        self.sidebar.pinterest_clicked.connect(
            lambda: self.pages.setCurrentIndex(4)
        )

        # Settings
        self.sidebar.settings_clicked.connect(
            lambda: self.pages.setCurrentIndex(5)
        )

        # Show Dashboard First
        self.pages.setCurrentIndex(0)

        # ================= Add Widgets =================
        layout.addWidget(self.sidebar)
        layout.addWidget(self.pages)