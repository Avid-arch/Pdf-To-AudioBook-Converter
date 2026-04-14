# Pdf-To-AudioBook-Converter

A simple Python tool that converts PDF books into audio using text extraction and text-to-speech.

## What it does

- Extracts text from a PDF file in `sample_pdfs/`
- Saves extracted text to `output_folder/outputtxts/output<name>.txt`
- Converts that text into speech using `edge-tts`
- Saves audio to `output_folder/outputaudios/output<name>.mp3`

## Requirements

- Python 3.11 or newer
- Windows is recommended for `edge-tts`
- Microsoft Edge browser installed
- A PDF file placed in `sample_pdfs/`

## Setup

1. Activate the existing virtual environment:

   ```powershell
   .\pymupdf-venv\Scripts\Activate.ps1
   ```

2. Install the Python dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

## Usage

Run the main launcher and follow the prompt:

```powershell
python main.py
```

Enter the PDF file name without the `.pdf` extension.

### Alternative commands

Extract text only:

```powershell
python textConverter.py
```

Generate audio only (after text extraction):

```powershell
python audioConverter.py
```

## Output

- Text output: `output_folder/outputtxts/output<name>.txt`
- Audio output: `output_folder/outputaudios/output<name>.mp3`

## Notes

- If `audioConverter.py` is run directly, the text file must already exist.
- Keep PDFs in `sample_pdfs/` to match the current project behavior.
- Use the same file name when running the exporter modules.

## Recommended GitHub additions

- `.gitignore` to keep generated output and virtual environment files out of source control
- `requirements.txt` to document dependencies

