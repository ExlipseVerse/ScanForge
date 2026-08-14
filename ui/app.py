from PySide6.QtWidgets import * # importing all the widgets modules
from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QPixmap, QImage
import sys # command line arguments access referring to sys.argv
import os

from scanner.scan import *

from .pages.home import HomePage
from .pages.edit import EditPage

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ScanForge")
        self.resize(900, 700)
        self.setMinimumSize(700, 600)

        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)

        self.home_page = HomePage()
        self.edit_page = EditPage()
        self.stacked_widget.addWidget(self.home_page)
        self.stacked_widget.addWidget(self.edit_page)

        self.home_page.navigate_to_edit.connect(self.go_to_edit_screen)
        self.edit_page.navigate_to_home.connect(self.go_to_home_screen)

    def go_to_edit_screen(self, image_data):
        self.edit_page.set_document_image(image_data)
        self.stacked_widget.setCurrentWidget(self.edit_page)

    def go_to_home_screen(self):
        self.stacked_widget.setCurrentWidget(self.home_page)

app = QApplication(sys.argv) # creating the app 

window = MainWindow() # creating window
window.show() # to the show window important

app.exec() #to start all the events smth