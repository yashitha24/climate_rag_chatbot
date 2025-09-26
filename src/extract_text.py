import fitz  # PyMuPDF
import os

# Set up paths
data_folder = "../data"
output_folder = "../extracted_texts"
os.makedirs(output_folder, exist_ok=True)

# Process each PDF file in the data folder
for filename in os.listdir(data_folder):
    if filename.endswith(".pdf"):
        pdf_path = os.path.join(data_folder, filename)
        doc = fitz.open(pdf_path)

        text = ""
        for page in doc:
            text += page.get_text()

        # Save the extracted text
        base_name = os.path.splitext(filename)[0]
        output_path = os.path.join(output_folder, base_name + ".txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)

        print(f"✅ Extracted: {output_path}")
