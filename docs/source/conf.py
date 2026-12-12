project = 'mygithubpages'
copyright = '2026, prevLanky'
author = 'prevLanky'
import re
from pathlib import Path

extensions = [
    'myst_parser',
    'sphinx.ext.intersphinx',
    'sphinx.ext.extlinks',
    'sphinx.ext.todo',
    "sphinx.ext.graphviz"
]

html_theme = 'furo'

html_theme_options = {
    "navigation_with_keys": True,
    "top_of_page_button": "edit",
    "source_repository": "https://github.com/prevLanky/prevLanky.github.io",
    "source_branch": "main",
    "source_directory": "docs/source",
    "light_css_variables": {
        "color-brand-primary": "#0f766e",
        "color-brand-content": "#0f766e",
        "color-foreground-primary": "#0f172a",
        "color-foreground-secondary": "#475569",
        "color-background-primary": "#ffffff",
        "color-background-secondary": "#f8fafc",
        "color-background-hover": "#eef5f4",
        "color-border-primary": "#dbe4e1",
        "color-border-secondary": "#e8efec",
        "color-api-background": "#f1f5f9",
        "color-api-name": "#0f766e",
    },
    "dark_css_variables": {
        "color-brand-primary": "#5eead4",
        "color-brand-content": "#5eead4",
        "color-foreground-primary": "#e2e8f0",
        "color-foreground-secondary": "#94a3b8",
        "color-background-primary": "#0b1120",
        "color-background-secondary": "#111827",
        "color-background-hover": "#172033",
        "color-border-primary": "#263449",
        "color-border-secondary": "#1e293b",
        "color-api-background": "#111827",
        "color-api-name": "#5eead4",
    },
}

toc_object_entries_show_parents = "all"

html_static_path = ['_static']
html_css_files = ['custom.css']
html_js_files = ['theme-default.js']

myst_heading_anchors = 7
graphviz_output_format = "svg"


GRAPHVIZ_DARK_FILLS = {
    "#e8f4fd": "#172033",
    "#cce5ff": "#17324a",
    "#d9f2d9": "#15382f",
    "#fad7a0": "#3a3322",
    "#fce4ec": "#3a2231",
    "#f2f2f2": "#1e293b",
    "#d5f5e3": "#15382f",
    "#d7bde2": "#33263f",
    "#f9e79f": "#3a3322",
    "#fadbd8": "#3a2231",
    "#ffcccc": "#4a242d",
    "#ffffff": "#111827",
    "#ffe6e6": "#241b22",
    "#e6f2ff": "#15243a",
    "#fdebd0": "#2e281c",
    "white": "#111827",
}


def _style_graphviz_svg(app, exception):
    if exception:
        return

    image_dir = Path(app.outdir) / "_images"
    if not image_dir.exists():
        return

    for svg_path in image_dir.glob("*.svg"):
        if "graphviz-" not in svg_path.name:
            continue

        content = svg_path.read_text(encoding="utf-8")

        def replace_fill(match):
            color = match.group(1).lower()
            return 'fill="' + GRAPHVIZ_DARK_FILLS.get(
                "#" + color if color != "white" else "white",
                "#1e293b",
            ) + '"'

        content = re.sub(r'fill="#([0-9a-fA-F]{6})"', replace_fill, content)
        content = re.sub(
            r'fill="white"',
            'fill="#111827"',
            content,
            flags=re.IGNORECASE,
        )

        content = content.replace('stroke="black"', 'stroke="#64748b"')
        content = content.replace('fill="black"', 'fill="#94a3b8"')
        content = re.sub(
            r'<text\b',
            '<text fill="#e2e8f0"',
            content,
        )
        content = content.replace('stroke="none"', 'stroke="none"')

        svg_path.write_text(content, encoding="utf-8")


def setup(app):
    app.connect("build-finished", _style_graphviz_svg)