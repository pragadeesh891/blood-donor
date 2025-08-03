import fitz  # PyMuPDF
from docx import Document

def extract_text_from_pdf(uploaded_file):
    """
    Extract text from uploaded PDF using PyMuPDF
    :param uploaded_file: Streamlit's uploaded file object
    :return: Extracted text as string
    """
    text = ""
    try:
        with fitz.open(stream=uploaded_file.read(), filetype="pdf") as doc:
            for page in doc:
                text += page.get_text()
    except Exception as e:
        text = f"Error reading PDF: {e}"
    return text

def extract_text_from_docx(uploaded_file):
    """
    Extract text from uploaded DOCX using python-docx
    :param uploaded_file: Streamlit's uploaded file object
    :return: Extracted text as string
    """
    try:
        document = Document(uploaded_file)
        return "\n".join([para.text for para in document.paragraphs])
    except Exception as e:
        return f"Error reading DOCX: {e}"
