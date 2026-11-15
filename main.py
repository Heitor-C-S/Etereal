# //////////////////// 
#
# File name: main.py
# By: Heitor Santana - HCS
#
# ////////////////////

# import modules
import sys 
import os

# import qt core
from qt_core import *

# import main window
from gui.main_window.ui_main_window import UI_MainWindow

# main window 
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Etereal")
        # setup ui
        self.ui = UI_MainWindow()
        self.ui.setup_ui(self)
        self.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    sys.exit(app.exec())
