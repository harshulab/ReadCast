from docling.document_converter import DocumentConverter

if __name__ == "__main__":
    converter = DocumentConverter()
    result = converter.convert("sample-invoice.pdf")
    print(result.document.export_to_markdown())