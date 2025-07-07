import os 
from google.cloud import documentai
from google.api_core.client_options import ClientOptions
from utils.config import  google_endpoint, location, project_id, processor_id
os.environ['GOOGLE_APPLICATION_CREDENTIALS']='google_ocr.json'



async def get_google_text_from_pdf(path, request):
    try:
        mime_type = "application/pdf"
        client = documentai.DocumentProcessorServiceClient(
                client_options=ClientOptions(api_endpoint=f"{location}-{google_endpoint}")
                )
        name = client.processor_path(project_id,location,processor_id)
        with open(path, "rb")as image:
            image_content = image.read()

        raw_document = documentai.RawDocument(content=image_content,mime_type=mime_type)
        request = documentai.ProcessRequest(name=name, raw_document=raw_document)
        response = client.process_document(request=request)
        document = response.document
        return document.text
    except Exception as e:
        print(e)
        return "error api google"




