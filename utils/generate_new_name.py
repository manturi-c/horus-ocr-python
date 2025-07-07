import os
import shutil

def generate_new_name(pdf_type, doc_info, pdf_path, output_folder, nit):
    # Convertir a rutas absolutas


    pdf_path = os.path.abspath(pdf_path)
    output_folder = os.path.abspath(output_folder) if output_folder else os.path.dirname(pdf_path)

    # Crear directorio si no existe
    try:
        os.makedirs(output_folder, exist_ok=True)
    except OSError as e:
        print(f"Error al crear directorio: {e}")
        return None

    # Verificar permisos de escritura
    if not os.access(output_folder, os.W_OK):
        print(f"Error: No hay permisos de escritura en {output_folder}")
        return None

    # Generar nuevo nombre base
    #
    if(pdf_type == "NA"):
        # base_filename = f"{pdf_type}_{nit}_FEVE-_{doc_info['type']}_{doc_info['number']}"
        base_filename = os.path.splitext(os.path.basename(pdf_path))[0]

    else:
        base_filename = f"{pdf_type}_{nit}_FEVE-_{doc_info['type']}_{doc_info['number']}"
    extension = ".pdf"

    # Buscar nombre disponible
    counter = 0
    while True:
        new_filename = f"{base_filename}{f'_{counter}' if counter > 0 else ''}{extension}"
        new_filepath = os.path.join(output_folder, new_filename)
        if not os.path.exists(new_filepath):
            break
        counter += 1

    # Mover/renombrar archivo
    try:
        shutil.move(pdf_path, new_filepath)  # Usamos shutil.move en lugar de os.rename
        print(f"Documento movido a: {new_filepath}")
        print(f"Tipo detectado: {doc_info['type']}")
        print(f"Texto coincidente: {doc_info['full_match']}")
        return new_filepath
    except Exception as e:
        print(f"Error al mover archivo: {e}")
        return None
