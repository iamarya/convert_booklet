from pypdf import PdfWriter
import os

def create_test_pdf(path, num_pages):
    writer = PdfWriter()
    for i in range(1, num_pages + 1):
        writer.add_blank_page(width=200, height=200)
    with open(path, "wb") as f:
        writer.write(f)

input_dir = "input_pdfs"
if not os.path.exists(input_dir):
    os.makedirs(input_dir)

create_test_pdf(os.path.join(input_dir, "test1.pdf"), 4)
create_test_pdf(os.path.join(input_dir, "test2.pdf"), 3)
create_test_pdf(os.path.join(input_dir, "test3.pdf"), 8)

print("Test PDFs created in input_pdfs/")
