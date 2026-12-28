"""Compare source and destination directories to see if any files from the source are missing
in the destination or have different sizes. This is useful when data has been moved from one
location to another and you want to verify that the move was successful and that all files
are intact."""

import os
import time
import logging
from datetime import timedelta
from logging import info

logging.basicConfig(level=logging.INFO, format='%(asctime)s:%(levelname)s: %(message)s')

# ARCHER = "/mnt/chromeos/SMB/de7a3c79d08ee38852715a865931fa7e386cc42decec7141f11a9dd697e34731"
ARCHIVE = "/mnt/chromeos/SMB/32067d74de876b7e669f7f06f3cf9b6f20b0e86a0095af62425d01b8f3d497cd"
OLD_PHOTOS = "/mnt/chromeos/SMB/4b2ce5d8f98cc5cf5d20c3de06d0296a335471c50a125c9a832cc8989faa6b10"
SHARED_DOCS = "/mnt/chromeos/SMB/e8ce04b5a71becc76ac72f71521fdec0b339f728a551ff5c12f4fa3c83c2e1b0"
GENEALOGY = "/mnt/chromeos/SMB/c5ca44e8bd26321b18d3623dc5ddbd614019a1f6ffd8310e1eed939bed5ff79c"
START = time.perf_counter()

def elapsed_time() -> str:
    """Return the elapsed time since the start of the script in a human-readable format."""
    elapsed = time.perf_counter() - START
    return str(timedelta(seconds=elapsed))[:-3] # return HH:MM:SS.sss

def compare_directories(source_dir, dest_dir):
    """Find files in source_dir that are not in dest_dir or have different sizes."""
    source_files = set()
    dest_files = set()

    local_start = time.perf_counter()
    for root, __dirs, files in os.walk(source_dir):
        for filename in files:
            relpath = os.path.relpath(root, source_dir)
            filepath = os.path.join(relpath, filename)
            source_files.add(filepath)

            # show an uptade if more than 10 seconds has elapsed since the last update
            if time.perf_counter() - local_start > 10:
                info("analyzing source folder '%s' found %d files.", relpath, len(source_files))
                local_start = time.perf_counter()  # reset the timer

    info("analyzed source folder found %d files.", len(source_files))

    local_start = time.perf_counter()
    for root, __dirs, files in os.walk(dest_dir):
        for filename in files:
            relpath = os.path.relpath(root, dest_dir)
            filepath = os.path.join(relpath, filename)
            dest_files.add(filepath)

            # show an uptade if more than 10 seconds has elapsed since the last update
            if time.perf_counter() - local_start > 10:
                info("analyzing destination folder '%s' found %d files.",
                             relpath, len(dest_files))
                local_start = time.perf_counter()  # reset the timer

    info("analyzed destination folder found %d files.", len(dest_files))

    missing_in_dest = source_files - dest_files
    different_sizes = set()

    local_start = time.perf_counter()
    for i, filepath in enumerate(source_files):
        if filepath in dest_files:
            src_size = os.path.getsize(os.path.join(source_dir, filepath))
            dest_size = os.path.getsize(os.path.join(dest_dir, filepath))
            if src_size != dest_size:
                different_sizes.add((filepath, src_size, dest_size))

        # show an uptade if more than 10 seconds has elapsed since the last update
        if time.perf_counter() - local_start > 10:
            info("analyzing file size differences %d/%d found %d differences.",
                         i, len(source_files), len(different_sizes))
            local_start = time.perf_counter()  # reset the timer

    info("analyzed file size differences found %d", len(different_sizes))

    return missing_in_dest, different_sizes

if __name__ == "__main__":
    FOLDER = "Ashcroft"  # Change this to the folder you want to compare
    DST_FOLDER = FOLDER
    SOURCE = os.path.join(ARCHIVE, "_backup_pre_2025-07-24/oldPhotos", FOLDER)
    DESTINATION = os.path.join(OLD_PHOTOS, DST_FOLDER)

    info("Comparing source and destination for folder: %s", FOLDER)
    missing_files, size_mismatches = compare_directories(SOURCE, DESTINATION)

    print(f"\nFiles missing in destination: {len(missing_files)}")
    for file in sorted(missing_files):
        print(file)

    print(f'\nFiles with different sizes: {len(size_mismatches)}')
    for file, src_sz, dest_sz in sorted(size_mismatches):
        print(f"{file}: Source size = {src_sz}, Destination size = {dest_sz}")

    print("\a")  # Beep to indicate completion
