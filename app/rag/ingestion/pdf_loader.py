import pymupdf
from langchain_core.documents import Document

from app.core.config import settings

class PDFLoader():
    def __init__(self,path):
        self.path = path

    def load(self):
        pages = []
        with pymupdf.open(self.path) as doc :
            for page_index , page in enumerate(doc , start=1):
                pages.append(Document(
                    page_content = page.get_text(),
                    metadata = {
                        "source" : settings.PDF_FILENAME,
                        "page_num" : page_index
                    }
                ))

        return pages