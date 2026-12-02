
import fitz
import re


def extract_pdf(uploaded_file):

    pdf = fitz.open(
        stream=uploaded_file.read(),
        filetype="pdf"
    )

    chunks = []

    for page_number, page in enumerate(pdf, start=1):

        text = page.get_text("text")

        if not text.strip():
            continue

        text = re.sub(r"\s+", " ", text).strip()

        chunk_size = 500
        overlap = 100

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunk_text = text[start:end]

            if chunk_text.strip():

                chunks.append({
                    "document": uploaded_file.name,
                    "page": page_number,
                    "text": chunk_text
                })

            start += chunk_size - overlap

    pdf.close()

    return chunks
