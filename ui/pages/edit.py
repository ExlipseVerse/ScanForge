from PySide6.QtWidgets import * # importing all the widgets modules
from PySide6.QtCore import Qt, Signal
from scanner.scan import *

class EditPage(QWidget):

    navigate_to_home = Signal()

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        self.document = None
        self.processed_img = None

        self.title = QLabel("Edit Scanned Document")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title.setStyleSheet("font-size: 24px; font-weight: 700;")
        layout.addWidget(self.title)

        self.display_label = QLabel()
        self.display_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.display_label.setMinimumHeight(250)
        self.display_label.setMaximumHeight(450)
        self.display_label.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Preferred
        )
        layout.addWidget(self.display_label)

        self.tools_stack = QStackedWidget()
        self.tools_stack.setMinimumHeight(180)
        layout.addWidget(self.tools_stack)

        self.main_menu_widget = QWidget()
        main_menu_layout = QVBoxLayout(self.main_menu_widget)
        
        self.enhance_cat_btn = QPushButton("Enhance Tools ➔")
        self.filters_cat_btn = QPushButton("Filter Tools ➔")
        
        self.enhance_cat_btn.clicked.connect(lambda: self.tools_stack.setCurrentWidget(self.enhance_menu_widget))
        self.filters_cat_btn.clicked.connect(lambda: self.tools_stack.setCurrentWidget(self.filters_menu_widget))
        
        main_menu_layout.addWidget(self.enhance_cat_btn)
        main_menu_layout.addWidget(self.filters_cat_btn)
        
        self.enhance_menu_widget = QWidget()
        enhance_layout = QVBoxLayout(self.enhance_menu_widget)
        
        self.enhance_label = QLabel("Enhance")
        self.enhance_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.enhance_label.setStyleSheet("font-size: 18px;")
        enhance_layout.addWidget(self.enhance_label)

        self.bw_toggle_btn = QPushButton("Enable Black & White Filter")
        self.bw_toggle_btn.setCheckable(True)
        self.bw_toggle_btn.clicked.connect(self.toggle_bw_filter)
        enhance_layout.addWidget(self.bw_toggle_btn)

        self.sliders_container = QWidget()
        sliders_layout = QVBoxLayout(self.sliders_container)
        
        w_row_layout = QHBoxLayout()
        self.w_label = QLabel("Threshold Min: 175")
        self.w_slider = QSlider(Qt.Horizontal)
        self.w_slider.setMinimum(1)
        self.w_slider.setMaximum(255)
        self.w_slider.setValue(175)
        w_row_layout.addWidget(self.w_label)
        w_row_layout.addWidget(self.w_slider)
        sliders_layout.addLayout(w_row_layout)

        y_row_layout = QHBoxLayout()
        self.y_label = QLabel("Threshold Max: 225")
        self.y_slider = QSlider(Qt.Horizontal)
        self.y_slider.setMinimum(1)
        self.y_slider.setMaximum(255)
        self.y_slider.setValue(225)
        y_row_layout.addWidget(self.y_label)
        y_row_layout.addWidget(self.y_slider)
        sliders_layout.addLayout(y_row_layout)

        self.w_slider.valueChanged.connect(self.update_enhance)
        self.y_slider.valueChanged.connect(self.update_enhance)

        enhance_layout.addWidget(self.sliders_container)
        self.sliders_container.setVisible(False)


        self.brightness_label = QLabel("Brightness")
        self.bright_slider = QSlider(Qt.Horizontal)
        self.bright_slider.setMinimum(-100)
        self.bright_slider.setMaximum(100)
        self.bright_slider.setValue(0)
        self.bright_slider.valueChanged.connect(self.update_brightness)

        self.enhance_back_btn = QPushButton("⬅ Back to Categories")
        self.enhance_back_btn.setStyleSheet("background-color: #555; color: white;")
        self.enhance_back_btn.clicked.connect(self.go_back_to_main_menu)


        enhance_layout.addWidget(self.brightness_label)
        enhance_layout.addWidget(self.bright_slider)
        enhance_layout.addWidget(self.enhance_back_btn)

        self.filters_menu_widget = QWidget()
        filters_layout = QVBoxLayout(self.filters_menu_widget)
        
        # self.gray_btn = QPushButton("Grayscale")
        # self.bw_btn = QPushButton("Black & White")
        self.filter_label = QLabel("Soon will be added!!")
        self.filter_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.filter_label.setStyleSheet("font-size: 24px; font-weight: 700px;")

        self.filters_back_btn = QPushButton("⬅ Back to Categories")
        self.filters_back_btn.setStyleSheet("background-color: #555; color: white;")
        self.filters_back_btn.clicked.connect(self.go_back_to_main_menu)
        
        # filters_layout.addWidget(self.gray_btn)
        # filters_layout.addWidget(self.bw_btn)
        filters_layout.addWidget(self.filters_back_btn)
        filters_layout.addWidget(self.filter_label)
        self.tools_stack.addWidget(self.main_menu_widget)
        self.tools_stack.addWidget(self.enhance_menu_widget)
        self.tools_stack.addWidget(self.filters_menu_widget)

        self.save_img_btn = QPushButton("Save Image")
        self.save_img_btn.clicked.connect(self.save_img)
        layout.addWidget(self.save_img_btn)
        
        self.back_btn = QPushButton("Scan Another Image")
        self.back_btn.clicked.connect(self.navigate_to_home.emit)
        layout.addWidget(self.back_btn)

    def go_back_to_main_menu(self):
        self.tools_stack.setCurrentWidget(self.main_menu_widget)

    def set_document_image(self, document_path):
        img = load_image(document_path)
        self.document = img
        self.processed_img = self.document.copy()
        
        self.update_image_display()

        self.bw_toggle_btn.setChecked(False)
        self.sliders_container.setVisible(False)
        self.bw_toggle_btn.setText("Enable Black & White Filter")

        self.bright_slider.setValue(0)
        self.brightness_label.setText("Brightness: 0")

        self.go_back_to_main_menu()

    def toggle_bw_filter(self, checked):
        self.sliders_container.setVisible(checked)

        if checked:
            self.bw_toggle_btn.setText("Disable Black & White Filter")
        else:
            self.bw_toggle_btn.setText("Enable Black & White Filter")

        self.process_image()


    def update_enhance(self):
        self.process_image()


    def update_brightness(self):
        self.brightness_label.setText(
            f"Brightness: {self.bright_slider.value()}"
        )

        self.process_image()

    def apply_current_brightness(self):
        val = self.bright_slider.value()
        if val != 0:
            self.processed_img = inc_brightness(self.processed_img, val)
            
        pix = convert_cv_to_pixmap(self.processed_img)
        self.display_label.setPixmap(pix)

    def update_image_display(self):
        if self.processed_img is None:
            return

        pixmap = convert_cv_to_pixmap(self.processed_img)

        if self.display_label.width() > 0 and self.display_label.height() > 0:
            pixmap = pixmap.scaled(
                self.display_label.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )

        self.display_label.setPixmap(pixmap)

    def process_image(self):
        if self.document is None:
            return

        img = self.document.copy()
        brightness = self.bright_slider.value()

        if brightness != 0:
            img = inc_brightness(img, brightness)

        if self.bw_toggle_btn.isChecked():
            v_min = self.w_slider.value()
            v_max = self.y_slider.value()

            self.w_label.setText(f"Threshold Min: {v_min}")
            self.y_label.setText(f"Threshold Max: {v_max}")

            img = bw_image_thresh(img, v_min, v_max)

        self.processed_img = img
        self.update_image_display()

    def save_img(self):
        if self.processed_img is None:
            QMessageBox.warning(
                self,
                "Warning",
                "No image available to save."
            )
            return

        file_path, selected_filter = QFileDialog.getSaveFileName(
            self,
            "Save Scanned Image As",
            "",
            "JPEG Image (*.jpg);;PNG Image (*.png)"
        )

        if not file_path:
            return
        if selected_filter.startswith("JPEG"):
            if not file_path.lower().endswith((".jpg", ".jpeg")):
                file_path += ".jpg"

        elif selected_filter.startswith("PNG"):
            if not file_path.lower().endswith(".png"):
                file_path += ".png"

        try:
            write_img(file_path, self.processed_img)

            QMessageBox.information(
                self,
                "Success",
                f"Image saved successfully to:\n{file_path}"
            )

        except Exception as e:
            QMessageBox.critical(
                self,
                "System Error",
                f"An error occurred while saving:\n\n"
                f"{type(e).__name__}: {e}"
            )