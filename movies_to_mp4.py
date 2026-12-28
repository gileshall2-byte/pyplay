import os

ROOT = '/mnt/chromeos/SMB'
CONVERT_FILETYPE = '.avi'

def find_source():
    """find the source folder"""
    for r in os.listdir(ROOT):
        for d in os.listdir(os.path.join(ROOT, r)):
            if d.startswith('Dr Who'):
                return os.path.join(ROOT, r)

def find_destination():
    """find the destination folder"""
    for r in os.listdir(ROOT):
        for d in os.listdir(os.path.join(ROOT, r)):
            if d.startswith('temp mp4'):
                return os.path.join(ROOT, r, d)

def convert(source, dest, count=1) -> str:
    """convert all CONVERT_FILETYPE files in source to .mp4 files in dest"""
    completed_files = []
    for root, _dirs, files in os.walk(source):
        for f in files:
            if f.endswith(CONVERT_FILETYPE):
                source_file = os.path.join(root, f)
                dest_file = os.path.join(dest, f.replace(CONVERT_FILETYPE, '.mp4'))
                if not os.path.exists(source_file.replace(CONVERT_FILETYPE, '.mp4')):
                    try:
                        print(f'Converting {source_file} to {dest_file}')
                        os.system(f'ffmpeg -i "{source_file}" "{dest_file}"')
                        completed_files.append(f)
                        count -= 1
                        if count == 0:
                            return sorted(completed_files)
                    except Exception as e:
                        print(f'Error converting {source_file}: {e}')
                        os.remove(dest_file)

    return sorted(completed_files)

if __name__ == '__main__':
    src = find_source()
    dst = find_destination()
    print('Completed files:\n{}'.format('\n'.join(convert(src, dst, count=10))))

