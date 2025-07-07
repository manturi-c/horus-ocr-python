#NOTE: Tutorial google extracted from: https://www.youtube.com/watch?v=6fylP4JMzjo&t=1553s
from datetime import datetime
import os
from pathlib import Path
from fastapi import Request
from controllers.tesseract_controller import rename_document_based_on_content_tesseract
from controllers.google_controller import rename_document_based_on_content_google
# from document_ocr_google import get_google_text_from_pdf 
# from services.google_ocr_service import get_google_text_from_pdf
from utils.generate_new_name import generate_new_name

async def rename_document_based_on_content(request: Request, pdf_path,data):

    # pdf_path = data['url']
    print("pdf_path ", pdf_path)
    o_filename = os.path.basename(pdf_path)
    pdf_type = data['type']
    print(f"pdf type: {pdf_type}")
    nit = data['nit']
    print(f"data: {nit}")
    output_folder = Path( data['url'] + '_renamed' )
    print(f"output_folder: {output_folder}")
    if not output_folder.exists():
        output_folder.mkdir(parents=True, exist_ok=True)

    if pdf_type == "RAN":
        doc_info =  await rename_document_based_on_content_google(pdf_path,pdf_type,output_folder,nit, request)

    else:
        doc_info = rename_document_based_on_content_tesseract(pdf_path)


    if doc_info ==None:
        generate_new_name('NA',doc_info,pdf_path,output_folder ,nit)
        print("No se encontro el patron del nombre de archivo {pdf_path}")
        return f"No se encontro el patron del nombre de archivo {pdf_path}"

    if doc_info:
        return generate_new_name(pdf_type,doc_info,pdf_path,output_folder ,nit)
    else:
        print("No se encontro el patron del nombre de archivo {pdf_path}")
        generate_new_name('NA',doc_info,pdf_path,output_folder ,nit)
        return "No se encontró ningún número de documento válido en el archivo."


def list_file_on_folder(url_folder):
    """
    Recibe la ruta de una carpeta (local, no URL HTTP),
    y devuelve una lista con los nombres de todos los archivos que contiene (no incluye carpetas).
    """
    if not os.path.isdir(url_folder):
        raise ValueError(f"La ruta '{url_folder}' no es una carpeta válida.")

    files = []
    for name in os.listdir(url_folder):
        print("filename: {name}")
        # route = url_folder
        route = os.path.join(url_folder, name)

        print("route: {route}")
        if os.path.isfile(route):
            files.append(route)
    
    return files

