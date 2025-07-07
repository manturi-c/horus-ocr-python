from fastapi import Request
from typing import Dict, Optional, Pattern
from  services.tesseract.extract_text import extract_tesseract_text_from_pdf 
from services.tesseract.find_document_number_service import find_document_number
from services.tesseract.preprocess_text_service import preprocess_text
from services.google_ocr_service import get_google_text_from_pdf
from utils.generate_new_name import generate_new_name
# from '../services/document_services' import extract_tesseract_text_from_pdf,  find_document_number
# Configuración de patrones mejorados

#TODO:el sistema debe recorrer una carpeta con los archivos sin nombrar y nombrarlos
#TODO:el sistema tiene que comprobar si el nombre que se va a guardar existe y cambiarlo
#TODO:Se deben separar los regex de los modelos Tesseract y Google


def rename_document_based_on_content_tesseract(pdf_path):
    extracted_text = extract_tesseract_text_from_pdf(pdf_path)

    if not extracted_text:
        return "No se ha podido extraer el texto"

    text = preprocess_text(extracted_text)
    # return text
    doc_info = find_document_number(text)
    return doc_info
