import pytesseract
import numpy as np
from pdf2image import convert_from_path
import cv2

def extract_tesseract_text_from_pdf(pdf_path: str) -> str:
    """Improved OCR extraction for medical forms"""
    try:
        images = convert_from_path(pdf_path, dpi=350)  # Higher DPI
        extracted_text = ""

        for image in images:
            # Preprocess image before OCR
            img = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

            _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY_INV)

            # Try multiple OCR configurations
            configs = [
                    r'--oem 3 --psm 6 -l spa+eng', 
                    r'--oem 3 --psm 11 -l spa+eng',
                    r'--oem 3 --psm 4 -l spa+eng' 
                    ]

            for config in configs:
                text = pytesseract.image_to_string(thresh, config=config)
                extracted_text += text + "\n"

        return extracted_text
    except Exception as e:
        print(f"Error al extraer texto: {e}")
        return ""
