import os
import glob
import re

pattern = re.compile(r'https://cdn\.prod\.website-files\.com/695d0beab730f58126d677ed/696122fb3dbedd55acef8a93_Focused%20Laptop%20User%201(?:-p-\d+)?\.avif')

# Process root HTML files
for file_path in glob.glob('*.html'):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = pattern.sub('assets/images/Focused-Laptop-User-1.jpeg', content)
    
    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {file_path}")

# Process projects HTML files
for file_path in glob.glob('projects/*.html'):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = pattern.sub('../assets/images/Focused-Laptop-User-1.jpeg', content)
    
    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {file_path}")
