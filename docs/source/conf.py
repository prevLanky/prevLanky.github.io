project = 'mygithubpages'
copyright = '2026, prevLanky'
author = 'prevLanky'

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