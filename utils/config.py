from dotenv import load_dotenv
import os

load_dotenv()

google_api_key = os.getenv('GOOGLE_API_KEY')
project_id = os.getenv('PROJECT_ID')
processor_id = os.getenv('PROCCESOR_ID')
google_endpoint = os.getenv('GOOGLE_ENDPOINT')
location = os.getenv('LOCATION')

ftp_ip = os.getenv("FTP_IP")
ftp_user = os.getenv("FTP_USER")
ftp_password = os.getenv("FTP_PASSWORD")
ftp_port = os.getenv("FTP_PORT")


