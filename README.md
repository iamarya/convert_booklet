# PDF Booklet Rearranger

A Python tool to rearrange PDF pages for booklet printing. This script automates the imposition process so that when you print 2-up double-sided and stitch the pages in the middle, they appear in the correct sequential order.

## Features

- **Batch Processing**: Automatically processes all PDF files in a specified input folder.
- **Smart Padding**: Automatically adds blank pages if the total page count is not a multiple of 4 (required for booklet printing).
- **Booklet Imposition**: Rearranges pages into the correct sequence for center-stitched booklet printing.
- **Configurable**: Easy-to-change folder paths.

## Requirements

- Python 3.x
- [pypdf](https://pypi.org/project/pypdf/) library

## Installation

```bash
pip install pypdf
```

## Usage

1.  Open `booklet_rearrange.py`.
2.  Update the `INPUT_FOLDER` and `OUTPUT_FOLDER` variables with your desired paths:
    ```python
    INPUT_FOLDER = r"C:\path\to\your\input"
    OUTPUT_FOLDER = r"C:\path\to\your\output"
    ```
3.  Place your PDF files in the input folder.
4.  Run the script:
    ```bash
    python booklet_rearrange.py
    ```

## Printing Instructions

After generating your booklet PDFs:
1.  Open the resulting PDF in your viewer.
2.  Go to **Print Settings**.
3.  Select **2 Pages per Sheet**.
4.  Select **Print on Both Sides** (Double-sided).
5.  Set binding/flip to **Short Edge** (this ensures the back pages aren't upside down).
6.  Once printed, stack the sheets and fold them across the middle.

## Contributing

Feel free to open issues or submit pull requests if you have suggestions for improvements!
