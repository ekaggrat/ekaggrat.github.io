import os
from datetime import datetime
from urllib.parse import quote

# --- CONFIGURATION ---
TOOLS_FOLDER = 'tools'
OUTPUT_FILE = os.path.join(TOOLS_FOLDER, 'index.html')

# --- HTML TEMPLATES ---

HTML_HEADER = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Tools — Ekaggrat Singh Kalsi</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@200;400;600&display=swap');
        body {{ font-family: 'Manrope', sans-serif; }}
    </style>
</head>
<body class="bg-white text-black min-h-screen flex flex-col">
    
    <header class="fixed top-0 left-0 w-full bg-white/90 backdrop-blur-sm z-50 py-6 px-8 flex justify-between items-center border-b border-gray-100">
        <a href="../index.html" class="flex items-center gap-4 hover:opacity-80 transition-opacity">
            <img src="../images/logo.png" alt="Logo" class="h-6 w-auto object-contain">
            <div class="text-2xl font-semibold tracking-[0.2em] uppercase">
                Ekaggrat Singh Kalsi
            </div>
        </a>
        <nav class="hidden md:flex space-x-8 text-xs font-medium tracking-widest uppercase text-gray-500 items-center">
            <a href="{insta_link}" target="_blank" class="hover:text-black transition-colors">Instagram</a>
            <a href="{linkedin_link}" target="_blank" class="hover:text-black transition-colors">LinkedIn</a>
            <a href="{hackaday_link}" target="_blank" class="hover:text-black transition-colors">Hackaday</a>
            <a href="../about/about.html" class="hover:text-black transition-colors">About</a>
        </nav>
    </header>

    <div class="max-w-full w-full mx-auto pt-36 pb-20 px-4 md:px-12 flex-1 flex flex-col">
        
        <h1 class="text-center text-3xl md:text-4xl font-semibold tracking-[0.25em] uppercase mb-14">
            Tools
        </h1>
        
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 max-w-6xl w-full mx-auto">
"""

HTML_FOOTER = """
        </div>

        <footer class="mt-auto pt-32">
            <div class="border-t border-gray-200 pt-8 flex justify-center items-center text-[10px] tracking-widest uppercase text-gray-400">
                <div>&copy; {year} Ekaggrat Studio</div>
            </div>
        </footer>
    </div>

</body>
</html>
"""

BUTTON_TEMPLATE = """
            <a href="{href}" class="group flex items-center justify-center min-h-[160px] p-8 border border-gray-200 bg-gray-50 hover:bg-black hover:border-black transition-colors duration-300 cursor-pointer">
                <span class="text-black group-hover:text-white text-lg font-semibold tracking-[0.2em] uppercase text-center transition-colors duration-300">
                    {title}
                </span>
            </a>
"""


def get_social_link(filename):
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            return f.read().strip()
    return "#"


def find_html_file(folder_path, folder_name):
    """Find index.html, <folder_name>.html, or the first .html file in the folder."""
    for candidate in ("index.html", f"{folder_name}.html"):
        if os.path.isfile(os.path.join(folder_path, candidate)):
            return candidate

    html_files = sorted(
        f for f in os.listdir(folder_path)
        if f.lower().endswith(".html") and os.path.isfile(os.path.join(folder_path, f))
    )
    return html_files[0] if html_files else None


def generate_tools_page():
    print(f"Scanning folder: {TOOLS_FOLDER}...")

    if not os.path.exists(TOOLS_FOLDER):
        print(f"Error: Folder '{TOOLS_FOLDER}' not found.")
        return

    tool_items = ""
    count = 0

    for entry in sorted(os.listdir(TOOLS_FOLDER), key=str.lower):
        folder_path = os.path.join(TOOLS_FOLDER, entry)
        if not os.path.isdir(folder_path) or entry.startswith((".", "_")):
            continue

        html_file = find_html_file(folder_path, entry)
        if not html_file:
            print(f"  Skipping '{entry}' (no .html file found)")
            continue

        title = entry.upper().replace('-', ' ').replace('_', ' ')
        href = f"{quote(entry)}/{quote(html_file)}"

        tool_items += BUTTON_TEMPLATE.format(href=href, title=title)
        count += 1

    if count == 0:
        tool_items = '<p class="col-span-full text-center text-xs tracking-widest uppercase text-gray-400">No tools found.</p>'

    header_html = HTML_HEADER.format(
        insta_link=get_social_link('instagram.txt'),
        linkedin_link=get_social_link('linkedin.txt'),
        hackaday_link=get_social_link('hackaday.txt'),
    )

    footer_html = HTML_FOOTER.format(year=datetime.now().year)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(header_html + tool_items + footer_html)

    print(f"Success! Generated {OUTPUT_FILE} with {count} tool(s).")


if __name__ == "__main__":
    generate_tools_page()