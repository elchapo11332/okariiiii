import zipfile
import os

zip_path = '/vercel/share/v0-project/newqrkarics-lokslike.zip'
extract_path = '/vercel/share/v0-project/'

if os.path.exists(zip_path):
    print('Extracting ZIP file...')
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        # List contents first
        print('ZIP contents:')
        for name in zip_ref.namelist():
            print(f'  - {name}')
        # Extract
        zip_ref.extractall(extract_path)
    print('Extraction complete!')
else:
    print('ZIP file not found')
