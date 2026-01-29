import os
import sys
from pypdf import PdfReader, PdfWriter

# --- CONFIGURATION ---
INPUT_FOLDER = r"c:\Users\mishr\Desktop\python_project\code\input_pdfs"
OUTPUT_FOLDER = r"c:\Users\mishr\Desktop\python_project\code\output_booklets"
# ---------------------

def rearrange_for_booklet(input_pdf_path, output_pdf_path):
    try:
        reader = PdfReader(input_pdf_path)
        writer = PdfWriter()
        
        num_pages = len(reader.pages)
        # Total pages must be a multiple of 4
        total_pages = ((num_pages + 3) // 4) * 4
        num_blank_pages = total_pages - num_pages
        
        # Prepare page list (None represents a blank page)
        pages = list(reader.pages)
        for _ in range(num_blank_pages):
            pages.append(None)
            
        num_sheets = total_pages // 4
        rearranged_indices = []
        
        for i in range(num_sheets):
            # Sheet i (0-indexed)
            first = 2 * i
            second = 2 * i + 1
            last = total_pages - 1 - 2 * i
            last_minus_1 = total_pages - 2 - 2 * i
            
            # Order: Front-Left, Front-Right, Back-Left, Back-Right
            rearranged_indices.extend([last, first, second, last_minus_1])
            
        # Add pages to writer
        for idx in rearranged_indices:
            page = pages[idx]
            if page is None:
                writer.add_blank_page(width=reader.pages[0].mediabox.width, height=reader.pages[0].mediabox.height)
            else:
                writer.add_page(page)
                
        with open(output_pdf_path, "wb") as f:
            writer.write(f)
            
        print(f"Processed: {os.path.basename(input_pdf_path)} -> {os.path.basename(output_pdf_path)}")
        
    except Exception as e:
        print(f"Error processing {input_pdf_path}: {e}")

def main():
    if not os.path.exists(INPUT_FOLDER):
        print(f"Error: INPUT_FOLDER '{INPUT_FOLDER}' does not exist.")
        return

    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)
        print(f"Created OUTPUT_FOLDER: {OUTPUT_FOLDER}")

    pdf_files = [f for f in os.listdir(INPUT_FOLDER) if f.lower().endswith(".pdf")]

    if not pdf_files:
        print(f"No PDF files found in {INPUT_FOLDER}")
        return

    print(f"Found {len(pdf_files)} PDF(s) in {INPUT_FOLDER}")

    for filename in pdf_files:
        input_path = os.path.join(INPUT_FOLDER, filename)
        output_filename = os.path.splitext(filename)[0] + "_booklet.pdf"
        output_path = os.path.join(OUTPUT_FOLDER, output_filename)
        rearrange_for_booklet(input_path, output_path)

    print("\nBatch processing complete.")

if __name__ == "__main__":
    main()
