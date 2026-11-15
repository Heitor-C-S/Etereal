# //////////////////// 
#
# File name: ui_main_window.py
# By: Heitor Santana - HCS
#
# ////////////////////

from qt_core import *

class UI_MainWindow(object):
    def setup_ui(self, parent):
        if not parent.objectName():
            parent.setObjectName("MainWindow")

        #define window size
        parent.resize(1200, 720)
        parent.setMinimumSize(960, 540)

        #define central frame
        self.central_frame = QFrame()

        #create main layout
        self.main_layout = QVBoxLayout(self.central_frame)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        #left menu
        self.left_menu = QFrame()
        self.left_menu.setStyleSheet("background-color: #44475a")
        self.left_menu.setMaximumHeight(50)

        # content
        self.content = QFrame()
        self.content.setStyleSheet("background-color: #282a36")

        # add widgets to app
        self.main_layout.addWidget(self.left_menu)
        self.main_layout.addWidget(self.content)

        #set central widget
        parent.setCentralWidget(self.central_frame)
