import PyPDF2


# ---------------- PDF TEXT EXTRACTION ----------------
def extract_text_from_pdf(pdf_path):
    """
    Extracts text from a PDF file and returns it as a string.
    """

    text = ""

    try:
        with open(pdf_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)

            for page in reader.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text

    except FileNotFoundError:
        print("❌ Error: PDF file not found at path:", pdf_path)
        return None

    return text