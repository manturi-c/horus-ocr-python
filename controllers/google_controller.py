import re
import os
from fastapi import Request
from typing import Dict, Optional, Pattern
from services.tesseract import extract_text
from utils.find_document_number import find_document_number
from services.google_ocr_service import get_google_text_from_pdf
from services.google.patterns import DOCUMENT_PATTERNS

#TODO:el sistema debe recorrer una carpeta con los archivos sin nombrar y nombrarlos
#TODO:el sistema tiene que comprobar si el nombre que se va a guardar existe y cambiarlo
#TODO:Se deben separar los regex de los modelos Tesseract y Google

async def rename_document_based_on_content_google(pdf_path,pdf_type,output_folder,nit, request):

        extracted_text = await get_google_text_from_pdf(pdf_path, request)
        if not extracted_text:
            return "No se ha podido extraer el texto"

        # return extracted_text
        text = extracted_text.replace('\n', ' ')
        text = re.sub(r'\s+', ' ', text)
        doc_info = find_document_number(text, DOCUMENT_PATTERNS)
        return doc_info

