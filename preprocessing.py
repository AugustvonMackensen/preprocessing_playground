import requests
from langchain_upstage import UpstageDocumentParseLoader
from dotenv import load_dotenv
import os
import re

def ocr(api_key, file_path):
    loader = UpstageDocumentParseLoader(file_path, ocr="force", api_key=api_key)
    pages = loader.load()  # or loader.lazy_load()
    for page in pages:
        processed_page = re.sub(r'<[^>]+>', '', page.page_content)
        print(processed_page)

if __name__ == '__main__':
    load_dotenv()
    key = os.getenv('api_key')
    ocr(key, 'C:/workspace/preprocessing/test/Welcome to Hwp.hwpx')
    