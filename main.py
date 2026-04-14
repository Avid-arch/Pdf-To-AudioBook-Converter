# This is an execution file that combines the text extraction and text-to-audio conversion functionalities.
# It prompts the user for the PDF file name once, then extracts the text and converts it to audio.
# The output files are saved in the output_folder using the base PDF name.
from textConverter import main as text_extraction_main
from audioConverter import main as audio_conversion_main

def main():
    pdf_name = input("Enter the name of the PDF file (without extension): ")
    text_extraction_main(pdf_name)
    audio_conversion_main(pdf_name)

if __name__ == "__main__":
    main()
