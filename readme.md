-> -> Automatic License Plate Recognition (ALPR) System

This project is a simple **Automatic License Plate Recognition (ALPR)** web application built using **Flask, OpenCV, and Tesseract OCR**.

It allows users to upload an image of a vehicle and automatically detects and extracts the license plate number.

---

->  Features

- Upload vehicle image via web interface
- Detect license plate region
- Extract text using OCR
- Display detected plate on dashboard
- Simple and clean UI

---

->  Technologies Used

-> 1. Flask
- Used to build the web application
- Handles routing and file uploads
- Connects frontend (HTML) with backend  python logic 

---

->2. OpenCV (`opencv-python`)
- Used for image processing
- Converts image to grayscale
- Resizes image
- Applies thresholding
- Crops different regions for better detection

---

-> 3. Tesseract OCR (`pytesseract`)
- Extracts text from processed images
- Recognizes license plate characters
- Configured to detect only A-Z and 0-9

---

-> 4. NumPy
- Helps in handling image arrays
- Used internally with OpenCV operations


---

-> 5. HTML + CSS
- Frontend dashboard for user interaction
- Upload form for images
- Displays detected license plate

---

-> Requirements

Install all dependencies using: pip install -r requirements.txt

---

->Important Setup (VERY IMPORTANT)

->Install Tesseract OCR

1. Download from:
   https://github.com/tesseract-ocr/tesseract

2. Install it (default path recommended)

3. Update path in code if needed:

```python
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'