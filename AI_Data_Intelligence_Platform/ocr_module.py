import pytesseract
from PIL import Image
import pdfplumber

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

# --------------------------------
# Extract text from image
# --------------------------------

def extract_text_from_image(image):

    text = pytesseract.image_to_string(image)

    return text

# --------------------------------
# Extract text from PDF
# --------------------------------

def extract_text_from_pdf(pdf_file):

    text = ""

    with pdfplumber.open(pdf_file) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:

                text += page_text + "\n"

    return text