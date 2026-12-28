"""Some code for editing pdf files."""
from os import path, walk, rename
import re
from datetime import datetime

from pdf_util import pdf_from_images_in_downloads, pdf_from_front_back_pairs, merge_pdfs, split_pdf, to_iso_8601

if __name__ == '__main__':
    # SOURCE="/mnt/chromeos/SMB/c5ca44e8bd26321b18d3623dc5ddbd614019a1f6ffd8310e1eed939bed5ff79c"
    # SOURCE="/mnt/chromeos/PlayFiles/Documents/ScanSnap Home"
    SOURCE="/mnt/chromeos/MyFiles/Downloads"
    DEST="/mnt/chromeos/MyFiles/Downloads"
    TODAY_STR = datetime.now().strftime("%Y-%m-%d")

    TASK = "merge_pdfs"  # options: split_pdf, images_to_pdf, front_back, merge_pdfs, rename_files
    NAME_STRING = "Barclays current account statement"

    if TASK == 'split_pdf':
        split_pdf(
            input_pdf_path=path.join(SOURCE, 'The Rik Mayall Comedy Festival 2026 00.pdf'),
            output_folder=DEST,
            pages_per_file=2)
    elif TASK == "images_to_pdf":
        pdf_from_images_in_downloads(image_regex=r'.*', result_pdf_file='xxx')
    elif TASK == "front_back":
        pdf_from_front_back_pairs(SOURCE, DEST)
    elif TASK == "merge_pdfs":
        merge_pdfs(SOURCE, ".*", path.join(DEST, "merged.pdf"))
    elif TASK == "rename_files":
        for root, dirs, files in walk(SOURCE):
            for f in files:
                if f.endswith('.pdf'):
                    # find date in filename and rename file with date in ISO 8601 format followed by NAME_STRING
                    date_match = re.search(r'(\d{1,2})[-_ ]?(\w{3,9})[-_ ]?(\d{2,4})', f)
                    if date_match:
                        new_filename = to_iso_8601(date_match[0]) + f" {NAME_STRING}.pdf"
                        old_file_path = path.join(root, f)
                        new_file_path = path.join(root, new_filename)
                        rename(old_file_path, new_file_path)
