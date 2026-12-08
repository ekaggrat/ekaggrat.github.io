import os
import html
from pathlib import Path
from urllib.parse import quote

# --- CONFIGURATION ---
TOOLS_DIR = Path("tools")              # Folder containing your tool subfolders
OUTPUT_FILE = TOOLS_DIR / "index.html" # Generated subpage path
SITE_NAME = "Ekaggrat Singh Kalsi"
PAGE_TITLE = "Tools"
FOOTER_TEXT = "© 2026 Ekaggrat Studio"


def format_label(folder_name: str) -> str:
    """Convert 'my-tool_name' into 'MY TOOL NAME'."""
    return folder_name.replace("-", " ").replace("_", " ").strip().upper()


def find_html_entry(folder: Path) -> str | None:
    """Return index.html if present, otherwise the first .html file found."""
    index_file = folder / "index.html"
    if index_file.is_file():
        return index_file.name

    html_files = sorted(folder.glob("*.html"))
    if html_files:
        return html_files[0].name

    return None


def scan_tools(base_dir: Path) -> list[dict]:
    """Scan subfolders and collect button labels + relative links."""
    tools = []
    if not base_dir.exists():
        raise FileNotFoundError(f"Directory not found: {base_dir.resolve()}")

    for entry in sorted(base_dir.iterdir(), key=lambda p: p.name.lower()):
        if not entry.is_dir() or entry.name.startswith((".", "_")):
            continue

        html_file = find_html_entry(entry)
        if not html_file:
            continue

        href = f"./{quote(entry.name)}/{quote(html_file)}"
        tools.append({
            "label": format_label(entry.name),
            "href": href,
        })

    return tools


def generate_html(tools: list[dict]) -> str:
    """Build the standalone HTML page matching ekaggrat.com's minimal aesthetic."""
    if tools:
        buttons_html = "\n".join(
            f'        <a class="tool-btn" href="{t["href"]}">{html.escape(t["label"])}</a>'
            for t in tools
        )
    else:
        buttons_html = '        <p class="empty">No tools found yet.</p>'

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(PAGE_TITLE)} — {html.escape(SITE_NAME)}</title>
  <style>
    *, *::before, *::after {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    :root {{
      --bg: #ffffff;
      --fg: #111111;
      --muted: #666666;
      --border: #e0e0e0;
    }}

    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Helvetica, Arial, sans-serif;
      background-color: var(--bg);
      color: var(--fg);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      -webkit-font-smoothing: antialiased;
    }}

    header {{
      width: 100%;
      max-width: 1200px;
      margin: 0 auto;
      padding: 28px 24px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 16px;
    }}

    .brand {{
      text-decoration: none;
      color: var(--fg);
      font-size: 1rem;
      font-weight: 500;
      letter-spacing: 0.04em;
    }}

    nav {{
      display: flex;
      gap: 24px;
      flex-wrap: wrap;
    }}

    nav a {{
      text-decoration: none;
      color: var(--muted);
      font-size: 0.85rem;
      letter-spacing: 0.04em;
      transition: color 0.15s ease;
    }}

    nav a:hover {{
      color: var(--fg);
    }}

    main {{
      width: 100%;
      max-width: 1200px;
      margin: 0 auto;
      padding: 40px 24px 80px;
      flex: 1;
    }}

    h1 {{
      font-size: clamp(1.75rem, 3vw, 2.5rem);
      font-weight: 400;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      margin-bottom: 40px;
    }}

    .tools-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
      gap: 20px;
    }}

    .tool-btn {{
      display: flex;
      align-items: center;
      justify-content: center;
      text-align: center;
      min-height: 140px;
      padding: 24px;
      border: 1px solid var(--border);
      background-color: var(--bg);
      color: var(--fg);
      text-decoration: none;
      font-size: 1rem;
      font-weight: 500;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      transition: background-color 0.2s ease, color 0.2s ease, border-color 0.2s ease, transform 0.15s ease;
    }}

    .tool-btn:hover,
    .tool-btn:focus-visible {{
      background-color: var(--fg);
      color: var(--bg);
      border-color: var(--fg);
      transform: translateY(-2px);
      outline: none;
    }}

    .empty {{
      color: var(--muted);
      font-size: 0.95rem;
    }}

    footer {{
      width: 100%;
      max-width: 1200px;
      margin: 0 auto;
      padding: 28px 24px;
      font-size: 0.8rem;
      color: var(--muted);
      letter-spacing: 0.04em;
    }}
  </style>
</head>
<body>
  <header>
    <a class="brand" href="../">{html.escape(SITE_NAME)}</a>
    <nav>
      <a href="../">Projects</a>
      <a href="https://www.instagram.com/" target="_blank" rel="noopener">Instagram</a>
      <a href="https://www.linkedin.com/" target="_blank" rel="noopener">LinkedIn</a>
      <a href="https://hackaday.io/" target="_blank" rel="noopener">Hackaday</a>
    </nav>
  </header>

  <main>
    <h1>{html.escape(PAGE_TITLE)}</h1>
    <div class="tools-grid">
{buttons_html}
    </div>
  </main>

  <footer>
    {html.escape(FOOTER_TEXT)}
  </footer>
</body>
</html>
"""


def main():
    tools = scan_tools(TOOLS_DIR)
    OUTPUT_FILE.write_text(generate_html(tools), encoding="utf-8")
    print(f"Generated {OUTPUT_FILE} with {len(tools)} tool(s):")
    for t in tools:
        print(f"  - {t['label']} -> {t['href']}")


if __name__ == "__main__":
    main()