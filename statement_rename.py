"""Look for all pdf files in a specified folder with the format "MMM-YYYY Statement.pdf" and rename them to "YYYY-MM Statement.pdf"."""
from os import path, rename, listdir
from datetime import datetime
import re

def rename_statements(folder_path: str, old_name: str, new_name: str):
    # Regular expression to match the old format "MMM YYYY Statement.pdf"
    old_format_regex = re.compile(r'([A-Za-z]{3}) (\d{4}) ' + re.escape(old_name) + r'\.pdf')

    # Iterate through all files in the specified folder
    for filename in listdir(folder_path):
        match = old_format_regex.match(filename)
        if match:
            month_str, year_str = match.groups()
            # Convert month abbreviation to month number
            month_num = datetime.strptime(month_str, '%b').month
            new_filename = f"{year_str}-{month_num:02d} " + new_name + r".pdf"
            old_file_path = path.join(folder_path, filename)
            new_file_path = path.join(folder_path, new_filename)
            rename(old_file_path, new_file_path)
            print(f"Renamed '{filename}' to '{new_filename}'")

if __name__ == '__main__':
    # Specify the folder containing the statement PDFs
    folder_path = "/mnt/chromeos/MyFiles/Downloads"
    rename_statements(folder_path, "Statement", "CC Statement")
