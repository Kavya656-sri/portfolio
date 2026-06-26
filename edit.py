import re

path = r'c:\Users\KAVYA SRI K\OneDrive\Desktop\kavya\index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Add Outfit font to head
if 'Outfit' not in content:
    content = content.replace('</head>', '<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400..900&display=swap" rel="stylesheet">\n</head>')

# Update the 'Skills' header for margin and font
content = content.replace(
    '<div class="mb-16 text-center">\n<h3 class="text-primary uppercase tracking-[0.2em] mb-3 text-3xl font-extrabold">Skills</h3>',
    '<div class="mb-16 mt-16 text-center">\n<h3 class="text-primary uppercase tracking-[0.2em] mb-3 text-4xl font-extrabold" style="font-family: \'Outfit\', sans-serif;">Skills</h3>'
)

# Remove SVG icons inside the skill cards
# We can identify them by: <svg class="w-5 h-5 mb-2" ... </svg>
content = re.sub(r'<svg class="w-5 h-5 mb-2"[^>]*>.*?</svg>\n', '', content, flags=re.DOTALL)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
