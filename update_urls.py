import os
import re
from pathlib import Path

# Directory containing templates
TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), 'website', 'templates', 'website')

# Files to update
files_to_update = [
    'home.html',
    'blogs.html',
    'service_detail.html',
    'about.html'
]

# Pattern to find 'core:' in url tags
pattern = re.compile(r"{%\s*url\s*'core:([^']+)'")

for filename in files_to_update:
    filepath = os.path.join(TEMPLATES_DIR, filename)
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Replace 'core:' with 'website:' in url tags
        updated_content = pattern.sub(lambda m: f"{{% url 'website:{m.group(1)}'%}}", content)
        
        # Write the updated content back to the file
        with open(filepath, 'w', encoding='utf-8') as file:
            file.write(updated_content)
        
        print(f"Updated {filename}")
    else:
        print(f"File not found: {filename}")

print("URL namespace update complete!")
