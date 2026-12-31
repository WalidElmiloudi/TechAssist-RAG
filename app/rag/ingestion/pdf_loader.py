import pymupdf

def extractor(path):
    doc = pymupdf.open(path)

    pages = {
        "text" : [],
        "tables" : []
    }

    for page in doc:
        pages["text"].append(page.get_text())

        tables = page.find_tables()
        for table in tables:
            df = table.to_pandas()
            pages["tables"].append(df)


    return pages
