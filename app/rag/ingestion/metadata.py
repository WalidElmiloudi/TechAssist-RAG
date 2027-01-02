from dataclasses import dataclass , field
from datetime import datetime,timezone
from pathlib import Path
from uuid import uuid4
from typing import Optional

@dataclass
class DocumentMetadata:
    source : str
    filename : str
    file_type : str
    ingested_at : str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )

    @classmethod
    def from_file(cls,file_path:str):
        path = Path(file_path)

        return cls(
            source = str(path.resolve()),
            filename = path.name,
            file_type = path.suffix.lower()
        )

    def to_dict(self):
        return {
            "source":self.source,
            "filename":self.filename,
            "file_type":self.file_type,
            "ingested_at":self.ingested_at
        }

@dataclass
class ChunkMetadata:
    document : DocumentMetadata
    page_number : Optional[int] = None
    chunk_id: str = field(
        default_factory=lambda: str(uuid4())
    )
    chunk_index : Optional[int] = None

    def to_dict(self):
        return {
            **self.document.to_dict(),
            "page_number": self.page_number,
            "chunk_id": self.chunk_id,
            "chunk_index": self.chunk_index
        }