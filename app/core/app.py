from PySide6.QtWidgets import QApplication
import sys


class AffiliateAIOS:

    def __init__(self):

        self.app = QApplication(sys.argv)

    def run(self):

        return self.app.exec()