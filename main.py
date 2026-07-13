import sys

from PySide6.QtWidgets import QApplication

from app.database.database import Database
from app.ui.main_window import MainWindow


def main():

    # Create Database Automatically
    Database()

    # Start Application
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()