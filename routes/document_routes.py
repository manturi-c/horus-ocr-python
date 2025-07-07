from controllers.documents_controller import rename_document_based_on_content, list_file_on_folder
from fastapi import APIRouter, Request
# from controllers.ftp_controller import ftp_download 

router = APIRouter()

@router.post('/documents' )
async def remane(request: Request):
    # files =  await ftp_download(request)
    
    data = await request.json()
    files = list_file_on_folder(data['url'])
    renamed = []
    for pdf_path in files:
        name =  await rename_document_based_on_content(request, pdf_path, data)
        print(name)
        renamed.append(name)
    return renamed

# @router.post('/ftp')
# async def download_uncompress_show_files(request: Request):
