import asyncio
import edge_tts
from pathlib import Path

def main(pdf_name):
    pdf_name = pdf_name.strip()
    # Remove .pdf extension if accidentally included
    if pdf_name.lower().endswith('.pdf'):
        pdf_name = pdf_name[:-4]

    path = Path.cwd() / "output_folder" / "outputtxts" / f"output{pdf_name}.txt"
    output_path = Path.cwd() / "output_folder" / "outputaudios" / f"output{pdf_name}.mp3"

    if not path.exists():
        raise FileNotFoundError(
            f"Text file not found: {path}. Run textConverter first or verify the PDF name."
        )

    # Read the text with proper encoding
    text = path.read_text(encoding='utf-8')
    engine = edge_tts.Communicate(text=text)
    # Save to MP3 file
    output_path.parent.mkdir(parents=True, exist_ok=True)
    asyncio.run(engine.save(str(output_path)))
    print(f"Audio saved to {output_path}")

if __name__ == "__main__":
    pdf_name = input("Enter the name of the PDF file (without extension): ")
    main(pdf_name)
