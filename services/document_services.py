import re
import os
import pytesseract
import numpy as np
from pdf2image import convert_from_path
import tempfile
import cv2
from utils.patterns import DOCUMENT_PATTERNS
from typing import Dict, Optional
#this function extract the whole text from the file or document


#This function is programmed to find the identification document of every patient
def find_document_number(text: Optional[str], google) -> Optional[Dict[str, str]]:
    """Busca números de documento en el texto usando múltiples patrones y validaciones."""

    # return text
    if google == False:
        text = preprocess_text(text)
    else:
        text = preprocess_text_google(text)

    print('*=====extracted_ocr_text_preprocess====================================*')
    print(text)
    for doc_type, config in DOCUMENT_PATTERNS.items():
        print(f"\nChecking type: {doc_type}")
        for pattern in config['patterns']:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                number = match.group(1)
                if number and config['validation'](number):
                    return {
                            'type': doc_type,
                            'number': number,
                            'full_match': match.group(0)
                            }
    return None



def preprocess_text(text: str) -> str:
    """Enhanced preprocessing for medical OCR"""
    if not text:
        return ""

    # First pass: Fix common medical term corruptions
    medical_corrections = {
        r'H[1I]57[0O]R1[4A] C1[1I]N1C[4A]': 'HISTORIA CLINICA',
        r'N°? H[1I][5S][T7][0O]R1[4A]': 'N° HISTORIA CLINICA',
        r'MC06N71F1C4C1Ó': 'IDENTIFICACIÓN',
        r'[0O]F7[4A]1M[6G]': 'OFTALMOLÓGICA'
    }

    for pattern, correction in medical_corrections.items():
        text = re.sub(pattern, correction, text, flags=re.IGNORECASE)

    # Preserve line breaks but clean them
    text = re.sub(r'\n+', '\n', text)  # Multiple newlines to single
    text = re.sub(r'[^\S\n]+', ' ', text)  # Multiple spaces to single, keep newlines

    # Gentle character corrections (only for digits)
    digit_corrections = {
        'O': '0', 'o': '0', 'l': '1', 'I': '1',
        'S': '5', 'Z': '2', 'T': '7'
    }
    for wrong, right in digit_corrections.items():
        text = re.sub(rf'(?<=\d){wrong}(?=\d)', right, text)  # Only between digits

    return text





def generate_new_name(pdf_type,doc_info, pdf_path, output_folder):

    # Generar nuevo nombre de archivo
    new_filename = f"{pdf_type}_{doc_info['type']}_{doc_info['number']}.pdf"

    # Determinar ruta de destino
    if output_folder:
        os.makedirs(output_folder, exist_ok=True)
        new_filepath = os.path.join(output_folder, new_filename)
    else:
        new_filepath = os.path.join(os.path.dirname(pdf_path), new_filename)

    # Renombrar archivo
    try:
        os.rename(pdf_path, new_filepath)
        print(f"Documento renombrado a: {new_filepath}")
        print(f"Tipo detectado: {doc_info['type']}")
        print(f"Texto coincidente: {doc_info['full_match']}")
        return new_filepath
    except Exception as e:
        print(f"Error al renombrar archivo: {e}")

def preprocess_text_google(text):

    text = text.replace('\n', ' ')
    text = re.sub(r'\s+', ' ', text)
    return text
