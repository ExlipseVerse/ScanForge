from PySide6.QtWidgets import * # importing all the widgets modules
from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QPixmap, QImage
from scanner.scan import *
import os

class HomePage(QWidget):

    navigate_to_edit = Signal(object)

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()
        lable = QLabel("Welcome, Begin with uploading a image")
        lable.setAlignment(
            Qt.AlignmentFlag.AlignHCenter
        )
        lable.setStyleSheet("font-size: 24px;")

        self.selected_img = None

        self.imageLable = QLabel()
        self.imageLable.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )
        # self.imageLable.setScaledContents(True)

        self.removeBtn = QPushButton("Remove")
        self.removeBtn.setStyleSheet("font-size: 24px;")
        self.removeBtn.clicked.connect(self.remove_button_clicked)
        self.removeBtn.hide()


        self.upldBtn = QPushButton("Upload")
        self.upldBtn.setStyleSheet("font-size: 24px;")
        self.upldBtn.clicked.connect(self.upload_button_clicked)
        
        self.fixBtn = QPushButton("Edit")
        self.fixBtn.setStyleSheet("font-size: 24px;")
        self.fixBtn.clicked.connect(self.fix_button_clicked)
        self.fixBtn.hide()

        layout.addWidget(lable)
        layout.addWidget(self.imageLable)
        layout.addWidget(self.removeBtn)
        layout.addWidget(self.fixBtn)
        layout.addWidget(self.upldBtn)

        self.setLayout(layout)

    def upload_button_clicked(self):
        self.upldBtn.setEnabled(False)
        imgFile, _ = QFileDialog.getOpenFileName(
            self,
            "Select Image",
            "",
            "Images (*.png *.jpeg)"
        )
        if imgFile and os.path.exists(imgFile):
            print("selected_file, ", imgFile)
            self.upldBtn.setEnabled(True)
            pixMap = QPixmap(imgFile)
            self.imageLable.setPixmap(pixMap)
            self.selected_img = imgFile
            self.upldBtn.hide()
            self.removeBtn.show()
            self.fixBtn.show()
        
    def remove_button_clicked(self):
        self.imageLable.clear()
        self.selected_img = None
        self.removeBtn.hide()
        self.fixBtn.hide()
        self.upldBtn.show()

    def fix_button_clicked(self):
        self.navigate_to_edit.emit(self.selected_img)

        # img = load_image(self.selected_img)

        # processed = proccess_img(img)

        # cotrs = find_contour(processed)

        # find = find_document(cotrs)

        # draw = draw_document(img, find)

        # if find is None:
        #     QMessageBox.warning(
        #         self,
        #         "ScanForge",
        #         "Could not detect a document in this image."
        #     )
        #     return

        # pixmap = convert_cv_to_pixmap(draw)

        # pixmap = pixmap.scaled(
        #     self.imageLable.size(),
        #     Qt.AspectRatioMode.KeepAspectRatio,
        #     Qt.TransformationMode.SmoothTransformation
        # )

        # self.imageLable.setPixmap(pixmap)
        