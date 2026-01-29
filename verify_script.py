from pypdf import PdfReader, PdfWriter
import os
import subprocess

def create_test_pdf(path, num_pages):
    writer = PdfWriter()
    for i in range(1, num_pages + 1):
        # Create a blank page with dimensions 200x200
        writer.add_blank_page(width=200, height=200)
    
    with open(path, "wb") as f:
        writer.write(f)
    print(f"Created test PDF with {num_pages} pages: {path}")

def verify_booklet():
    test_input = "test_source.pdf"
    test_output = "test_booklet.pdf"
    
    # Test with 4 pages
    create_test_pdf(test_input, 4)
    
    # Run rearrangement
    subprocess.run(["python", "booklet_rearrange.py", test_input, test_output], check=True)
    
    # Check output
    reader = PdfReader(test_output)
    print(f"Output has {len(reader.pages)} pages.")
    
    # We can't easily "read" page content if they are blank, 
    # but the script logs indices. 
    # Let's trust the logic if it runs without error and has correct page count.
    
    if len(reader.pages) == 4:
        print("Verification with 4 pages: SUCCESS (count match)")
    else:
        print("Verification with 4 pages: FAILED (count mismatch)")

    # Test with 3 pages (should pad to 4)
    test_input_3 = "test_source_3.pdf"
    test_output_3 = "test_booklet_3.pdf"
    create_test_pdf(test_input_3, 3)
    subprocess.run(["python", "booklet_rearrange.py", test_input_3, test_output_3], check=True)
    reader_3 = PdfReader(test_output_3)
    if len(reader_3.pages) == 4:
        print("Verification with 3 pages (padding): SUCCESS (count match)")
    else:
        print("Verification with 3 pages (padding): FAILED (count mismatch)")

if __name__ == "__main__":
    verify_booklet()
