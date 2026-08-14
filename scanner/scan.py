import cv2
import numpy as np
from PySide6.QtGui import QImage, QPixmap

def load_image(img):
    img = cv2.imread(img)
    if img is None:
        raise ValueError("Couldnt load image mb")

    return img

def write_img(filepath, img):
    if img is None:
        raise ValueError("Image is None")

    if img.size == 0:
        raise ValueError("Image is empty")

    success = cv2.imwrite(filepath, img)

    if not success:
        raise IOError(f"OpenCV could not write: {filepath}")

    return True

def proccess_img(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5,5),0)
    edges = cv2.Canny(blurred, 200, 100)

    return edges

def find_contour(edges):
    cotrs, _ = cv2.findContours(edges, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    cotrs = sorted(cotrs, key=cv2.contourArea, reverse=True)
    return cotrs

def find_document(cotrs):
    for cot in cotrs:
        perimeter = cv2.arcLength(
            cot,
            True   
        )

        apprx = cv2.approxPolyDP(cot, perimeter, True)

        if len(apprx) == 4:
            return apprx

        return None


def draw_document(img, document):
    output = img.copy()

    if document is not None:
        cv2.drawContours(
            output,
            [document],
            -1,
            (0,255,0),
            3
        )

    return output

def convert_cv_to_pixmap(cv_img):
    if len(cv_img.shape) == 3:
        height, width, channel = cv_img.shape
        bytes_per_line = channel * width
        q_img = QImage(cv_img.data, width, height, bytes_per_line, QImage.Format.Format_BGR888)
    else:
        height, width = cv_img.shape
        bytes_per_line = width
        q_img = QImage(cv_img.data, width, height, bytes_per_line, QImage.Format.Format_Grayscale8)
    
    return QPixmap.fromImage(q_img)

def write_doc(output):
    cv2.imwrite(
        "output/smth.jpg",
        output
    )

def bw_image_thresh(img, v1, v2):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    thresh, bw_img = cv2.threshold(gray, v1, v2, cv2.THRESH_BINARY)
    # cv2.imshow('True B&W', gray)

    return bw_img

def inc_brightness(img, value):
    if len(img.shape) == 2:
        modified = img.astype(np.int16) + value
        return np.clip(modified, 0, 255).astype(np.uint8)

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)

    v_modified = v.astype(np.int16) + value
    v_clipped = np.clip(v_modified, 0, 255).astype(np.uint8)

    final_hsv = cv2.merge((h, s, v_clipped))

    return cv2.cvtColor(final_hsv, cv2.COLOR_HSV2BGR)