"""Load and organize photos based on their EXIF metadata."""
import os
from datetime import datetime
from PIL import Image, ExifTags

def rename_all_photos_in_directory(source_dir, dest_name_root="photo"):
    """Rename all photos in the given directory to a standard name root and increment."""

    # create a sub directory with teh root name if it doesn't exist
    dest_dir = os.path.join(source_dir, dest_name_root)
    os.makedirs(dest_dir, exist_ok=True)

    for idx, filename in enumerate(sorted(os.listdir(source_dir))):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            filepath = os.path.join(source_dir, filename)
            new_filename = f"{dest_name_root}_{idx:04d}{os.path.splitext(filename)[1]}"
            new_filepath = os.path.join(dest_dir, new_filename)
            os.rename(filepath, new_filepath)
            print(f"Renamed {filename} to {new_filename}")

def flatten_photos_in_source_dir(source_dir):
    """Bring all photos in the tree to teh source level"""
    for root, dirs, files in os.walk(source_dir):
        for filename in files:
            if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                filepath = os.path.join(root, filename)
                # If the file name already existe the os.rename will fail, so we can add a suffix to the file name to make it unique
                new_filepath = os.path.join(source_dir, filename)
                counter = 1
                while os.path.exists(new_filepath):
                    name, ext = os.path.splitext(filename)
                    new_filename = f"{name}_{counter}{ext}"
                    new_filepath = os.path.join(source_dir, new_filename)
                    counter += 1
                os.rename(filepath, new_filepath)
                print(f"Moved {filepath} to {new_filepath}")

def photo_organize_by_exif_date(source_dir, name_root=None):
    """Organize photos into folders based on their EXIF date."""
    files_to_move = []
    for filename in sorted(os.listdir(source_dir)):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            filepath = os.path.join(source_dir, filename)
            try:
                image = Image.open(filepath)
                exif_data = image.getexif()
                date_time = None
                if exif_data is not None:
                    for tag, value in exif_data.items():
                        tag_name = ExifTags.TAGS.get(tag, tag)
                        # print(f"{tag_name}: {value}")
                        if tag_name == 'DateTimeOriginal':
                            date_time = value
                            break
                        if tag_name == 'DateTime':
                            date_time = value
                else:
                    print(f"No EXIF data found for {filename}")

                if date_time is None:
                    print(f"No DateTimeOriginal or DateTime found for {filename} using created time instead")
                    date_time = datetime.fromtimestamp(os.path.getctime(filepath))
                    
            except Exception as e:
                print(f"Error processing {filename}: {e}")

            if date_time:
                try:
                    date_time = datetime.strptime(date_time, '%Y:%m:%d %H:%M:%S')
                    date = date_time.strftime('%Y-%m-%d')
                    date_and_time = date_time.strftime('%Y-%m-%d %H%M%S')
                    target_dir = os.path.join(source_dir, date)
                    os.makedirs(target_dir, exist_ok=True)
                    if name_root:
                        new_filename = f"{date_and_time} {name_root}{os.path.splitext(filename)[1]}"
                    else:
                        new_filename = f"{date_and_time} {filename}"

                    target_path = os.path.join(target_dir, new_filename)
                    files_to_move.append((filepath, target_path))

                except ValueError as ve:
                    print(f"Date format error for {filename}: {ve}")

    # Check for duplicate target paths and adjust filenames if necessary
    seen_paths = set()
    for i, (old_path, new_path) in enumerate(files_to_move):
        if new_path in seen_paths:
            name, ext = os.path.splitext(new_path)
            counter = 1
            while new_path in seen_paths:
                new_path = f"{name}_{counter:02d}{ext}"
                counter += 1
            files_to_move[i] = (old_path, new_path)
        seen_paths.add(new_path)

    # Move all files at once
    for old_path, new_path in files_to_move:
        os.rename(old_path, new_path)
        print(f"Moved {old_path} to {new_path}")

if __name__ == '__main__':
    ORGANIZE_BY = "exif_date"
    SOURCE_DIR = "/mnt/chromeos/PlayFiles/Pictures/temp"
    NAME = None # "Jemima and Martin guests" # Optional: Provide a name root for renaming files

    if ORGANIZE_BY == "exif_date":
        photo_organize_by_exif_date(SOURCE_DIR, NAME)
    elif ORGANIZE_BY == "flatten":
        flatten_photos_in_source_dir(SOURCE_DIR)
    elif ORGANIZE_BY == "rename":
        rename_all_photos_in_directory(SOURCE_DIR, NAME)
    elif ORGANIZE_BY == "flatten and rename":
        flatten_photos_in_source_dir(SOURCE_DIR)
        rename_all_photos_in_directory(SOURCE_DIR, NAME)
