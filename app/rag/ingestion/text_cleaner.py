import re
from collections import Counter
import unicodedata
from langchain_core.documents import Document

from app.rag.ingestion.pdf_loader import PDFLoader

from pathlib import Path

from app.core.config import settings

class Cleaner():
    def __init__(self,docs):
        self.docs = docs

    def normalize_text(self,text):
        text = unicodedata.normalize("NFKC",text)

        text = "".join(char for char in text if char in "\n\t" or unicodedata.category(char) != "Cc")

        text = text.replace("\u00ad","")

        text = text.replace("\r\n","\n").replace("\r","\n")

        text = re.sub(r"[ \t]+"," ",text)
        return text.strip()

    def fix_hyphenation(self,text):
        return re.sub(r"(\w+)-\n(\w+)",r"\1\2",text)

    def remove_artifacts(self,text):
        text = re.sub(r"(?m)^\s*(?:Page\s*)?\d+\s*$","",text,flags=re.IGNORECASE)
        text = re.sub(r"\.{3,}"," ",text)
        text = re.sub(r"\n{3,}","\n\n",text)

        return text.strip()

    def join_wrapped_lines(self,text):

        paragraphs = re.split(r"\n\s*\n",text)
        cleaned_paragraphs = []

        for paragraph in paragraphs :
            lines = [
                line.strip() for line in paragraph.split("\n") if line.strip()
            ]

            if not lines :
                continue

            result = []

            for line in lines :
                if result :
                    previous = result[-1]

                    is_list_item = bool(
                        re.match(r"^(\-|\*|•|\d+[.)])\s",line)
                    )

                    is_heading = (
                        len(line) < 100 and line.isupper()
                    )

                    if is_list_item or is_heading:
                        result.append(line)
                        continue

                    result[-1] = previous + " " + line
                else :
                    result.append(line)

            cleaned_paragraphs.append(" ".join(result))

        return "\n\n".join(cleaned_paragraphs)

    def clean_text(self,text):
        text = self.normalize_text(text)
        text = self.fix_hyphenation(text)
        text = self.remove_artifacts(text)
        text = self.join_wrapped_lines(text)

        return text.strip()

    def find_repeated_lines(self,documents,threshold=0.3):
        line_counter = Counter()

        for doc in documents:
            lines = {
                line.strip() for line in doc.page_content.splitlines() if line.strip()
            }

            line_counter.update(lines)

        minimum_pages = max(2,int(len(documents) * threshold))

        return {
            line
            for line , count in line_counter.items()
            if count >= minimum_pages
        }

    def remove_repeated_lines(self,documents,repeated_lines):

        cleaned = []

        for doc in documents:

            lines = doc.page_content.splitlines()

            content = "\n".join(
                line for line in lines if line.strip()
            )

            cleaned.append(
                Document(
                    page_content=content.strip(),
                    metadata=doc.metadata
                )
            )

        return cleaned

    def clean_documents(self):
        cleaned_docs = []
        for doc in self.docs :
            cleaned_content = self.clean_text(doc.page_content)

            if len(cleaned_content) > 20 :
                cleaned_docs.append(Document(
                    page_content = cleaned_content,
                    metadata = doc.metadata
                ))

        repeated_lines = self.find_repeated_lines(cleaned_docs)
        return self.remove_repeated_lines(cleaned_docs,repeated_lines)


# pdf_path = Path(settings.PDF_DIRECTORY) / settings.PDF_FILENAME
#
# loader = PDFLoader(pdf_path)
#
# documents = loader.load()
#
# cleaner = Cleaner(documents)
#
# cleaned_documents = cleaner.clean_documents()
#
# print(cleaned_documents)