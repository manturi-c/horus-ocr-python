import os
import zipfile
def download_zip_file( url, sftp):
    try:
        print(f"downloading files from {url}")
        filename = os.path.basename(url)
        print(filename)
        local_path = os.path.join('downloads',filename)
        print("local_path: ", local_path)
        os.makedirs("downloads", exist_ok=True)
        print(f"Downloading {url} to {local_path}...")
        sftp.get(url, local_path)
        print("Download completed successfully!")
        return local_path

    except Exception as e:
        error = f"An error occurred on download_zip_file: {e}"
        print(error)
        return error


async def uncompress_file(local_path):

    print(local_path)
    if not os.path.exists(local_path):
        os.makedirs(local_path)

    with zipfile.ZipFile(local_path, 'r') as archivo_zip:
        archivo_zip.extractall("temp")
        (f"Archivo descomprimido en: {local_path}")

    extracted_files = []
    for root,dir,files in os.walk("temp"):
        for file in files:
            extracted_files.append(os.path.join(root, file))
    print("original names: ", extracted_files)
    return extracted_files;
