from flask import Flask, render_template, request
import cv2
import pytesseract
import numpy as np
import os

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


# 🔤 OCR FUNCTION
def ocr_text(image):
    image = cv2.resize(image, None, fx=2, fy=2)

    # Improve contrast
    image = cv2.equalizeHist(image)

    # Threshold
    _, thresh = cv2.threshold(image, 120, 255, cv2.THRESH_BINARY)

    config = '--psm 7 --oem 3 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'

    text = pytesseract.image_to_string(thresh, config=config)

    text = text.upper()
    text = text.replace(" ", "").replace("\n", "")
    text = ''.join(filter(str.isalnum, text))

    print("OCR RAW:", text)

    return text
def detect_plate(img_path):
    img = cv2.imread(img_path)

    if img is None:
        return "Image error"

    img = cv2.resize(img, (800, 500))
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Try multiple crops (VERY IMPORTANT 🔥)
    h, w = gray.shape

    regions = [
        gray,  # full image
        gray[int(h*0.3):int(h*0.7), int(w*0.2):int(w*0.8)],  # center
        gray[int(h*0.5):h, :],  # lower half
        gray[:, int(w*0.3):int(w*0.9)]  # right side
    ]

    best_text = ""

    for i, region in enumerate(regions):
        text = ocr_text(region)

        if len(text) > len(best_text):
            best_text = text

    if best_text:
        return best_text

    return "Plate not detected"
# 🌐 MAIN ROUTE
@app.route('/', methods=['GET', 'POST'])
def index():
    text = ""

    if request.method == 'POST':
        file = request.files['image']
        if file:
            path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(path)

            text = detect_plate(path)

    return render_template('index.html', text=text)


if __name__ == '__main__':
    app.run(debug=True)