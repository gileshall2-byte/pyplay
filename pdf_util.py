"""Some PDF utility functions"""
import os
from os import path
from datetime import datetime
import re
import pathlib
from PyPDF2 import PdfWriter, PdfReader
import img2pdf
from PIL import Image

def to_iso_8601(date_str: str, century: str = '20') -> str:
    """ Parse 'dd-MMM-yy' (e.g., "18-Nov-26") into a datetime object """
    # split the date string into day, month, and year components using any one of teh seperators: '-', '_', or ' '
    day, mnth, year = re.split(r'[-_ ]', date_str.strip())

    # if the year is two digits, convert it to four digits using teh century parameter (default is '20' for 21st century)
    if len(year) == 2:
        year = century + year

    # if the day is one character long, add a leading zero
    if len(day) == 1:
        day = '0' + day

    # if the month name is full then it abbreviate it to three letters (e.g., "November" to "Nov")
    if len(mnth) > 3:
        mnth = mnth[:3]
    mnth = mnth.capitalize()  # Ensure the first letter is capitalized for strptime to work correctly

    dt = datetime.strptime(f"{day}-{mnth}-{year}", "%d-%b-%Y")
    # Format as ISO 8601 date ('YYYY-MM-DD')
    return dt.strftime("%Y-%m-%d")

def split_pdf(input_pdf_path, output_folder, pages_per_file=1):
    """ A function to take each page of a pdf and write it as a new pdf file"""
    reader = PdfReader(input_pdf_path)
    writer = PdfWriter()
    file_indx = 0
    for page in reader.pages:
        writer.add_page(page)

        if len(writer.pages) >= pages_per_file:
            output_pdf_path = os.path.join(output_folder, f"result_{file_indx}.pdf")
            with open(output_pdf_path, "wb") as output_pdf_file:
                writer.write(output_pdf_file)
            writer = PdfWriter()  # Reset the writer for the next file
            file_indx += 1

def merge_pdfs(pdf_path:str, match_str:str=None, output_path:str=None):
    """ A function to merge two pdf files. """
    merged_pdf = PdfWriter()

    for root, dirs, files in os.walk(pdf_path):
        # remove hidden directories
        dirs[:] = [d for d in dirs if not d.startswith('.')]

        # Sort files alphabetically
        files = sorted(files)

        # get all of the pages from the files and add them to the merged pdf
        for f in files:
            if f.endswith('.pdf') and (match_str is None or re.search(match_str, f)):
                pdf_to_merge = PdfReader(os.path.join(root, f))
                for page in pdf_to_merge.pages:
                    merged_pdf.add_page(page)

    with open(output_path, "wb") as output_file:
        merged_pdf.write(output_file)

def create_pdf_from_image_list(image_paths, output_path):
    """ Create a pdf from a list of image paths. """
    pdf_writer = PdfWriter()

    for image_path in image_paths:
        image = Image.open(image_path)
        pdf = img2pdf.convert(image.filename)
        with open("/tmp/temp.pdf", "wb") as temp_pdf_file:
            temp_pdf_file.write(pdf)

        pdf = PdfReader("/tmp/temp.pdf")
        pdf_writer.add_page(pdf.pages[0])

        pathlib.Path("/tmp/temp.pdf").unlink(missing_ok=True)

    with open(output_path, "wb") as output_file:
        pdf_writer.write(output_file)

def pdf_from_front_back_pairs(root_dir, result_dir=None):
    """Create pdfs from front-back image pairs in the given directory."""
    if result_dir is None:
        result_dir = root_dir

    images = {}
    for root, dirs, file in os.walk(root_dir):
        # Ignore hidden directories
        dirs[:] = [d for d in dirs if not d.startswith('.')]

        for f in file:
            if f.endswith('back.jpg'):
                key = f[:-8].strip()  # Remove 'back.jpg'
                if key not in images:
                    images[key] = {}
                images[key]['back'] = os.path.join(root, f)
            elif f.endswith('front.jpg'):
                key = f[:-9].strip()  # Remove 'front.jpg'
                if key not in images:
                    images[key] = {}
                images[key]['front'] = os.path.join(root, f)

    for key, img_pair in images.items():
        if 'front' in img_pair and 'back' in img_pair:
            result_pdf_file = path.join(result_dir, f'{key}.pdf')
            create_pdf_from_image_list([img_pair['front'], img_pair['back']], result_pdf_file)

def pdf_from_images_in_downloads(image_regex, result_pdf_file=None):
    """Create a pdf from images in the Downloads folder."""
    root_dir = '/mnt/chromeos/MyFiles/Downloads'
    images = []

    for root, dirs, file in os.walk(root_dir):
        # Ignore hidden directories
        dirs[:] = [d for d in dirs if not d.startswith('.')]

        for f in file:
            if f.lower().endswith(('.jpg', 'jpeg', '.png')):
                if image_regex is not None and not re.search(image_regex, f):
                    continue

                if result_pdf_file is None:
                    result_pdf_file = f.split('.')[0]

                images.append(os.path.join(root, f))

    if result_pdf_file is not None and len(images) > 0:
        create_pdf_from_image_list(sorted(images), path.join(root_dir, result_pdf_file + '.pdf'))

if __name__ == '__main__':
    # test iso 8601 conversion
    test_dates_str = [
            "18-Nov-26",
            "18_Nov_26",
            "18 Nov 26",
            "18 November 26",
            "18 NOVEMBER 26",
            "18 nov 26",
            "18 november 26",
            "18 november 2026",
        ]
    for test_date_str in test_dates_str:
        iso_date = to_iso_8601(test_date_str)
        print(f"Original date: {test_date_str} -> ISO 8601 date: {iso_date}")
        assert iso_date == "2026-11-18", f"Expected '2026-11-18', but got '{iso_date}'"

    test_dates_str = [
            "1-Nov-26",
            "1 november 2026",
            ]
    for test_date_str in test_dates_str:
        iso_date = to_iso_8601(test_date_str)
        print(f"Original date: {test_date_str} -> ISO 8601 date: {iso_date}")
        assert iso_date == "2026-11-01", f"Expected '2026-11-01', but got '{iso_date}'"