
import pdfplumber
from pdf2image import convert_from_path
import pytesseract

def extract_text_from_pdf(pdf_path):
    text = ""
    # Try text-based extraction
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    # If text is empty, use OCR
    if text.strip() == "":
        print("**************** we are going to OCR *****************\n\n\n\n")
        images = convert_from_path(pdf_path)
        for img in images:
            text += pytesseract.image_to_string(img) + "\n"
    return text

# x = extract_text_from_pdf(r"E:\narith_Assignment\input\doc_01.pdf")
# print(x)