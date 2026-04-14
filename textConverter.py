import pymupdf as fitz
from pathlib import Path


def extract_text_from_pdf(pdf_path, output_path):
    doc = fitz.open(pdf_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    out = open(output_path, "wb")
    text = ""
    for page in doc:
        page_text = page.get_text("text")
        page_text = str(page_text)  # Ensure it's a string
        text += page_text
        if isinstance(page_text, str):
            out.write(page_text.encode())
        out.write(bytes((12,)))
    out.close()
    return text

def main(pdf_name):
    # This function extracts text from the named PDF and writes it to output_folder/output<name>.txt.
    current_dir = Path.cwd()
    pdf_path = current_dir / "sample_pdfs" / f"{pdf_name}.pdf"
    output_path = current_dir / "output_folder" / "outputtxts" / f"output{pdf_name}.txt"
    extract_text_from_pdf(pdf_path, output_path)
    print(f"Text extracted and saved to {output_path}")

if __name__ == "__main__":
    pdf_name = input("Enter the name of the PDF file (without extension): ")
    main(pdf_name)

