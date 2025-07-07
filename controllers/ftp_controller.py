import paramiko
from utils.config import ftp_ip, ftp_password, ftp_port, ftp_user
from services.ftp.sftp_connection_manager_service import connect_sftp, close_connection
from services.ftp.file_manager import download_zip_file, uncompress_file
from fastapi import Request
import asyncio
# Connection credentials

async def ftp_download(request: Request):
    data = await request.json()
    local_path = data["local_path"]
    url = data["url"]
    loop = asyncio.get_event_loop()
    sftp, ssh = connect_sftp(url)

    local_path = await loop.run_in_executor(None, download_zip_file,url, sftp)
    await close_connection(sftp, ssh)

    extracted_files =  await uncompress_file(local_path)
    return extracted_files


