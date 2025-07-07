import os
import paramiko
from utils.config import ftp_ip, ftp_password, ftp_port, ftp_user
def connect_sftp(url):
    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        print("Connecting to the server...")
        ssh.connect(hostname=ftp_ip, port=ftp_port, username=ftp_user, password=ftp_password)
        print("Connection established!")
        sftp = ssh.open_sftp()
        print("SFTP session started.")
        return sftp, ssh
    except Exception as e:
        print(f"An error occurred: {e}")
        return "Error On connect_sftp_service"

async def close_connection(sftp, ssh):

        # Close connections
        sftp.close()
        ssh.close()
        print("Connection closed.")
        return 0


