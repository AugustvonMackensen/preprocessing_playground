import requests
from langchain_upstage import UpstageDocumentParseLoader
from dotenv import load_dotenv
import os

def ocr(api_key, file_path):
    loader = UpstageDocumentParseLoader(file_path, ocr="force", api_key=api_key)
    pages = loader.load()  # or loader.lazy_load()
    for page in pages:
        print(page)

if __name__ == '__main__':
    load_dotenv()
    key = os.getenv('api_key')
    ocr(key, 'test/NCS 직무기술서_①일반정규직.hwp')
    